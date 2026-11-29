"""One short test per defence. Each was checked by switching the defence off and seeing it fail."""
import asyncio
import json
import re
import selectors
import traceback
import unicodedata
from pathlib import Path
from types import SimpleNamespace

import aiohttp
import pytest
from multidict import CIMultiDict, CIMultiDictProxy
from pydantic import SecretStr, ValidationError
from sqlalchemy.exc import IntegrityError
from uvicorn.main import main as uvicorn_command
from yarl import URL

from datetime import datetime, timedelta

from fastapi.exceptions import RequestValidationError
from fastapi.testclient import TestClient

from app.core.body_limit import BodyLimitMiddleware, BodyTooLarge
from app.core.config import Settings, settings
from app.db.models import Lead
from app.db.session import engine, engine_options
from app.main import app, build_scheduler, hide_input_in_validation_errors
from app.schemas.lead import TEXT_MAX_LENGTH, LeadCreate, LeadResponse
from app.services.automation import auto_sync_github_gigs
from app.services.github import HEADERS, GitHubProvider, ProviderError, RateLimitError, TokenRefusedError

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


SYNC_FAILED = {"detail": "Could not fetch leads from GitHub."}
RATE_LIMITED = {"detail": "GitHub rate limit reached. Try again later."}


@pytest.mark.parametrize("status, headers, expected", [
    (500, {}, (502, SYNC_FAILED)),
    (403, {}, (502, SYNC_FAILED)),
    (403, {"X-RateLimit-Remaining": "0"}, (429, RATE_LIMITED)),
    (403, {"Retry-After": "60"}, (429, RATE_LIMITED)),
    (429, {}, (429, RATE_LIMITED)),
])
def test_sync_maps_github_failures_to_fixed_answers(client, fake_github, status, headers, expected):
    fake_github(status=status, headers=headers)
    response = client.post("/leads/sync")
    # The whole answer: each status has its own sentence, and nothing else comes with it.
    assert (response.status_code, response.json()) == expected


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


# S4a: GitHub gets ten seconds, not aiohttp's five minutes, and a network error leaves the client as a fixed sentence.
# Its own text names the URL and the host; the job prints whatever text reaches it.
OUTSIDE = "secret-host.example"
REQUEST_FAILED = "GitHub request failed"


@pytest.fixture(params=[
    (asyncio.TimeoutError(OUTSIDE), "get"),
    (aiohttp.ClientConnectionError(f"Cannot connect to host {OUTSIDE}:443"), "get"),
    (aiohttp.ClientPayloadError(f"{OUTSIDE} ended the answer early"), "read"),
], ids=["timeout", "connection", "reading"])
def broken_github(fake_github, request):
    error, raised_by = request.param
    github = fake_github(error=error) if raised_by == "get" else fake_github(body=[b'{"items": [', error])
    return github, error


def test_github_session_has_a_ten_second_limit(fake_github):
    github = fake_github()
    asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    assert github.session_kwargs["timeout"] == aiohttp.ClientTimeout(total=10)


def test_network_error_becomes_a_fixed_provider_error(broken_github):
    github, error = broken_github
    with pytest.raises(ProviderError) as raised:
        asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    assert (type(raised.value), raised.value.args, raised.value.__cause__) == (ProviderError, (REQUEST_FAILED,), error)
    assert len(github.calls) == 1


def test_network_error_text_reaches_the_log_only(client, broken_github, caplog, capsys):
    response = client.post("/leads/sync")
    assert (response.status_code, response.json()) == (502, {"detail": "Could not fetch leads from GitHub."})
    assert OUTSIDE in caplog.text  # the cause is logged with the fixed sentence
    assert asyncio.run(auto_sync_github_gigs()) is None
    assert OUTSIDE not in "".join(capsys.readouterr())
    assert len(broken_github[0].calls) == 2 and client.get("/leads/").json() == []


@pytest.mark.parametrize("status, error, message", [
    (500, ProviderError, "Failed to fetch leads from GitHub: 500"),
    (429, RateLimitError, "GitHub rate limit reached: 429"),
])
def test_github_refusals_are_not_wrapped_again(fake_github, status, error, message):
    fake_github(status=status)
    with pytest.raises(ProviderError) as raised:
        asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    assert (type(raised.value), str(raised.value), raised.value.__cause__) == (error, message, None)


# S4b: the request says who asks and which API version it wants, and no redirect is followed: an answer comes from
# the address in the code or it is refused.
# S4c adds the one header a token brings, and nothing when there is none.
TOKEN = "github_pat_made-up_0123456789"


@pytest.mark.parametrize("token, added", [("", {}), (TOKEN, {"Authorization": f"Bearer {TOKEN}"})], ids=["no token", "token"])
def test_github_request_names_itself_and_follows_no_redirect(fake_github, monkeypatch, token, added):
    monkeypatch.setattr(settings, "GITHUB_TOKEN", SecretStr(token))
    github = fake_github()
    asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    assert github.session_kwargs["headers"] == {
        "Accept": "application/vnd.github+json", "User-Agent": "LeadSense", "X-GitHub-Api-Version": "2022-11-28", **added,
    }
    assert "Authorization" not in HEADERS  # what every request shares never holds the token
    ((_, kwargs),) = github.calls
    assert kwargs["allow_redirects"] is False
    # Nothing else is passed, so the TLS checks stay as aiohttp ships them: on.
    assert (set(github.session_kwargs), set(kwargs)) == ({"timeout", "headers"}, {"params", "allow_redirects"})


@pytest.mark.parametrize("status", [301, 302, 307])
def test_redirect_is_refused(client, fake_github, issue, status):
    github = fake_github([issue(1)], status=status, headers={"Location": f"https://{OUTSIDE}/search/issues"})
    with pytest.raises(ProviderError) as raised:
        asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    assert (type(raised.value), str(raised.value)) == (ProviderError, f"Failed to fetch leads from GitHub: {status}")
    response = client.post("/leads/sync")
    assert (response.status_code, response.json()) == (502, {"detail": "Could not fetch leads from GitHub."})
    assert len(github.calls) == 2 and client.get("/leads/").json() == []  # one request for each try, nothing stored


# S4d: at most 1 MB of GitHub's answer is held in memory. An answer that declares more is refused unread; no other
# declared length is believed, the bytes are counted as they arrive. Only an answer that calls itself JSON is read.
ANSWER_LIMIT = 1_000_000
ANSWER_TOO_LARGE = "GitHub answer is too large"
NOT_JSON = "GitHub answer is not JSON"
FLOOD = [b" " * 65_536] * 64  # 4 MB to whoever reads it all, 64 KiB here


def refusal(github):
    """The sentence GitHub's answer is refused with, and how many bytes of the answer were read."""
    with pytest.raises(ProviderError) as raised:
        asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    assert (type(raised.value), raised.value.__cause__) == (ProviderError, None)
    return str(raised.value), github.content.handed_out


