"""One short test per defence. Each was checked by switching the defence off and seeing it fail."""
import asyncio
import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from datetime import datetime, timedelta

from fastapi.exceptions import RequestValidationError
from fastapi.testclient import TestClient

from app.core.config import Settings, settings
from app.db.models import Lead
from app.db.session import engine
from app.main import app, build_scheduler, hide_input_in_validation_errors
from app.schemas.lead import TEXT_MAX_LENGTH, LeadResponse
from app.services.automation import auto_sync_github_gigs
from app.services.github import GitHubProvider

ALLOWED = settings.CORS_ORIGINS[0]
EVIL = "https://evil.example"
ROOT = Path(__file__).resolve().parents[1]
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


# S34 + B7: one over-long URL must not take the lead list down

LONG_URL = "https://github.com/acme/" + "é" * 400  # 424 characters as typed, over 2,400 once percent-encoded


def store(session_factory, **fields):
    """Put a row straight into the database, past all input checks."""

    async def add():
        async with session_factory() as db:
            db.add(Lead(**{"title": "Old row", "source": "manual", **fields}))
            await db.commit()

    asyncio.run(add())


def test_overlong_encoded_url_is_refused_and_not_stored(client):
    response = client.post("/leads/", json={**LEAD, "url": LONG_URL})
    assert response.status_code == 422
    assert [error["type"] for error in response.json()["detail"]] == ["url_too_long"]
    assert client.get("/leads/").json() == []


@pytest.mark.parametrize("length, status", [(255, 200), (256, 422)])
def test_url_limit_is_the_column_size(client, length, status):
    url = "https://example.com/".ljust(length, "a")
    assert client.post("/leads/", json={**LEAD, "url": url}).status_code == status


def test_stored_rows_are_listed_without_input_checks(client, session_factory):
    store(session_factory, url="x" * 3000, title="t" * 300)
    response = client.get("/leads/")
    assert response.status_code == 200
    assert [len(lead["url"]) for lead in response.json()] == [3000]


def test_lead_response_reads_a_row_without_fastapi():
    row = Lead(id=1, title="t", url="not a url", source="s", tech_stack=[], comfort_score=0, created_at=datetime(2026, 1, 1))
    assert LeadResponse.model_validate(row).url == "not a url"


def test_job_skips_items_with_overlong_urls(client, fake_github, issue, caplog):
    fake_github([issue(1), {**issue(2), "html_url": LONG_URL}, issue(3)])
    with caplog.at_level("WARNING", logger="app.services.github"):
        asyncio.run(auto_sync_github_gigs())
    assert sorted(lead["url"][-1] for lead in client.get("/leads/").json()) == ["1", "3"]
    assert "skipped 1 item" in caplog.text
    assert "acme" not in caplog.text


# S8: no scratch scripts
def test_repo_root_holds_no_python_scripts():
    # A script at the root runs its code on any import or `python file.py`; app code lives in packages.
    assert sorted(path.name for path in ROOT.glob("*.py")) == []


# S7a: size limits on lead text
@pytest.mark.parametrize("field, value", [
    ("title", ""), ("title", "   "), ("title", "x" * 256),
    ("source", ""), ("source", "x" * 256),
    ("author", "x" * 256),
    ("tech_stack", ["x"] * 21), ("tech_stack", [""]), ("tech_stack", ["x" * 51]),
])
def test_empty_or_oversized_lead_fields_are_refused(client, field, value):
    assert client.post("/leads/", json={**LEAD, field: value}).status_code == 422
    assert client.get("/leads/").json() == []


def test_lead_fields_at_the_limit_are_stored_without_outer_spaces(client):
    lead = {**LEAD, "title": "  " + "x" * 255 + " ", "source": "s" * 255, "author": "a" * 255, "tech_stack": [" " + "t" * 50] * 20}
    created = client.post("/leads/", json=lead)
    assert created.status_code == 200
    assert created.json()["title"] == "x" * 255
    assert created.json()["tech_stack"] == ["t" * 50] * 20


def test_text_limit_is_the_column_size():
    columns = Lead.__table__.c
    assert {columns.title.type.length, columns.source.type.length, columns.author.type.length} == {TEXT_MAX_LENGTH}


def test_long_github_text_is_cut_not_dropped(client, fake_github, issue):
    fake_github([issue(1, title="T" * 300, login="L" * 300)])
    asyncio.run(auto_sync_github_gigs())
    (lead,) = client.get("/leads/").json()
    assert (lead["title"], lead["author"]) == ("T" * 255, "L" * 255)


