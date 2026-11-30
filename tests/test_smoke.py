import asyncio
import socket
import tempfile
from pathlib import Path

import anyio
import pytest

from app.core.config import settings
from app.db.session import SESSION_OPTIONS, AsyncSessionLocal, engine_options
from app.services.automation import auto_sync_github_gigs
from app.services.github import GitHubProvider, ProviderError

ROOT = Path(__file__).resolve().parents[1]
LEAD = {"title": "Fix my API", "url": "https://example.com/gig/1", "source": "manual", "tech_stack": ["python"]}


def test_root_is_alive(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "active"


def test_leads_start_empty(client):
    assert client.get("/leads/").json() == []


def test_create_lead_is_stored_and_listed(client):
    created = client.post("/leads/", json=LEAD)
    assert created.status_code == 200
    listed = client.get("/leads/").json()
    assert [lead["url"] for lead in listed] == [LEAD["url"]]
    assert listed[0]["id"] == created.json()["id"]


def test_each_test_gets_its_own_database(client):
    assert client.get("/leads/").json() == []


def test_fetch_leads_maps_github_items(fake_github, issue):
    github = fake_github([issue(7, title="Async bug", login="alice")])
    (lead,) = asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    assert (lead.title, str(lead.url), lead.source, lead.author, lead.tech_stack) == (
        "Async bug", "https://github.com/acme/repo/issues/7", "GitHub", "alice", ["fastapi"],
    )
    url, kwargs = github.calls[0]
    assert url == "https://api.github.com/search/issues"
    assert kwargs["params"]["q"] == '"fastapi" state:open type:issue'


def test_fetch_leads_raises_on_github_error(fake_github):
    fake_github(status=503)
    with pytest.raises(ProviderError) as raised:
        asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    # The type itself, not a subclass, and the whole text: only a `ProviderError` becomes the sync route's fixed 502.
    assert (type(raised.value), str(raised.value)) == (ProviderError, "Failed to fetch leads from GitHub: 503")


def test_scheduled_job_saves_new_leads_once(client, fake_github, issue):
    fake_github([issue(1), issue(2)])
    asyncio.run(auto_sync_github_gigs())
    asyncio.run(auto_sync_github_gigs())
    leads = client.get("/leads/").json()
    assert len(leads) == 2
    assert {lead["comfort_score"] for lead in leads} == {4}


def test_network_is_blocked():
    with socket.socket() as sock, pytest.raises(RuntimeError, match="blocked"):
        sock.connect(("192.0.2.1", 80))
    with socket.socket(type=socket.SOCK_DGRAM) as sock, pytest.raises(RuntimeError, match="blocked"):
        sock.connect_ex(("192.0.2.1", 80))
    sock = socket.socket(type=socket.SOCK_DGRAM)
    sock.close()  # closed first: without the guard the real `sendto` and `sendmsg` raise `OSError` and send nothing
    for args in ((b"", ("192.0.2.1", 80)), (b"", 0, ("192.0.2.1", 80))):
        with pytest.raises(RuntimeError, match="blocked"):
            sock.sendto(*args)
    with pytest.raises(RuntimeError, match="blocked"):
        sock.sendmsg([b""], [], 0, ("192.0.2.1", 80))
    with pytest.raises(RuntimeError, match="blocked"):
        socket.getaddrinfo("api.github.com", 443)
    # A host in numbers, never a name, and `getnameinfo` always with both flags: without the guard the real call hands
    # the text back and asks no name server. Not so for `gethostbyaddr`: its real call would ask one, so it is only
    # ever called here behind the guard.
    for lookup in (socket.gethostbyname, socket.gethostbyname_ex, socket.gethostbyaddr):
        with pytest.raises(RuntimeError, match="blocked"):
            lookup("192.0.2.1")
    with pytest.raises(RuntimeError, match="blocked"):
        socket.getnameinfo(("192.0.2.1", 80), socket.NI_NUMERICHOST | socket.NI_NUMERICSERV)


async def running_loop_type():
    return type(asyncio.get_running_loop())


# 1.4d: the guard replaces names of the `socket` module, which a loop with sockets of its own (uvloop) never asks:
# it would go past the guard without a sign. `asyncio.run`'s loop here; the test client's is the next test's.
def test_the_loop_asyncio_run_gives_the_tests_is_asyncios_own():
    assert asyncio.run(running_loop_type()).__module__.startswith("asyncio.")


# 1.4j: the test client opens its own loop for each request, through anyio, with its `async_backend`'s backend and
# options: `use_uvloop` among them brings uvloop's loop with no policy set. The call below is the client's own.
def test_the_loop_the_test_client_opens_is_asyncios_own(client):
    with anyio.from_thread.start_blocking_portal(**client.async_backend) as portal:
        assert portal.call(running_loop_type).__module__.startswith("asyncio.")


def test_temp_files_stay_inside_the_repo(tmp_path):
    assert Path(tempfile.gettempdir()).resolve().is_relative_to(ROOT)
    assert tmp_path.resolve().is_relative_to(ROOT)


# 1.5a: a test that hangs ends the whole run after 10 seconds, with a traceback that names it. Both are pytest's own
# options, set in `pytest.ini`; without the second the traceback is written and the run hangs on. The limit is below
# the tests' body deadline, so a test that waits for that deadline is still running, and is named, when it ends.
def test_a_test_that_hangs_ends_the_run(pytestconfig):
    limit = float(pytestconfig.getini("faulthandler_timeout"))
    assert limit == 10
    assert limit < settings.BODY_TIMEOUT_SECONDS
    assert pytestconfig.getini("faulthandler_exit_on_timeout") is True


def test_test_sessions_are_built_like_real_ones(session_factory):
    def options(factory):
        return {**factory.kw, "bind": None, "class_": factory.class_}

    def engine_built(factory):
        engine = factory.kw["bind"]
        return {"echo": engine.echo, "hide_parameters": engine.sync_engine.hide_parameters}

    assert options(session_factory) == options(AsyncSessionLocal) == {**SESSION_OPTIONS, "bind": None}
    assert engine_built(session_factory) == engine_built(AsyncSessionLocal) == engine_options(settings.DB_ECHO)