@pytest.mark.parametrize("declared", ["1000001", "0001000001", "9" * 5000])  # the last is too long for `int()`
def test_answer_that_declares_too_much_is_refused_unread(fake_github, issue, declared):
    assert refusal(fake_github([issue(1)], headers={"Content-Length": declared})) == (ANSWER_TOO_LARGE, 0)


# The last is seven digits that are not ASCII: a number to `str.isdigit`, and above the limit when compared as text.
@pytest.mark.parametrize("declared", [None, "10", "0000000010", "1000000", "", "-1", "+1000001", "many", "\u0661" * 7])
def test_answer_that_sends_too_much_is_refused_while_it_is_read(fake_github, declared):
    github = fake_github(body=FLOOD, headers={"Content-Length": declared})
    assert refusal(github) == (ANSWER_TOO_LARGE, ANSWER_LIMIT + 1)
    assert github.content.largest_ask <= 2**18  # asked for more at once, aiohttp raises its own buffer limits


@pytest.mark.parametrize("declares, read_when_over", [(False, ANSWER_LIMIT + 1), (True, 0)])
def test_answer_limit_is_exact(fake_github, issue, declares, read_when_over):
    def github(size):
        body = json.dumps({"items": [issue(1)]}).encode().ljust(size)  # JSON allows spaces after the value
        return fake_github(body=body, headers={"Content-Length": str(size) if declares else None})

    at_limit = github(ANSWER_LIMIT)
    assert len(asyncio.run(GitHubProvider().fetch_leads("fastapi"))) == 1
    assert at_limit.content.handed_out == ANSWER_LIMIT
    assert refusal(github(ANSWER_LIMIT + 1)) == (ANSWER_TOO_LARGE, read_when_over)


def test_answer_that_arrives_in_pieces_is_put_together(fake_github, issue):
    body = json.dumps({"items": [issue(1, title="Größe")]}, ensure_ascii=False).encode()
    cut = body.index("ö".encode()) + 1  # between the two bytes of one character
    fake_github(body=[body[:10], body[10:cut], body[cut:]])
    (lead,) = asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    assert lead.title == "Größe"


@pytest.mark.parametrize("content_type", ["application/json", "Application/JSON; charset=utf-8", "application/vnd.github+json"])
def test_json_answer_is_read(fake_github, issue, content_type):
    fake_github([issue(1)], headers={"Content-Type": content_type})
    assert len(asyncio.run(GitHubProvider().fetch_leads("fastapi"))) == 1


@pytest.mark.parametrize("content_type", ["text/html; charset=utf-8", "application/x-json", "xapplication/json", "", None])
def test_answer_that_is_not_json_is_refused_unread(fake_github, issue, content_type):
    assert refusal(fake_github([issue(1)], headers={"Content-Type": content_type})) == (NOT_JSON, 0)


# S4f: an answer that cannot be parsed, or is not an object with a list of `items`, is refused with one fixed sentence.
# The parser's own error holds the whole answer (`doc`, `object`), so it is the cause only; its text names a position.
MALFORMED = "GitHub answer is malformed"
MARKER = "kept-out-of-sight"


@pytest.mark.parametrize("body, headers, sentence", [
    (None, {"Content-Length": "1000001"}, ANSWER_TOO_LARGE),
    (FLOOD, None, ANSWER_TOO_LARGE),
    (None, {"Content-Type": "text/html"}, NOT_JSON),
    (f'{{"items": [{{"title": "{MARKER}'.encode(), None, MALFORMED),
    (f'{{"items": [], "note": "{MARKER} Größe"}}'.encode("latin-1"), None, MALFORMED),
    (f'{{"items": [], "{MARKER}": {"9" * 5000}}}'.encode(), None, MALFORMED),
    (f'{{"message": "{MARKER}"}}'.encode(), None, MALFORMED),
], ids=["declared", "counted", "not json", "cut off", "not utf-8", "number too long", "no items"])
def test_refused_answer_gets_the_fixed_502_and_nothing_is_stored(client, fake_github, issue, caplog, capsys, body, headers, sentence):
    fake_github([issue(1)], body=body, headers=headers)
    response = client.post("/leads/sync", params={"keyword": "fastapi"})
    assert (response.status_code, response.json()) == (502, {"detail": "Could not fetch leads from GitHub."})
    assert sentence in caplog.text
    assert asyncio.run(auto_sync_github_gigs()) is None
    printed = "".join(capsys.readouterr())
    assert f"Background Task Failed: {sentence}\n" in printed
    assert MARKER not in response.text + caplog.text + printed
    assert client.get("/leads/").json() == []


# The last is as deep as the size limit allows: a million levels fit no usual stack (about 130,000 fit 16 MB).
@pytest.mark.parametrize("body, cause", [
    (b"<html>Bad gateway</html>", json.JSONDecodeError),
    (b'{"items": [{"title": "cut', json.JSONDecodeError),
    (b"", json.JSONDecodeError),
    ('{"items": [], "note": "Größe"}'.encode("latin-1"), UnicodeDecodeError),
    (b'{"items": [], "total_count": ' + b"9" * 5000 + b"}", ValueError),
    (b"[" * ANSWER_LIMIT, RecursionError),
], ids=["not json", "cut off", "empty", "not utf-8", "number too long", "too deep"])
def test_answer_that_cannot_be_parsed_gets_the_fixed_error(fake_github, body, cause):
    fake_github(body=body)
    with pytest.raises(ProviderError) as raised:
        asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    assert (type(raised.value), raised.value.args, type(raised.value.__cause__)) == (ProviderError, (MALFORMED,), cause)


@pytest.mark.parametrize("body", [
    b"null", b"[]", b"7", b'"items"', b"{}",
    b'{"items": null}', b'{"items": {}}', b'{"items": "none"}', b'{"items": 0}',
])
def test_answer_of_another_shape_gets_the_fixed_error(fake_github, body):
    assert refusal(fake_github(body=body))[0] == MALFORMED


@pytest.mark.parametrize("body, leads", [
    (b'{"total_count": 1, "incomplete_results": false, "items": [%s]}', 1),
    (b'{"items": []}', 0),
    (b'\xef\xbb\xbf{"items": [%s]}', 1),
], ids=["search answer", "no issues", "byte order mark"])
def test_good_answer_still_passes(fake_github, issue, body, leads):
    fake_github(body=body.replace(b"%s", json.dumps(issue(1)).encode()))
    assert len(asyncio.run(GitHubProvider().fetch_leads("fastapi"))) == leads