# S7b: no user name or password in a lead URL
@pytest.mark.parametrize("url", [
    "https://user:secret@example.com/4",
    "https://github.com@evil.example/a",  # the host is evil.example; github.com is only the user name
    "https://:secret@example.com/4",
])
def test_url_with_credentials_is_refused_and_not_stored(client, url):
    response = client.post("/leads/", json={**LEAD, "url": url})
    assert response.status_code == 422
    assert [error["type"] for error in response.json()["detail"]] == ["url_has_credentials"]
    assert client.get("/leads/").json() == []


@pytest.mark.parametrize("url, stored", [
    ("https://example.com/a@b", "https://example.com/a@b"),
    ("https://example.com/?to=a@b.c", "https://example.com/?to=a@b.c"),
    ("https://@example.com/x", "https://example.com/x"),  # an empty user part is dropped by the URL parser
])
def test_at_sign_without_credentials_is_allowed(client, url, stored):
    created = client.post("/leads/", json={**LEAD, "url": url})
    assert (created.status_code, created.json()["url"]) == (200, stored)


def test_job_skips_items_with_credentials_in_the_url(client, fake_github, issue, caplog):
    fake_github([issue(1), {**issue(2), "html_url": "https://user:secret@github.com/acme/repo/issues/2"}, issue(3)])
    with caplog.at_level("WARNING", logger="app.services.github"):
        asyncio.run(auto_sync_github_gigs())
    assert sorted(lead["url"][-1] for lead in client.get("/leads/").json()) == ["1", "3"]
    assert "skipped 1 item" in caplog.text
    assert "secret" not in caplog.text


# S7d: unknown fields in a lead are refused, not dropped
@pytest.mark.parametrize("field, value", [("comfort_score", 5), ("id", 7), ("created_at", "2020-01-01T00:00:00Z"), ("titel", "typo")])
def test_unknown_lead_fields_are_refused_and_nothing_is_stored(client, field, value):
    response = client.post("/leads/", json={**LEAD, field: value})
    assert response.status_code == 422
    assert [(error["type"], error["loc"]) for error in response.json()["detail"]] == [("extra_forbidden", ["body", field])]
    assert client.get("/leads/").json() == []


def test_known_lead_fields_are_all_still_accepted(client):
    created = client.post("/leads/", json={**LEAD, "author": "octocat", "tech_stack": ["python"]})
    assert created.status_code == 200
    assert (created.json()["author"], created.json()["tech_stack"]) == ("octocat", ["python"])


# S7e: a lead URL must use https
NOT_HTTPS = {"type": "url_not_https", "loc": ["body", "url"], "msg": "URL should use the https scheme"}


@pytest.mark.parametrize("url", [
    "http://example.com/x",
    "HTTP://example.com/x",
    "http://localhost/x",
    "http://example.com:443/x",
    "http://user:secret@example.com/x",  # the scheme is checked before the credentials
    "http://example.com/".ljust(300, "a"),  # and before the length
])
def test_url_without_https_is_refused_and_not_stored(client, url):
    response = client.post("/leads/", json={**LEAD, "url": url})
    assert response.status_code == 422
    assert response.json()["detail"] == [NOT_HTTPS]
    assert client.get("/leads/").json() == []


@pytest.mark.parametrize("url, stored", [
    ("https://example.com/x", "https://example.com/x"),
    ("HTTPS://Example.com/x", "https://example.com/x"),
    ("https://example.com/?next=http://a.example/", "https://example.com/?next=http://a.example/"),
])
def test_https_url_is_still_stored(client, url, stored):
    created = client.post("/leads/", json={**LEAD, "url": url})
    assert (created.status_code, created.json()["url"]) == (200, stored)
    assert [lead["url"] for lead in client.get("/leads/").json()] == [stored]


def test_job_skips_items_without_https(client, fake_github, issue, caplog):
    fake_github([issue(1), {**issue(2), "html_url": "http://github.com/acme/repo/issues/2"}, issue(3)])
    with caplog.at_level("WARNING", logger="app.services.github"):
        asyncio.run(auto_sync_github_gigs())
    assert sorted(lead["url"] for lead in client.get("/leads/").json()) == [f"https://github.com/acme/repo/issues/{n}" for n in (1, 3)]
    assert "skipped 1 item" in caplog.text


