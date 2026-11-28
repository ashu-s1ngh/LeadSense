from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from app.api import leads
from app.core.config import settings
from contextlib import asynccontextmanager
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from app.api import leads
from app.services.automation import auto_sync_github_gigs
from fastapi.middleware.cors import CORSMiddleware

def build_scheduler() -> AsyncIOScheduler:
    scheduler = AsyncIOScheduler()
    if settings.SCHEDULER_ENABLED:
        scheduler.add_job(
            auto_sync_github_gigs,
            'interval',
            minutes=settings.SYNC_INTERVAL_MINUTES,
            id='github_sync',
            max_instances=1,  # a slow run must never overlap the next one
            coalesce=True,  # missed runs collapse into one instead of firing in a burst
        )
    return scheduler

@asynccontextmanager
async def lifespan(app: FastAPI):
    scheduler = build_scheduler()
    scheduler.start()
    yield
    scheduler.shutdown()

app = FastAPI(
    title="LeadSense API",
    description="Personal developer opportunity discovery & skill progression engine",
    version="0.1.0",
    lifespan=lifespan
)

@app.middleware("http")
async def refuse_oversized_bodies(request: Request, call_next):
    # Added first, so it runs last: another site's write still gets its 403, and the dashboard's browser may
    # read the 413 because CORS adds its headers to it. Neither of those layers reads the body.
    # Compared as text, so no run of digits is too long to judge. A length that is not a plain number passes.
    declared = request.headers.get("content-length", "").lstrip("0")
    limit = str(settings.MAX_BODY_BYTES)
    if declared.isascii() and declared.isdigit() and (len(declared), declared) > (len(limit), limit):
        return JSONResponse(status_code=413, content={"detail": "Request body too large"})
    return await call_next(request)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Accept", "Content-Type"],
)

SAFE_METHODS = {"GET", "HEAD", "OPTIONS"}

@app.middleware("http")
async def reject_foreign_origin_writes(request: Request, call_next):
    # CORS only hides the answer from other sites; the browser still sends the request.
    origin = request.headers.get("origin")
    if request.method not in SAFE_METHODS and origin is not None and origin.lower() not in settings.CORS_ORIGINS:
        return JSONResponse(status_code=403, content={"detail": "Origin not allowed"})
    return await call_next(request)

# Error types whose message is a fixed sentence or holds only our own limits. Any other type gets a fixed
# message: built-in texts can quote the server's pattern or a piece of the input.
PLAIN_ERROR_TYPES = frozenset({
    "missing", "extra_forbidden", "model_attributes_type", "json_invalid",
    "string_type", "string_too_short", "string_too_long", "list_type", "too_long",
    "url_type", "url_parsing", "url_scheme", "url_too_long", "url_not_https", "url_has_credentials",
})

@app.exception_handler(RequestValidationError)
async def hide_input_in_validation_errors(request: Request, exc: RequestValidationError):
    # The default answer repeats what was sent (`input`, `ctx`): as large as the request, passwords included.
    errors = [
        {"type": error["type"], "loc": error["loc"], "msg": error["msg"] if error["type"] in PLAIN_ERROR_TYPES else "Invalid value"}
        for error in exc.errors()
    ]
    return JSONResponse(status_code=422, content={"detail": errors})

app.include_router(leads.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the LeadSense API!", "status": "active"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "database": "not_connected"}