# S4c: an optional GITHUB_TOKEN raises GitHub's search limit. It is sent to GitHub's address only, shown nowhere,
# and a value that is not plain token text is refused when the settings are built, without being repeated.
def test_no_token_is_set_by_default_or_in_the_tests(defaults):
    assert defaults.GITHUB_TOKEN.get_secret_value() == settings.GITHUB_TOKEN.get_secret_value() == ""


@pytest.mark.parametrize("value", [TOKEN, f"  {TOKEN}\n", "x" * 255, "   "])
def test_plain_token_is_taken_without_the_whitespace_around_it(monkeypatch, value):
    monkeypatch.setenv("GITHUB_TOKEN", value)
    assert Settings(_env_file=None).GITHUB_TOKEN.get_secret_value() == value.strip()


def test_token_is_shown_nowhere_in_the_settings(monkeypatch):
    monkeypatch.setenv("GITHUB_TOKEN", TOKEN)
    loaded = Settings(_env_file=None)
    assert loaded.GITHUB_TOKEN.get_secret_value() == TOKEN
    assert TOKEN not in f"{loaded!r} {loaded} {loaded.model_dump()} {loaded.model_dump_json()}"


@pytest.mark.parametrize("value", [
    f"{TOKEN}\nX-Other: 1", f"{TOKEN} more", f'"{TOKEN}"', f"Bearer {TOKEN}", f"{TOKEN}é", f"{TOKEN}\x7f", TOKEN * 9,
], ids=["line break", "space", "quotes", "bearer", "not ascii", "control character", "too long"])
def test_token_that_is_not_plain_is_refused_and_not_repeated(value):
    with pytest.raises(ValidationError) as raised:
        Settings(_env_file=None, GITHUB_TOKEN=value)
    shown = f"{raised.value} {raised.value!r} {raised.value.errors()} {raised.value.json()}"
    assert "GITHUB_TOKEN may hold only" in shown and TOKEN not in shown


def test_token_goes_to_github_only_and_follows_no_redirect(fake_github, monkeypatch):
    monkeypatch.setattr(settings, "GITHUB_TOKEN", SecretStr(TOKEN))
    github = fake_github(status=302, headers={"Location": f"https://{OUTSIDE}/search/issues"})
    with pytest.raises(ProviderError, match="302"):
        asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    assert [(url, kwargs["allow_redirects"]) for url, kwargs in github.calls] == [("https://api.github.com/search/issues", False)]


# What aiohttp raises for an answer it will not take. It carries the request, and with it the token.
GITHUB_URL = URL("https://api.github.com/search/issues")
RESPONSE_ERROR = aiohttp.ClientResponseError(
    aiohttp.RequestInfo(GITHUB_URL, "GET", CIMultiDictProxy(CIMultiDict(Authorization=f"Bearer {TOKEN}")), GITHUB_URL),
    (), status=500, message="Server Error",
)


def test_response_error_shows_the_token_in_its_repr_only():
    assert TOKEN in repr(RESPONSE_ERROR) and TOKEN not in str(RESPONSE_ERROR)


@pytest.mark.parametrize("github, status", [
    ({"error": asyncio.TimeoutError()}, 502),
    ({"error": aiohttp.ClientConnectionError("Cannot connect")}, 502),
    ({"body": [b'{"items": [', aiohttp.ClientPayloadError("ended early")]}, 502),
    ({"error": RESPONSE_ERROR}, 502),
    ({"error": RuntimeError("anything else")}, 502),
    ({"status": 401}, 502),
    ({"status": 403, "headers": {"X-RateLimit-Remaining": "0"}}, 429),
    ({"status": 302, "headers": {"Location": f"https://{OUTSIDE}/search/issues"}}, 502),
    ({"body": FLOOD}, 502),
    ({"headers": {"Content-Type": "text/html"}}, 502),
    ({"body": b"<html>Bad gateway</html>"}, 502),
    ({"body": b"[]"}, 502),
], ids=["timeout", "connection", "reading", "response error", "other error", "401", "rate limit", "redirect",
        "too large", "not json", "unparsable", "other shape"])
def test_token_is_in_no_error_answer_log_or_printed_line(client, fake_github, monkeypatch, caplog, capsys, github, status):
    monkeypatch.setattr(settings, "GITHUB_TOKEN", SecretStr(TOKEN))
    github = fake_github(**github)
    with pytest.raises(Exception) as raised:
        asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    response = client.post("/leads/sync")
    assert (response.status_code, response.json()) == (status, RATE_LIMITED if status == 429 else SYNC_FAILED)
    assert asyncio.run(auto_sync_github_gigs()) is None
    assert github.session_kwargs["headers"]["Authorization"] == f"Bearer {TOKEN}" and len(github.calls) == 3
    assert TOKEN not in f"{raised.value} {raised.value!r} {response.text} {caplog.text} {''.join(capsys.readouterr())}"


# S4g: a 401 for a request that carried a token is the token's fault, and the error names the setting: never the
# token, never what GitHub wrote. The log and the job's line say so; the client gets the same fixed 502 as for any
# other failure, so it does not learn that a token exists.
TOKEN_REFUSED = "GITHUB_TOKEN was refused by GitHub"


def test_refused_token_is_named_in_the_log_and_the_job_line_only(client, fake_github, monkeypatch, caplog, capsys):
    monkeypatch.setattr(settings, "GITHUB_TOKEN", SecretStr(TOKEN))
    github = fake_github(status=401, body=f'{{"message": "Bad credentials {MARKER}"}}'.encode())
    with pytest.raises(ProviderError) as raised:
        asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    assert (type(raised.value), raised.value.args, raised.value.__cause__) == (TokenRefusedError, (TOKEN_REFUSED,), None)
    response = client.post("/leads/sync")
    assert (response.status_code, response.json()) == (502, SYNC_FAILED)
    # One line, no traceback: the sentence is the whole story.
    assert [(record.levelname, record.getMessage(), record.exc_info) for record in caplog.records if record.name == "app.api.leads"] == [
        ("ERROR", f"GitHub sync failed: {TOKEN_REFUSED}", None),
    ]
    assert asyncio.run(auto_sync_github_gigs()) is None
    printed = "".join(capsys.readouterr())
    assert f"Background Task Failed: {TOKEN_REFUSED}\n" in printed
    shown = f"{raised.value} {raised.value!r} {response.text} {caplog.text} {printed}"
    assert TOKEN not in shown and MARKER not in shown and github.content.handed_out == 0
    assert len(github.calls) == 3 and client.get("/leads/").json() == []  # one request for each try, none repeated without the token


