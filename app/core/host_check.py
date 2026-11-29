from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Message, Receive, Scope, Send

REFUSAL = (400, "Invalid host header")

# What the library's check passes on when it lets a request in; nothing it sends itself is this object.
LET_IN: Message = {"type": "host.allowed"}


async def let_in(scope: Scope, receive: Receive, send: Send) -> None:
    await send(LET_IN)


async def never_asked() -> Message:
    raise RuntimeError("the host check must not read the request")


class HostCheckMiddleware:
    """Answers only under the names in `allowed_hosts`; a request under any other gets one fixed 400.

    Starlette's check judges the name, and no name is compared here. It is run on a stand-in for the app, so
    that the refusal is ours: JSON like every other, and it closes the connection, because it leaves before
    the layer that does so for an unread body. The refused name is neither repeated nor logged."""

    def __init__(self, app: ASGIApp, allowed_hosts: list[str]) -> None:
        self.app = app
        # No `www` redirect: a tool on one machine has no such name, and that redirect is built from the header.
        self.judge = TrustedHostMiddleware(let_in, allowed_hosts=allowed_hosts, www_redirect=False)

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        said: list[Message] = []

        async def note(message: Message) -> None:
            said.append(message)  # kept from the wire: the library's own refusal ends here

        await self.judge(scope, never_asked, note)
        # Let in only by that one word and nothing else; whatever else the check may say or leave unsaid is a refusal.
        if len(said) == 1 and said[0] is LET_IN:
            return await self.app(scope, receive, send)
        status, detail = REFUSAL
        # Always closed, body or none: a sender under a name that is not ours has no claim on an open connection.
        await JSONResponse(status_code=status, content={"detail": detail}, headers={"Connection": "close"})(scope, receive, send)
