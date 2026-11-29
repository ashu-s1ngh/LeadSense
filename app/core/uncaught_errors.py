from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from app.core.body_limit import BodyRefused

# All that is said of an error nobody caught: the words of its status, never the error's text.
UNCAUGHT = {"detail": "Internal Server Error"}


class UncaughtErrorMiddleware:
    """Answers an error that nothing below has caught with one fixed 500, and raises the same error again.

    Starlette's own answer for such an error is made outside every layer the app adds. This one is made inside them:
    it leaves through each like any other answer. The error is raised again so that the server logs it, once, as
    before; nothing is logged here.

    Not answered here: `BodyRefused`, which the body limit answers further out; an error after the answer has begun,
    when nothing more can be said and the server ends the connection; and an error raised in a layer outside this
    one, which never comes by and still gets Starlette's plain 500. If sending the 500 fails itself (the client has
    gone), that error leaves in place of the first, which stays with it as its context."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        begun = False

        async def noting_send(message: Message) -> None:
            nonlocal begun
            if message["type"] == "http.response.start":
                begun = True
            await send(message)

        try:
            await self.app(scope, receive, noting_send)
        except BodyRefused:
            raise
        except Exception:
            if not begun:
                await JSONResponse(status_code=500, content=UNCAUGHT)(scope, receive, send)
            raise
