"""Saving fetched leads: the sync route and the scheduled job must behave the same."""
import asyncio
import inspect

import pytest
from sqlalchemy import select
from sqlalchemy.exc import OperationalError

from app.api.leads import sync_github_leads
from app.db.models import Lead
from app.schemas.lead import LeadCreate
from app.services.automation import auto_sync_github_gigs
from app.services.leads import save_new_leads


def url(number):
    return f"https://github.com/acme/repo/issues/{number}"


def by_route(client):
    response = client.post("/leads/sync")
    assert response.status_code == 200, response.text
    return [lead["url"] for lead in response.json()]


def by_job(client):
    asyncio.run(auto_sync_github_gigs())


CALLERS = pytest.mark.parametrize("sync", [by_route, by_job])


def stored(client):
    return {lead["url"]: lead["title"] for lead in client.get("/leads/").json()}


def test_route_saves_a_new_issue_and_returns_it(client, fake_github, issue):
    fake_github([issue(1, login="alice")])
    response = client.post("/leads/sync")
    assert response.status_code == 200
    (lead,) = response.json()
    assert (lead["url"], lead["author"], lead["source"], lead["tech_stack"], lead["comfort_score"]) == (
        url(1), "alice", "GitHub", ["fastapi"], 4,
    )
    assert lead["id"] == client.get("/leads/").json()[0]["id"]


@CALLERS
def test_only_unknown_urls_are_added(client, fake_github, issue, sync):
    fake_github([issue(1), issue(2)])
    sync(client)
    # A mixed batch: a plain repeat would also pass if the lookup of stored URLs were broken.
    fake_github([issue(1), issue(2), issue(3)])
    sync(client)
    assert sorted(stored(client)) == [url(1), url(2), url(3)]


@CALLERS
def test_repeated_url_in_one_batch_is_stored_once(client, fake_github, issue, sync):
    fake_github([issue(1, title="first"), issue(2, title="other"), issue(1, title="second")])
    sync(client)
    assert stored(client) == {url(1): "first", url(2): "other"}


def test_route_returns_only_what_it_added(client, fake_github, issue):
    fake_github([issue(1), issue(2)])
    by_job(client)
    fake_github([issue(2), issue(3), issue(3)])
    assert by_route(client) == [url(3)]
    assert by_route(client) == []


def test_lost_race_saves_nothing_and_does_not_crash(session_factory, caplog):
    fetched = [LeadCreate(title=f"mine {n}", url=url(n), source="GitHub") for n in (1, 2)]

    async def run():
        async with session_factory() as db, session_factory() as rival:
            real_commit = db.commit

            async def commit_after_rival():
                # Another writer stores issue 1 after our lookup and before our commit.
                rival.add(Lead(title="rival", url=url(1), source="GitHub", tech_stack=[]))
                await rival.commit()
                await real_commit()

            db.commit = commit_after_rival
            saved = await save_new_leads(db, fetched)
            # Read through the same session: it must be usable again after the failed commit.
            return saved, (await db.execute(select(Lead.title))).scalars().all()

    saved, titles = asyncio.run(run())
    assert saved == [] and titles == ["rival"]
    assert "lost a race" in caplog.text


def test_job_survives_a_database_error(client, fake_github, issue, monkeypatch, caplog):
    async def broken(db, fetched):
        raise OperationalError("INSERT secret-title", {}, Exception("disk full"))

    monkeypatch.setattr("app.services.automation.save_new_leads", broken)
    fake_github([issue(1)])
    asyncio.run(auto_sync_github_gigs())
    # The error text holds SQL with lead values; only its type may reach the log.
    assert "OperationalError" in caplog.text
    assert "secret-title" not in caplog.text and "disk full" not in caplog.text


@pytest.mark.parametrize("caller", [sync_github_leads, auto_sync_github_gigs])
def test_callers_do_not_build_rows_themselves(caller):
    source = inspect.getsource(caller)
    assert "save_new_leads(" in source and "Lead(" not in source
