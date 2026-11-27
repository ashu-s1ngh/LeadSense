from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from app.core.config import settings

engine = create_async_engine(settings.Database_URL, echo=settings.DB_ECHO)

# Shared with the test fixture so test sessions cannot drift from the real ones.
SESSION_OPTIONS = dict(autocommit=False, autoflush=False, expire_on_commit=False, class_=AsyncSession)

AsyncSessionLocal = async_sessionmaker(bind=engine, **SESSION_OPTIONS)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session