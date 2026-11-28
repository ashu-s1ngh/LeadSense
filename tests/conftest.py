import asyncio
import os
import socket
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TMP = ROOT / ".venv" / "tmp"
TMP.mkdir(parents=True, exist_ok=True)

# Must run before `app` is imported: settings and the engine are built at import time.
os.environ["TMPDIR"] = str(TMP)
tempfile.tempdir = None
os.environ["PROJECT_NAME"] = "LeadSense"
os.environ["Database_URL"] = "sqlite+aiosqlite://"
os.environ["CORS_ORIGINS"] = "http://127.0.0.1:5500"
os.environ["DB_ECHO"] = "false"
os.environ["SCHEDULER_ENABLED"] = "true"
os.environ["SYNC_INTERVAL_MINUTES"] = "60"
os.environ["MAX_BODY_BYTES"] = "65536"
os.environ["BODY_TIMEOUT_SECONDS"] = "30"

import pytest
from multidict import CIMultiDict
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.db.session import SESSION_OPTIONS, get_db
from app.main import app

LOOPBACK = {"127.0.0.1", "::1", "localhost"}


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    """Fail loudly if a test reaches for the network. Loopback stays open: asyncio needs it on Windows."""
    real_connect = socket.socket.connect
    real_getaddrinfo = socket.getaddrinfo

    def connect(self, address):
        if isinstance(address, tuple) and address[0] not in LOOPBACK:
            raise RuntimeError(f"network access is blocked in tests: {address!r}")
        return real_connect(self, address)

    def getaddrinfo(host, *args, **kwargs):
        if host not in LOOPBACK and host is not None:
            raise RuntimeError(f"DNS lookup is blocked in tests: {host!r}")
        return real_getaddrinfo(host, *args, **kwargs)

    monkeypatch.setattr(socket.socket, "connect", connect)
    monkeypatch.setattr(socket, "getaddrinfo", getaddrinfo)


@pytest.fixture
def session_factory(monkeypatch):
    """Fresh in-memory database per test, shared by the API and the scheduled job."""
    engine = create_async_engine("sqlite+aiosqlite://", poolclass=StaticPool)

    async def create_tables():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    asyncio.run(create_tables())
    factory = async_sessionmaker(bind=engine, **SESSION_OPTIONS)
    monkeypatch.setattr("app.services.automation.session", factory)
    yield factory
    asyncio.run(engine.dispose())


@pytest.fixture
def client(session_factory):
    async def override_get_db():
        async with session_factory() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db
    # No `with`: the lifespan must not run, or the scheduler would start.
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def issue():
    """Build one item of a GitHub issue-search response."""

    def make(number=1, title="Need FastAPI help", login="octocat"):
        return {
            "title": title,
            "html_url": f"https://github.com/acme/repo/issues/{number}",
            "user": {"login": login},
        }

    return make


class FakeGitHub:
    """Stands in for `aiohttp.ClientSession` and records how it was used."""

    def __init__(self, items, status, headers, error):
        self.items, self.status, self.headers, self.error = items, status, CIMultiDict(headers or {}), error
        self.session_kwargs = None
        self.calls = []

    def __call__(self, **kwargs):
        self.session_kwargs = kwargs
        return self

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    def get(self, url, **kwargs):
        self.calls.append((url, kwargs))
        if self.error:
            raise self.error
        return self

    async def json(self):
        return {"items": list(self.items)}


@pytest.fixture
def fake_github(monkeypatch):
    def install(items=(), status=200, headers=None, error=None):
        fake = FakeGitHub(items, status, headers, error)
        monkeypatch.setattr("app.services.github.aiohttp.ClientSession", fake)
        return fake

    return install
