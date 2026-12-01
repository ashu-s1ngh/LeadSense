from pathlib import Path

from sqlalchemy.engine import URL, make_url
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from app.core.config import settings

ROOT = Path(__file__).resolve().parents[2]

def engine_options(echo: bool) -> dict:
    """How an engine is built, shared with the test fixture so its engine cannot drift from the real one.
    The error of a failed statement repeats the statement's values, and the server logs it: they are hidden,
    except when echo is on, which is there to show them."""
    return dict(echo=echo, hide_parameters=not echo)

def anchored_url(value: str) -> URL:
    """A relative SQLite path means "from the folder the server was started in": started in another folder, the same
    code opens another database without a word. Such a path is read from the repo's folder; every other address is
    handed back as read. The URL object, never its text: `str()` of a URL writes `***` in place of the password,
    and an engine built from that text would log in with three stars. The app's engine below is built from it."""
    url = make_url(value)
    name = url.database
    if url.get_backend_name() != "sqlite" or not name or name == ":memory:" or name.startswith("file:") or Path(name).is_absolute():
        return url
    return url.set(database=str(ROOT / name))

engine = create_async_engine(anchored_url(settings.Database_URL), **engine_options(settings.DB_ECHO))

# Shared with the test fixture so test sessions cannot drift from the real ones.
SESSION_OPTIONS = dict(autocommit=False, autoflush=False, expire_on_commit=False, class_=AsyncSession)

AsyncSessionLocal = async_sessionmaker(bind=engine, **SESSION_OPTIONS)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session