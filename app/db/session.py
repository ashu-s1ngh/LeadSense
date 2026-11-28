from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from app.core.config import settings

def engine_options(echo: bool) -> dict:
    """How an engine is built, shared with the test fixture so its engine cannot drift from the real one.
    The error of a failed statement repeats the statement's values, and the server logs it: they are hidden,
    except when echo is on, which is there to show them."""
    return dict(echo=echo, hide_parameters=not echo)

engine = create_async_engine(settings.Database_URL, **engine_options(settings.DB_ECHO))

# Shared with the test fixture so test sessions cannot drift from the real ones.
SESSION_OPTIONS = dict(autocommit=False, autoflush=False, expire_on_commit=False, class_=AsyncSession)

AsyncSessionLocal = async_sessionmaker(bind=engine, **SESSION_OPTIONS)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session