# S36: a 422 answer names the field and the fault, and repeats nothing that was sent
AS_JSON = {"Content-Type": "application/json"}


@pytest.mark.parametrize("path, sent, error", [
    ("/leads/", {"json": {**LEAD, "title": "SENT" * 25_000}}, ("string_too_long", ["body", "title"], "String should have at most 255 characters")),
    ("/leads/", {"json": {**LEAD, "url": "https://user:secret@example.com/x"}}, ("url_has_credentials", ["body", "url"], "URL should not contain a user name or password")),
    ("/leads/", {"json": {**LEAD, "url": "SENT not a url"}}, ("url_parsing", ["body", "url"], "Input should be a valid URL, relative URL without a base")),
    ("/leads/", {"json": {**LEAD, "tech_stack": ["SENT"] * 21}}, ("too_long", ["body", "tech_stack"], "List should have at most 20 items after validation, not 21")),
    ("/leads/", {"content": '{"title": "SENT", oops}', "headers": AS_JSON}, ("json_invalid", ["body", 18], "JSON decode error")),
    ("/leads/sync", {"params": {"keyword": 'SENT" repo:x/y'}}, ("string_pattern_mismatch", ["query", "keyword"], "Invalid value")),
    # S37, case 2: this was a 500, because `NaN` could not be written into the answer
    ("/leads/", {"content": '{"title": NaN, "url": "https://example.com/1", "source": "manual"}', "headers": AS_JSON}, ("string_type", ["body", "title"], "Input should be a valid string")),
])
def test_validation_error_names_the_fault_and_repeats_nothing(client, fake_github, path, sent, error):
    fake_github()
    response = client.post(path, **sent)
    assert response.status_code == 422
    assert response.json() == {"detail": [dict(zip(("type", "loc", "msg"), error))]}  # no `input`, no `ctx`
    assert not any(text in response.text for text in ("SENT", "secret", "A-Za-z"))
    assert len(response.content) < 200


def test_unlisted_error_types_get_a_fixed_message():
    error = {"type": "value_error", "loc": ("body", "x"), "msg": "Value error, SENT", "input": "SENT", "ctx": {"error": ValueError("SENT")}}
    response = asyncio.run(hide_input_in_validation_errors(None, RequestValidationError([error])))
    assert json.loads(response.body) == {"detail": [{"type": "value_error", "loc": ["body", "x"], "msg": "Invalid value"}]}


# S37, case 1: deep nesting is refused like any other wrong value.
# It was a 500 while the 422 answer repeated the input: writing 1,000 nested lists into it raised `RecursionError`.
# 2,000 levels: twice that, and still shallow enough for the JSON parser on a 1 MB thread stack.
def nested(depth, key="title"):
    return json.dumps({**LEAD, key: None}).replace("null", "[" * depth + "]" * depth)


@pytest.mark.parametrize("depth, key, error", [
    (50, "title", ("string_type", ["body", "title"], "Input should be a valid string")),
    (2_000, "title", ("string_type", ["body", "title"], "Input should be a valid string")),
    (2_000, "tech_stack", ("string_type", ["body", "tech_stack", 0], "Input should be a valid string")),
    (2_000, "unknown", ("extra_forbidden", ["body", "unknown"], "Extra inputs are not permitted")),
])
def test_deeply_nested_body_is_refused_not_a_crash(client, depth, key, error):
    response = client.post("/leads/", content=nested(depth, key), headers=AS_JSON)
    assert response.status_code == 422
    assert response.json() == {"detail": [dict(zip(("type", "loc", "msg"), error))]}
    listed = client.get("/leads/")
    assert (listed.status_code, listed.json()) == (200, [])


def test_body_too_deep_for_the_json_parser_gets_a_fixed_400(client):
    # The parser stops when the stack is full (about 131,000 levels on 16 MB); FastAPI answers for it.
    response = client.post("/leads/", content=nested(1_000_000), headers=AS_JSON)
    assert (response.status_code, response.json()) == (400, {"detail": "There was an error parsing the body"})
    listed = client.get("/leads/")
    assert (listed.status_code, listed.json()) == (200, [])


def test_deep_body_is_not_parsed_where_no_body_is_expected(client, fake_github):
    fake_github()
    assert client.post("/leads/sync", content=nested(1_000_000), headers=AS_JSON).status_code == 200
    assert client.request("GET", "/leads/", content=nested(1_000_000), headers=AS_JSON).status_code == 200