@pytest.mark.parametrize("token, status", [("", 401), (TOKEN, 403), (TOKEN, 500)], ids=["401 without a token", "403", "500"])
def test_other_refusals_do_not_blame_the_token(client, fake_github, monkeypatch, caplog, capsys, token, status):
    monkeypatch.setattr(settings, "GITHUB_TOKEN", SecretStr(token))
    fake_github(status=status)
    with pytest.raises(ProviderError) as raised:
        asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    assert (type(raised.value), str(raised.value)) == (ProviderError, f"Failed to fetch leads from GitHub: {status}")
    response = client.post("/leads/sync")
    assert (response.status_code, response.json()) == (502, SYNC_FAILED)
    assert asyncio.run(auto_sync_github_gigs()) is None
    assert TOKEN_REFUSED not in f"{response.text} {caplog.text} {''.join(capsys.readouterr())}"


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


# S42: the error of a failed statement does not repeat the statement's values. SQLAlchemy puts them into the error's
# text, and the server writes that with the traceback into its log. `DB_ECHO` is the one switch that shows values.
def test_database_error_holds_no_lead_values(client, session_factory):
    lead = {**LEAD, "title": MARKER, "url": "https://example.com/hidden-twin"}
    assert client.post("/leads/", json=lead).status_code == 200
    with pytest.raises(IntegrityError) as by_route:  # the test client hands the server's error on
        client.post("/leads/", json=lead)
    with pytest.raises(IntegrityError) as by_session:
        # A line break inside the value: the route refuses that since S40a, a session of our own does not.
        store(session_factory, title=f"{MARKER}\nline2", url=lead["url"])
    for raised in (by_route, by_session):
        written = f"{raised.value} {raised.value!r} {''.join(traceback.format_exception(raised.value))}"
        assert "INSERT INTO leads" in written and MARKER not in written and "hidden-twin" not in written
    assert [row["title"] for row in client.get("/leads/").json()] == [lead["title"]]


def test_statement_values_are_shown_only_with_echo_on(defaults):
    assert engine_options(defaults.DB_ECHO) == {"echo": False, "hide_parameters": True}
    assert (engine.echo, engine.sync_engine.hide_parameters) == (False, True)
    # Echo is there to show the values: hiding them in the errors of that mode would hide nothing and help nobody.
    assert engine_options(True) == {"echo": True, "hide_parameters": False}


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
    # Port 443 written out: without it the item would also fail the provider's own rule (S41), which asks for that
    # port, and this test would no longer show that the scheme is what refuses it.
    fake_github([issue(1), {**issue(2), "html_url": "http://github.com:443/acme/repo/issues/2"}, issue(3)])
    with caplog.at_level("WARNING", logger="app.services.github"):
        asyncio.run(auto_sync_github_gigs())
    assert sorted(lead["url"] for lead in client.get("/leads/").json()) == [f"https://github.com/acme/repo/issues/{n}" for n in (1, 3)]
    assert "skipped 1 item" in caplog.text


# S36: a 422 answer names the field and the fault, and repeats nothing that was sent
AS_JSON = {"Content-Type": "application/json"}


