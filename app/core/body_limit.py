import asyncio

from starlette.datastructures import Headers
from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from app.core.config import settings


class BodyRefused(Exception):
    """Raised into whatever is reading the request body, to stop the reading."""


class BodyTooLarge(BodyRefused):
    pass


class BodyTooSlow(BodyRefused):
    pass


class BodyTooDeep(BodyRefused):
    pass


TOO_LARGE = (413, "Request body too large")
TOO_SLOW = (408, "Request body took too long")
TOO_DEEP = (400, "JSON nesting depth exceeded")
MAX_JSON_DEPTH = 64


class JSONDepthGuard:
    def __init__(self, maximum: int = MAX_JSON_DEPTH) -> None:
        self.maximum = maximum
        self.depth = 0
        self.in_string = False
        self.escaped = False

    def feed(self, chunk: bytes) -> bool:
        for byte in chunk:
            if self.in_string:
                if self.escaped:
                    self.escaped = False
                elif byte == 0x5C:
                    self.escaped = True
                elif byte == 0x22:
                    self.in_string = False
            elif byte == 0x22:
                self.in_string = True
            elif byte in (0x5B, 0x7B):
                self.depth += 1
                if self.depth > self.maximum:
                    return False
            elif byte in (0x5D, 0x7D):
                self.depth = max(0, self.depth - 1)
        return True


class BodyLimitMiddleware:
    """Refuses a request body above `MAX_BODY_BYTES` (413: declared so, or found so while it is read)
    and one that is not read to its end within `BODY_TIMEOUT_SECONDS` of the first read (408)."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        limit = settings.MAX_BODY_BYTES  # read for each request, not once at import
        # A declared length above the limit is refused without asking for the body. It is compared as text,
        # so no run of digits is too long to judge. No other declared length is believed: the bytes are counted.
        headers = Headers(scope=scope)
        length = headers.get("content-length")
        declared = (length or "").lstrip("0")
        too_large = declared.isascii() and declared.isdigit() and (len(declared), declared) > (len(str(limit)), str(limit))
        refusal = TOO_LARGE if too_large else None
        # A request has no body when it has neither header, or a length of zero and no `Transfer-Encoding`.
        # Anything else counts as a body, also a length that is not a number: when unsure, the connection is closed.
        content_type = headers.get("content-type", "").split(";", 1)[0].strip().lower()
        json_guard = JSONDepthGuard() if content_type == "application/json" or content_type.endswith("+json") else None
        has_body = "transfer-encoding" in headers or length == "" or declared != ""
        seen = 0
        read_by = None  # the loop's time by which the last piece must have come; set at the first read
        body_ended = False
        answering = False

        async def checked_receive() -> Message:
            nonlocal refusal, seen, read_by, body_ended
            if body_ended:  # from here on, a wait is for the client to hang up
                return await receive()
            now = asyncio.get_running_loop().time()
            if read_by is None:
                read_by = now + settings.BODY_TIMEOUT_SECONDS
            try:
                # One deadline for the whole body: a new one for each piece would let a byte a minute go on for weeks.
                message = await asyncio.wait_for(receive(), read_by - now)
            except asyncio.TimeoutError:
                refusal = TOO_SLOW
                raise BodyTooSlow from None
            if message["type"] == "http.request":
                chunk = message.get("body", b"")
                seen += len(chunk)
                if seen > limit:
                    refusal = TOO_LARGE
                    raise BodyTooLarge
                if json_guard is not None and not json_guard.feed(chunk):
                    refusal = TOO_DEEP
                    raise BodyTooDeep
            body_ended = not message.get("more_body", False)
            return message

        async def send_closing_if_unread(message: Message) -> None:
            # An answer that goes out while the body is unread, a refusal or any other, closes the connection.
            # The client may still be sending: left open, the server takes in and throws away the rest of the body,
            # however long, and the connection loses its idle timeout; told to close, it stops reading at once.
            if message["type"] == "http.response.start" and not body_ended and (has_body or read_by is not None):
                others = [(name, value) for name, value in message.get("headers", []) if name.lower() != b"connection"]
                message = {**message, "headers": [*others, (b"connection", b"close")]}
            await send(message)

        async def send_unless_refused(message: Message) -> None:
            # FastAPI turns the errors above into its own 400; that answer is dropped for the refusal below.
            nonlocal answering
            if answering or refusal is None:
                answering = True
                await send_closing_if_unread(message)

        if refusal is None:
            try:
                await self.app(scope, checked_receive, send_unless_refused)
            except BodyRefused:
                if answering:  # too late for another answer: the server ends the connection
                    raise
        if refusal is not None and not answering:
            status, detail = refusal
            await JSONResponse(status_code=status, content={"detail": detail})(scope, receive, send_closing_if_unread)
