"""One short test per defence. Each was checked by switching the defence off and seeing it fail."""
import asyncio

import pytest
from pydantic import ValidationError

from datetime import timedelta

from fastapi.testclient import TestClient

from app.core.config import Settings, settings
from app.db.session import engine
from app.main import app, build_scheduler
from app.services.github import GitHubProvider

ALLOWED = settings.CORS_ORIGINS[0]
EVIL = "https://evil.example"
LEAD = {"title": "Fix my API", "url": "https://example.com/gig/1", "source": "manual"}


@pytest.fixture
def defaults(monkeypatch):
    """Settings as shipped: no environment values, no `.env` file."""
    for name in Settings.model_fields:
        monkeypatch.delenv(name, raising=False)
    return Settings(_env_file=None)


# S1: CORS allow-list

def test_allowed_origin_can_read(client):
    response = client.get("/leads/", headers={"Origin": ALLOWED})
    assert response.headers["access-control-allow-origin"] == ALLOWED
    assert "access-control-allow-credentials" not in response.headers


def test_unknown_origin_gets_no_cors_headers(client):
    response = client.get("/leads/", headers={"Origin": EVIL})
    assert "access-control-allow-origin" not in response.headers


def test_preflight_allows_only_listed_origins_and_methods(client):
    ask = {"Access-Control-Request-Method": "POST"}
    good = client.options("/leads/", headers={"Origin": ALLOWED, **ask})
    assert good.status_code == 200
    assert good.headers["access-control-allow-methods"] == "GET, POST"
    bad = client.options("/leads/", headers={"Origin": EVIL, **ask})
    assert bad.status_code == 400
    assert "access-control-allow-origin" not in bad.headers


@pytest.mark.parametrize("value", ["*", "null", "https://*.example.com", "http://a.example/path", "ftp://a.example", "http://u@a.example"])
def test_cors_setting_refuses_loose_origins(value):
    with pytest.raises(ValidationError):
        Settings(_env_file=None, CORS_ORIGINS=value)


def test_cors_setting_reads_a_comma_list(monkeypatch):
    assert Settings(_env_file=None, CORS_ORIGINS="http://A.example:5500/, https://b.example").CORS_ORIGINS == [
        "http://a.example:5500", "https://b.example",
    ]
    monkeypatch.delenv("CORS_ORIGINS")
    defaults = Settings(_env_file=None).CORS_ORIGINS
    assert defaults and all(origin.startswith(("http://127.0.0.1:", "http://localhost:")) for origin in defaults)


# S14: other sites cannot trigger writes

@pytest.mark.parametrize("origin", [EVIL, "null"])
def test_foreign_origin_cannot_trigger_sync(client, fake_github, origin):
    github = fake_github()
    response = client.post("/leads/sync", headers={"Origin": origin})
    assert response.status_code == 403
    assert response.json() == {"detail": "Origin not allowed"}
    assert github.calls == []


def test_foreign_origin_cannot_create_a_lead(client):
    assert client.post("/leads/", json=LEAD, headers={"Origin": EVIL}).status_code == 403
    assert client.get("/leads/").json() == []


@pytest.mark.parametrize("headers", [{"Origin": ALLOWED}, {}])
def test_dashboard_and_scripts_can_still_write(client, fake_github, headers):
    fake_github()
    assert client.post("/leads/sync", headers=headers).status_code == 200
    assert client.post("/leads/", json=LEAD, headers=headers).status_code == 200


# S2: clients never see internal error text

def test_sync_hides_internal_errors(client, fake_github, caplog):
    fake_github(error=RuntimeError("secret internal detail"))
    response = client.post("/leads/sync")
    assert response.status_code == 502
    assert response.json() == {"detail": "Could not fetch leads from GitHub."}
    assert "secret internal detail" in caplog.text


@pytest.mark.parametrize("status, headers, expected", [
    (500, {}, 502),
    (403, {}, 502),
    (403, {"X-RateLimit-Remaining": "0"}, 429),
    (403, {"Retry-After": "60"}, 429),
    (429, {}, 429),
])
def test_sync_maps_github_failures_to_fixed_answers(client, fake_github, status, headers, expected):
    fake_github(status=status, headers=headers)
    response = client.post("/leads/sync")
    assert response.status_code == expected
    assert response.json()["detail"] in {"Could not fetch leads from GitHub.", "GitHub rate limit reached. Try again later."}


# S3: the search keyword cannot carry GitHub search syntax

BAD_KEYWORDS = ['a" repo:x/y', "label:bug", "x" * 51, "", "  ", "fast\napi"]


@pytest.mark.parametrize("keyword", BAD_KEYWORDS)
def test_sync_refuses_unsafe_keywords(client, fake_github, keyword):
    github = fake_github()
    assert client.post("/leads/sync", params={"keyword": keyword}).status_code == 422
    assert github.calls == []


@pytest.mark.parametrize("keyword", BAD_KEYWORDS)
def test_provider_refuses_unsafe_keywords(fake_github, keyword):
    github = fake_github()
    with pytest.raises(ValueError):
        asyncio.run(GitHubProvider().fetch_leads(keyword))
    assert github.calls == []


@pytest.mark.parametrize("keyword", ["fastapi", "c++", "c#", ".net", "aws lambda", "x" * 50])
def test_sync_accepts_plain_keywords(client, fake_github, keyword):
    github = fake_github()
    assert client.post("/leads/sync", params={"keyword": keyword}).status_code == 200
    assert github.calls[0][1]["params"]["q"] == f'"{keyword}" state:open type:issue'


# S5: the scheduled job cannot hammer GitHub

def test_sync_job_runs_hourly_without_overlap(defaults, monkeypatch):
    assert (defaults.SCHEDULER_ENABLED, defaults.SYNC_INTERVAL_MINUTES) == (True, 60)
    monkeypatch.setattr("app.main.settings", defaults)
    (job,) = build_scheduler().get_jobs()
    assert job.trigger.interval == timedelta(minutes=60)
    assert (job.max_instances, job.coalesce) == (1, True)


@pytest.mark.parametrize("minutes", ["0", "0.5", "4", "-60"])
def test_sync_interval_has_a_floor(minutes):
    with pytest.raises(ValidationError):
        Settings(_env_file=None, SYNC_INTERVAL_MINUTES=minutes)


def test_scheduler_can_be_switched_off(monkeypatch):
    monkeypatch.setattr(settings, "SCHEDULER_ENABLED", False)
    assert build_scheduler().get_jobs() == []
    with TestClient(app) as running:  # full start-up and shutdown, with no job to fire
        assert running.get("/").status_code == 200


# S6: SQL statements and their values are not printed

def test_sql_echo_is_off(defaults):
    assert defaults.DB_ECHO is False
    assert engine.echo is False