@pytest.mark.parametrize("path, sent, error", [
    ("/leads/", {"json": {**LEAD, "title": "SENT" * 15_000}}, ("string_too_long", ["body", "title"], "String should have at most 255 characters")),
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


def test_body_too_deep_for_the_json_parser_gets_a_fixed_400(client, monkeypatch):
    # The parser stops when the stack is full (about 131,000 levels on 16 MB); FastAPI answers for it.
    # Out of reach since S16a: this 2 MB body gets 413, and the 32,000 levels that fit in 64 KB are parsed.
    # The limit is raised for this test alone, to keep the proof for a server that is set to accept more.
    monkeypatch.setattr(settings, "MAX_BODY_BYTES", 4_000_000)
    response = client.post("/leads/", content=nested(1_000_000), headers=AS_JSON)
    assert (response.status_code, response.json()) == (400, {"detail": "There was an error parsing the body"})
    listed = client.get("/leads/")
    assert (listed.status_code, listed.json()) == (200, [])


def test_body_is_not_parsed_where_no_body_is_expected(client, fake_github):
    # Parsed, this body would be a 422. (It was a 2 MB nested one until S16a, which now answers that with 413.)
    fake_github()
    assert client.post("/leads/sync", content="{oops", headers=AS_JSON).status_code == 200
    assert client.request("GET", "/leads/", content="{oops", headers=AS_JSON).status_code == 200


# S37b: half of a UTF-16 pair (a lone surrogate) is refused like any other wrong value.
# It was a 500 while the 422 answer repeated the input: the half cannot be written as UTF-8.
# Sent as bytes, because the test client cannot write it either. An unknown key is not named in `loc`.
def lone_surrogate(**fields):
    return json.dumps({**LEAD, **fields}).replace("HALF", "\\ud800").encode()


@pytest.mark.parametrize("fields, loc", [
    ({"title": "HALF"}, ["body", "title"]),
    ({"author": "HALF"}, ["body", "author"]),
    ({"tech_stack": ["python", "HALF"]}, ["body", "tech_stack", 1]),
    ({"url": "https://example.com/HALF"}, ["body", "url"]),
    ({"HALF": 1}, ["body"]),
])
def test_lone_surrogate_is_refused_not_a_crash(client, fields, loc):
    response = client.post("/leads/", content=lone_surrogate(**fields), headers=AS_JSON)
    assert response.status_code == 422
    assert response.json() == {"detail": [{"type": "string_unicode", "loc": loc, "msg": "Invalid value"}]}
    listed = client.get("/leads/")
    assert (listed.status_code, listed.json()) == (200, [])


# S40a: no control or invisible formatting character in lead text (Unicode categories Cc, Cf, Zl, Zp). A direction
# override shows a title reversed, a zero-width space makes one that looks empty, and a NUL, a terminal escape or a
# line break reaches whatever prints the text. Refused, not removed. The outer spaces and line ends go first.
NOT_PLAIN = {
    "direction override": "\u202eevil\u202c",
    "zero-width space alone": "\u200b",
    "NUL, escape and line break": "a\x00b\x1b[2J\r\nINJECT",
    "tab inside": "a\tb",
    "line separator inside": "a\u2028b",
    "paragraph separator inside": "a\u2029b",
    # S40b: the two joiners pass between two other characters and nowhere else, judged once the text is trimmed.
    "joiner alone": "\u200d",
    "both joiners alone": "\u200c\u200d",
    "joiner first once trimmed": " \u200dab",
    "non-joiner first": "\u200cab",
    "joiner last": "ab\u200d",
    "non-joiner last once trimmed": "ab\u200c\n",
    "two joiners in a row": "a\u200d\u200db",
    "joiner next to non-joiner": "a\u200c\u200db",
    # S40b: the rest of the format characters stays refused, also between two others.
    "byte order mark": "a\ufeffb",
    "direction mark": "a\u200eb",
    "tag character": "a\U000e0067b",
    "zero-width space next to a joiner": "a\u200d\u200bb",
}
CONTROL = {"type": "text_has_control_characters", "msg": "Text should not contain control or invisible formatting characters"}


@pytest.mark.parametrize("text", NOT_PLAIN.values(), ids=NOT_PLAIN)
@pytest.mark.parametrize("field, loc", [("title", ["title"]), ("source", ["source"]), ("author", ["author"]), ("tech_stack", ["tech_stack", 1])])
def test_control_characters_are_refused_in_every_lead_text_and_not_repeated(client, field, loc, text):
    response = client.post("/leads/", json={**LEAD, field: ["python", text] if field == "tech_stack" else text})
    assert response.status_code == 422
    # No `input`, no `ctx`, and a sentence that is the same for every value: neither the text nor the character.
    assert response.json() == {"detail": [{**CONTROL, "loc": ["body", *loc]}]}
    assert client.get("/leads/").json() == []


def test_control_character_error_itself_holds_no_value():
    # As the sync meets it, without the route's filter for 422 answers.
    with pytest.raises(ValidationError) as refused:
        LeadCreate(**{**LEAD, "title": "\u202eevil\u202c"})
    assert refused.value.errors(include_input=False, include_url=False) == [{**CONTROL, "loc": ("title",)}]


@pytest.mark.parametrize("sent, stored", [
    ("Se\u00f1or \u00c5sa \u65e5\u672c\u8a9e \N{ROCKET} \N{HEAVY BLACK HEART}\ufe0f", None),  # the last: a variation selector, a mark
    ("title\n", "title"),
    ("\t title\u2028\r\n", "title"),
    # S40b: a joiner between two other characters is part of the text. In the flag it follows a variation selector.
    ("\N{MAN}\u200d\N{WOMAN}\u200d\N{GIRL}", None),
    ("\N{WAVING WHITE FLAG}\ufe0f\u200d\N{RAINBOW}", None),
    ("\u0645\u06cc\u200c\u062e\u0648\u0627\u0647\u0645", None),
], ids=["accents, other scripts and emoji", "line end", "tab and line ends around", "family emoji", "rainbow flag", "Persian word"])
def test_plain_text_is_stored_and_outer_line_ends_are_removed_before_the_rule(client, sent, stored):
    stored = stored or sent
    created = client.post("/leads/", json={**LEAD, "title": sent, "source": sent, "author": sent, "tech_stack": [sent]})
    assert created.status_code == 200
    (lead,) = client.get("/leads/").json()
    assert (lead["title"], lead["source"], lead["author"], lead["tech_stack"]) == (stored, stored, stored, [stored])


def test_rows_stored_before_the_rule_are_still_listed(client, session_factory):
    old = "".join(NOT_PLAIN.values())
    store(session_factory, url="https://example.com/old", title=old, source=old, author=old, tech_stack=[old])
    listed = client.get("/leads/")
    assert listed.status_code == 200
    assert [(lead["title"], lead["source"], lead["author"], lead["tech_stack"]) for lead in listed.json()] == [(old, old, old, [old])]


# S40d: text that draws nothing but is made of letters, symbols or marks is accepted. A choice, not an oversight: a
# blank-looking title is a nuisance and none of the threats of S40a, and no list of such characters can be complete
# (fonts decide it). The categories are pinned, so a Unicode version that moves one into a refused one is noticed.
LOOKS_BLANK = {
    "Hangul filler": ("\u3164", "Lo"),
    "Hangul choseong filler": ("\u115f", "Lo"),
    "Hangul jungseong filler": ("\u1160", "Lo"),
    "halfwidth Hangul filler": ("\uffa0", "Lo"),
    "blank Braille pattern": ("\u2800", "So"),
    "combining grapheme joiner": ("\u034f", "Mn"),
    "variation selector": ("\ufe0f", "Mn"),
}


@pytest.mark.parametrize("character, category", LOOKS_BLANK.values(), ids=LOOKS_BLANK)
def test_text_that_looks_blank_but_is_a_letter_symbol_or_mark_is_accepted(client, character, category):
    assert unicodedata.category(character) == category
    created = client.post("/leads/", json={**LEAD, "title": character})
    assert (created.status_code, created.json()["title"]) == (200, character)
    assert [lead["title"] for lead in client.get("/leads/").json()] == [character]


# S9a: the lead list is read a page at a time, `limit` leads from `offset` on, never the whole table in one answer.
# The order is total (newest first, then the higher id), so pages neither repeat a lead nor leave one out. The answer
# is still a bare list: a full page is how a caller learns that there may be more.
MOMENT = datetime(2026, 1, 1)


def seed(session_factory, *moments):
    """One row for each `created_at` given, with the ids 1, 2, 3 and so on, straight into the database."""

    async def add():
        async with session_factory() as db:
            db.add_all(
                Lead(id=number, title="Old row", url=f"https://example.com/{number}", source="manual", tech_stack=[], created_at=moment)
                for number, moment in enumerate(moments, 1)
            )
            await db.commit()

    asyncio.run(add())


def page(client, query=""):
    response = client.get(f"/leads/?{query}")
    assert response.status_code == 200, response.text
    return [lead["id"] for lead in response.json()]


# Lead 1 is the newest; leads 2 to 6 are of one moment, as the leads of one sync are.
ORDER = [1, 6, 5, 4, 3, 2]


@pytest.mark.parametrize("query, ids", [
    ("", ORDER),
    ("limit=2", ORDER[:2]),
    ("limit=2&offset=2", ORDER[2:4]),
    ("limit=1&offset=5", ORDER[5:]),
    ("offset=4", ORDER[4:]),
    ("limit=500", ORDER),
    ("offset=6", []),  # past the end: an empty page, not an error
    ("offset=1000000", []),
    ("limit=1&limit=2", ORDER[:2]),  # sent twice: the last one counts
    ("LIMIT=1&page=2", ORDER),  # a name the route does not know is not read
])
def test_lead_list_is_one_page_of_a_total_order(client, session_factory, query, ids):
    seed(session_factory, MOMENT + timedelta(days=1), *[MOMENT] * 5)
    assert page(client, query) == ids


def test_pages_of_leads_from_one_moment_hold_every_lead_once(client, session_factory):
    seed(session_factory, *[MOMENT] * 7)
    pages = [page(client, f"limit=3&offset={offset}") for offset in (0, 3, 6)]
    assert pages == [[7, 6, 5], [4, 3, 2], [1]] and sum(pages, []) == page(client)


def test_lead_list_holds_100_leads_unless_asked_and_500_at_most(client, session_factory):
    seed(session_factory, *[MOMENT] * 501)
    assert page(client) == list(range(501, 401, -1))
    assert page(client, "limit=500") == list(range(501, 1, -1))


MANY_DIGITS = "9" * 40  # a whole number, and more than SQLite can hold: unbounded it was an `OverflowError`, a 500


@pytest.mark.parametrize("query, error", [
    ("limit=0", ("greater_than_equal", "limit", "Input should be greater than or equal to 1")),
    ("limit=-1", ("greater_than_equal", "limit", "Input should be greater than or equal to 1")),
    ("limit=501", ("less_than_equal", "limit", "Input should be less than or equal to 500")),
    (f"limit={MANY_DIGITS}", ("less_than_equal", "limit", "Input should be less than or equal to 500")),
    ("offset=-1", ("greater_than_equal", "offset", "Input should be greater than or equal to 0")),
    ("offset=1000001", ("less_than_equal", "offset", "Input should be less than or equal to 1000000")),
    (f"offset={MANY_DIGITS}", ("less_than_equal", "offset", "Input should be less than or equal to 1000000")),
    ("limit=abc", ("int_parsing", "limit", "Invalid value")),
    ("limit=2.5", ("int_parsing", "limit", "Invalid value")),
    ("limit=", ("int_parsing", "limit", "Invalid value")),
    ("offset=", ("int_parsing", "offset", "Invalid value")),
    ("limit=" + "9" * 5_000, ("int_parsing_size", "limit", "Invalid value")),  # too long for Python to read as a number
])
def test_page_outside_its_bounds_is_refused_and_the_value_is_not_repeated(client, session_factory, query, error):
    seed(session_factory, MOMENT)
    response = client.get(f"/leads/?{query}")
    assert response.status_code == 422
    # The whole answer: no `input`, no `ctx`. The sentence of a bound names the bound, which is ours, not what was sent.
    kind, name, sentence = error
    assert response.json() == {"detail": [{"type": kind, "loc": ["query", name], "msg": sentence}]}


# S16a: a request that declares a body above MAX_BODY_BYTES gets a fixed 413 before the body is read
LIMIT = 65_536
TOO_LARGE = {"detail": "Request body too large"}


def padded(size):
    """A valid lead of exactly `size` bytes: JSON allows spaces after the value."""
    return json.dumps(LEAD).ljust(size)


@pytest.mark.parametrize("method, path", [("POST", "/leads/"), ("POST", "/leads/sync"), ("GET", "/leads/"), ("PUT", "/no-such-path")])
def test_oversized_body_is_refused_on_every_route(client, fake_github, method, path):
    github = fake_github()
    response = client.request(method, path, content=padded(LIMIT + 1), headers=AS_JSON)
    assert (response.status_code, response.json()) == (413, TOO_LARGE)
    assert len(response.content) < 100
    assert github.calls == []
    assert client.get("/leads/").json() == []


def test_body_limit_is_exact(client):
    assert client.post("/leads/", content=padded(LIMIT), headers=AS_JSON).status_code == 200
    assert client.post("/leads/", content=padded(LIMIT + 1), headers=AS_JSON).status_code == 413
    assert len(client.get("/leads/").json()) == 1


@pytest.mark.parametrize("declared, status, body_asked_for", [(LIMIT + 1, 413, False), (LIMIT, 422, True)])
def test_oversized_body_is_never_read(client, declared, status, body_asked_for):
    # Straight to the app, with only a declared length: the test client would hand the body over unasked.
    asked, sent = [], []

    async def receive():
        asked.append("body")
        return {"type": "http.request", "body": b"", "more_body": False}

    async def send(message):
        sent.append(message)

    scope = {
        "type": "http", "asgi": {"version": "3.0"}, "http_version": "1.1", "method": "POST", "scheme": "http",
        "path": "/leads/", "raw_path": b"/leads/", "query_string": b"", "root_path": "",
        "headers": [(b"content-type", b"application/json"), (b"content-length", str(declared).encode())],
        "client": ("127.0.0.1", 50_000), "server": ("127.0.0.1", 8000),
    }
    asyncio.run(app(scope, receive, send))
    assert (sent[0]["status"], bool(asked)) == (status, body_asked_for)


def test_oversized_body_keeps_the_origin_rules(client):
    # Another site's write still gets its 403, and the dashboard's browser may read the 413.
    assert client.post("/leads/", content=padded(LIMIT + 1), headers={**AS_JSON, "Origin": EVIL}).status_code == 403
    allowed = client.post("/leads/", content=padded(LIMIT + 1), headers={**AS_JSON, "Origin": ALLOWED})
    assert (allowed.status_code, allowed.headers["access-control-allow-origin"]) == (413, ALLOWED)


@pytest.mark.parametrize("declared, status", [
    ("0065537", 413), ("9" * 5_000, 413), ("0065536", 200),
    # Not a plain number: not judged here, and never a crash. Counting the bytes that really arrive is S16b.
    ("abc", 200), ("-1", 200), ("+65537", 200), ("65537, 65537", 200), ("", 200),
])
def test_declared_length_is_judged_only_when_it_is_a_plain_number(client, declared, status):
    assert client.post("/leads/", content=json.dumps(LEAD), headers={**AS_JSON, "Content-Length": declared}).status_code == status


def test_body_limit_defaults_to_64_kb(defaults):
    assert defaults.MAX_BODY_BYTES == settings.MAX_BODY_BYTES == LIMIT


@pytest.mark.parametrize("size", ["0", "-1", "64", "32767", "64KB"])
def test_body_limit_has_a_floor(size):
    with pytest.raises(ValidationError):
        Settings(_env_file=None, MAX_BODY_BYTES=size)


def test_body_limit_floor_still_fits_the_fullest_lead(client, monkeypatch):
    floor = Settings.model_fields["MAX_BODY_BYTES"].metadata[0].ge
    monkeypatch.setattr(settings, "MAX_BODY_BYTES", floor)
    fullest = {"title": "😀" * 255, "source": "😀" * 255, "author": "😀" * 255, "tech_stack": ["😀" * 50] * 20, "url": "https://example.com/".ljust(255, "a")}
    body = json.dumps(fullest)  # the longest spelling: every character as two `\uXXXX`
    assert 20_000 < len(body) < floor
    assert client.post("/leads/", content=body, headers=AS_JSON).status_code == 200


# S16b: the bytes that really arrive are counted too, so a body without a usable `Content-Length` meets the same limit
def pieces(size, each=16_384):
    """A valid lead of `size` bytes, cut up the way a chunked body arrives."""
    body = padded(size).encode()
    return [body[start:start + each] for start in range(0, size, each)]


class SkippedWaits(selectors.DefaultSelector):
    """For a test's event loop: instead of waiting for the next timer, the clock is moved to it."""
    clock = 0.0

    def select(self, timeout=None):
        self.clock += timeout or 0
        return super().select(0 if timeout else timeout)


def skipping_loop():
    skipped = SkippedWaits()
    loop = asyncio.SelectorEventLoop(skipped)
    loop.time = lambda: skipped.clock
    return loop


def call_app(body, headers=None, method="POST", path="/leads/", target=app, waits=None):
    """Call the app as a server does, one piece of the body per `receive`. The test client always declares a length.

    `waits` holds the seconds before each piece is handed over (None: never), on a clock that skips the waiting.
    """
    asked, sent, cancelled, left = [], [], [], []

    async def receive():
        asked.append("piece")
        wait = waits[len(asked) - 1] if waits and len(asked) <= len(waits) else 0
        try:
            await (asyncio.Event().wait() if wait is None else asyncio.sleep(wait))
        except asyncio.CancelledError:
            cancelled.append("read")
            raise
        if len(asked) > len(body):
            return {"type": "http.disconnect"}
        return {"type": "http.request", "body": body[len(asked) - 1], "more_body": len(asked) < len(body)}

    async def send(message):
        sent.append(message)

    scope = {
        "type": "http", "asgi": {"version": "3.0"}, "http_version": "1.1", "method": method, "scheme": "http",
        "path": path, "raw_path": path.encode(), "query_string": b"", "root_path": "",
        "headers": [(name.lower().encode(), value.encode()) for name, value in {**AS_JSON, **(headers or {})}.items()],
        "client": ("127.0.0.1", 50_000), "server": ("127.0.0.1", 8000),
    }
    async def run():
        try:
            await asyncio.wait_for(target(scope, receive, send), 3_600)  # a broken deadline fails a test, not hangs it
        finally:
            left.extend(asyncio.all_tasks() - {asyncio.current_task()})

    with asyncio.Runner(loop_factory=skipping_loop if waits else None) as runner:
        try:
            runner.run(run())
            error = None
        except Exception as raised:
            error = raised
        clock = runner.get_loop().time()
    answer = b"".join(message.get("body", b"") for message in sent[1:])
    return SimpleNamespace(
        status=sent[0]["status"], headers=dict(sent[0]["headers"]), json=json.loads(answer) if answer.startswith(b"{") else None,
        asked=len(asked), messages=len(sent), error=error, clock=clock, cancelled=cancelled, left=len(left),
        connection=[value for name, value in sent[0]["headers"] if name.lower() == b"connection"],
    )


@pytest.mark.parametrize("headers, size, status, asked, stored", [
    ({}, 2 * LIMIT, 413, 5, 0),  # stopped at the piece that passes the limit: the last three are never asked for
    ({}, LIMIT + 1, 413, 5, 0),
    ({}, LIMIT, 200, 4, 1),
    ({"Content-Length": "10"}, 2 * LIMIT, 413, 5, 0),  # a declared length is not believed
    ({"Content-Length": "abc"}, 2 * LIMIT, 413, 5, 0),
    ({"Content-Length": "-1"}, 2 * LIMIT, 413, 5, 0),
    ({"Content-Length": "abc"}, 100, 200, 1, 1),
    ({"Content-Length": "100"}, 100, 200, 1, 1),
])
def test_body_is_counted_as_it_arrives(client, headers, size, status, asked, stored):
    answer = call_app(pieces(size), headers)
    assert (answer.status, answer.asked, answer.error) == (status, asked, None)
    assert (answer.json == TOO_LARGE) == (status == 413)
    assert len(client.get("/leads/").json()) == stored


@pytest.mark.parametrize("method, path", [("POST", "/leads/sync"), ("GET", "/leads/")])
def test_undeclared_body_is_left_unread_where_none_is_expected(client, fake_github, method, path):
    fake_github()
    answer = call_app(pieces(2 * LIMIT), method=method, path=path)
    assert (answer.status, answer.asked) == (200, 0)


def test_counted_body_keeps_the_origin_rules(client):
    foreign = call_app(pieces(2 * LIMIT), {"Origin": EVIL})
    assert (foreign.status, foreign.asked) == (403, 0)
    allowed = call_app(pieces(2 * LIMIT), {"Origin": ALLOWED})
    assert (allowed.status, allowed.headers[b"access-control-allow-origin"]) == (413, ALLOWED.encode())


@pytest.mark.parametrize("catches, messages", [(False, 1), (True, 2)])
def test_limit_passed_after_the_answer_began_cannot_become_a_413(catches, messages):
    # No route here answers before it has read the body. For one that did, the reading still stops; the error
    # goes on to the server, which closes the connection, or the route catches it and ends its own answer.
    async def answers_first(scope, receive, send):
        await send({"type": "http.response.start", "status": 200, "headers": []})
        try:
            while (await receive()).get("more_body"):
                pass
        except BodyTooLarge:
            if not catches:
                raise
        await send({"type": "http.response.body", "body": b"done"})

    answer = call_app(pieces(2 * LIMIT), target=BodyLimitMiddleware(answers_first))
    assert (answer.status, answer.messages, answer.asked) == (200, messages, 5)
    assert isinstance(answer.error, BodyTooLarge) is not catches


# S16d: the 413 closes the connection. Left open, uvicorn takes in and throws away the rest of the refused body,
# however long, and the connection loses its idle timeout (seen by driving both of its HTTP classes with no socket).
@pytest.mark.parametrize("body, headers, status, closes", [
    ([], {"Content-Length": str(LIMIT + 1)}, 413, True),  # declared too large
    (pieces(2 * LIMIT), {}, 413, True),  # counted too large
    (pieces(100), {}, 200, False),
    ([b"{}"], {}, 422, False),
    (pieces(100), {"Origin": EVIL}, 403, True),  # S16h, below
])
def test_only_the_413_and_the_foreign_403_close_the_connection(client, body, headers, status, closes):
    answer = call_app(body, headers)
    assert (answer.status, answer.headers.get(b"connection")) == (status, b"close" if closes else None)


# S16e: the whole body must be read within BODY_TIMEOUT_SECONDS of the first read, or the request is ended with 408.
# Nothing in uvicorn ends a request whose body trickles in: its only timer is for idle keep-alive connections.
TOO_SLOW = {"detail": "Request body took too long"}
SMALL = pieces(100, each=20)  # a valid lead in five pieces


@pytest.mark.parametrize("waits, asked", [
    ([0, None], 2),  # stalls after the first piece
    ([None], 1),  # never sends any of it
    ([12] * 5, 3),  # each piece comes soon enough, the whole does not: one deadline for the body, not one per piece
])
def test_body_that_takes_too_long_is_ended(client, waits, asked):
    answer = call_app(SMALL, waits=waits)
    assert (answer.status, answer.json, answer.headers.get(b"connection")) == (408, TOO_SLOW, b"close")
    assert (answer.asked, answer.clock, answer.error) == (asked, 30, None)
    assert (answer.cancelled, answer.left) == (["read"], 0)  # the waiting read is ended and no task is left behind
    assert client.get("/leads/").json() == []


def test_body_deadline_is_read_for_each_request(client, monkeypatch):
    monkeypatch.setattr(settings, "BODY_TIMEOUT_SECONDS", 7)
    answer = call_app(SMALL, waits=[0, None])
    assert (answer.status, answer.clock) == (408, 7)


def test_slow_body_inside_the_deadline_is_read_to_its_end(client):
    answer = call_app([b"{", b"}"], waits=[10, 10])
    assert (answer.status, answer.asked, answer.clock, answer.cancelled) == (422, 2, 20, [])


def test_body_deadline_ends_with_the_body():
    # Once the last piece is read, waiting on `receive` is waiting for the client to hang up: that is not timed.
    async def waits_for_the_hang_up(scope, receive, send):
        while (await receive())["type"] != "http.disconnect":
            pass
        await send({"type": "http.response.start", "status": 200, "headers": []})
        await send({"type": "http.response.body", "body": b"done"})

    answer = call_app([b"{}"], target=BodyLimitMiddleware(waits_for_the_hang_up), waits=[0, 100])
    assert (answer.status, answer.clock, answer.error) == (200, 100, None)


def test_body_deadline_defaults_to_30_seconds(defaults):
    assert defaults.BODY_TIMEOUT_SECONDS == settings.BODY_TIMEOUT_SECONDS == 30


@pytest.mark.parametrize("seconds", ["0", "-1", "4", "soon"])
def test_body_deadline_has_a_floor(seconds):
    with pytest.raises(ValidationError):
        Settings(_env_file=None, BODY_TIMEOUT_SECONDS=seconds)


# S16f: any answer that goes out while a request body is unread closes the connection, as the 413 and 408 do.
# A route that never reads gives the size limit and the deadline nothing to act on, and uvicorn would take in the rest.
CHUNKED = {"Transfer-Encoding": "chunked"}
CLOSE = [b"close"]


@pytest.mark.parametrize("method, path, headers, body, status, asked, connection", [
    # a body the route never reads
    ("GET", "/leads/", CHUNKED, pieces(2 * LIMIT), 200, 0, CLOSE),
    ("POST", "/leads/sync", CHUNKED, pieces(2 * LIMIT), 200, 0, CLOSE),
    ("GET", "/leads/", {"Content-Length": "5"}, [b"{   }"], 200, 0, CLOSE),  # small, but it may not have arrived yet
    ("GET", "/leads/", {"Content-Length": "abc"}, [], 200, 0, CLOSE),  # not a number: unsure, so close
    ("GET", "/leads/", {"Content-Length": ""}, [], 200, 0, CLOSE),
    ("GET", "/leads/", {"Content-Length": "0", **CHUNKED}, [], 200, 0, CLOSE),  # both: the server follows `chunked`
    # no body: the dashboard's page load and its sync keep their connection
    ("GET", "/leads/", {}, [], 200, 0, []),
    ("POST", "/leads/sync", {}, [], 200, 0, []),
    ("POST", "/leads/sync", {"Content-Length": "0"}, [], 200, 0, []),
    ("GET", "/leads/", {"Content-Length": "00"}, [], 200, 0, []),
    # a body read to its end
    ("POST", "/leads/", {"Content-Length": "100"}, pieces(100), 200, 1, []),
    ("POST", "/leads/", CHUNKED, SMALL, 200, 5, []),
    ("POST", "/leads/", {"Content-Length": "2"}, [b"{}"], 422, 1, []),
    # the refusals: still one header, not two
    ("POST", "/leads/", {"Content-Length": str(LIMIT + 1)}, [], 413, 0, CLOSE),
    ("POST", "/leads/", CHUNKED, pieces(2 * LIMIT), 413, 5, CLOSE),
])
def test_answer_closes_the_connection_only_while_a_body_is_unread(client, fake_github, method, path, headers, body, status, asked, connection):
    fake_github()
    answer = call_app(body, headers, method=method, path=path)
    assert (answer.status, answer.asked, answer.connection) == (status, asked, connection)


def test_slow_body_refusal_closes_the_connection_once(client):
    answer = call_app(SMALL, waits=[0, None])
    assert (answer.status, answer.connection) == (408, CLOSE)


@pytest.mark.parametrize("own", [None, b"keep-alive", b"close"])
def test_answer_after_part_of_the_body_closes_with_one_header(own):
    async def reads_one_piece(scope, receive, send):
        await receive()
        headers = [(b"content-length", b"4")] + ([(b"Connection", own)] if own else [])
        await send({"type": "http.response.start", "status": 200, "headers": headers})
        await send({"type": "http.response.body", "body": b"done"})

    answer = call_app(SMALL, target=BodyLimitMiddleware(reads_one_piece))
    assert (answer.status, answer.asked, answer.connection) == (200, 1, CLOSE)


# S16h: the 403 for another site's write is given outside the layer that closes for an unread body, so it closes
# the connection itself. That site's page can make the browser send a body of any length behind the request.
@pytest.mark.parametrize("method, headers, body", [
    ("POST", CHUNKED, pieces(2 * LIMIT)),
    ("POST", {"Content-Length": "100"}, pieces(100)),
    ("POST", {"Content-Length": str(LIMIT + 1)}, []),  # the 403 comes before the 413
    ("POST", {}, []),  # no body: closed all the same, a refused origin gains nothing from a kept connection
    ("DELETE", {}, []),
])
def test_refused_foreign_write_closes_the_connection_and_reads_nothing(client, method, headers, body):
    answer = call_app(body, {"Origin": EVIL, **headers}, method=method)
    assert (answer.status, answer.asked, answer.connection) == (403, 0, CLOSE)
    assert client.get("/leads/").json() == []


@pytest.mark.parametrize("method, origin, body", [
    ("POST", ALLOWED, pieces(100)),
    ("GET", ALLOWED, []),
    ("GET", EVIL, []),  # a safe method is not refused
])
def test_allowed_origin_and_safe_methods_keep_their_connection(client, method, origin, body):
    answer = call_app(body, {"Origin": origin}, method=method)
    assert (answer.status, answer.asked, answer.connection) == (200, len(body), [])


# S16g, S17: neither the app nor uvicorn ends a connection that is slow before the body, and the API has no login.
# How the server is run decides both, so the README's run advice is checked, and it may name only options uvicorn has.
def test_readme_run_advice_names_only_real_uvicorn_options():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    run_section = readme.split("### 3. Run the API Engine")[1].split("\n##")[0]
    commands = [line for line in readme.splitlines() if line.strip().startswith("uvicorn ")]
    named = set(re.findall(r"--[a-z][a-z0-9-]*", "\n".join([run_section, *commands])))
    real = {name for option in uvicorn_command.params for name in (*option.opts, *option.secondary_opts)}
    assert named - real == set()
    assert {"--reload", "--host", "--limit-concurrency"} <= named
    assert "127.0.0.1" in run_section and "reverse proxy" in run_section
    assert "0.0.0.0" in run_section and not any("0.0.0.0" in command for command in commands)
