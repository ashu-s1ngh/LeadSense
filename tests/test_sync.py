"""Saving fetched leads: the sync route and the scheduled job must behave the same."""
import asyncio
import inspect
import json
from datetime import datetime, timezone

import pytest
from sqlalchemy import select
from sqlalchemy.exc import OperationalError

from app.api.leads import sync_github_leads
from app.db.models import Lead
from app.schemas.lead import LeadCreate
from app.services.automation import auto_sync_github_gigs
from app.services.github import PER_PAGE, GitHubProvider
from app.services.leads import save_new_leads
from app.services.scorer import ProgressionEngine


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


def test_created_at_is_fresh_utc_and_matches_create_and_list(client, monkeypatch):
    moments = iter((
        datetime(2026, 1, 1, tzinfo=timezone.utc),
        datetime(2026, 1, 1, 0, 0, 1, tzinfo=timezone.utc),
        datetime(2026, 1, 1, 0, 0, 2, tzinfo=timezone.utc),
        datetime(2026, 1, 1, 0, 0, 3, tzinfo=timezone.utc),
    ))

    class Clock(datetime):
        @classmethod
        def now(cls, tz=None):
            assert tz is timezone.utc
            return next(moments)

    monkeypatch.setattr("app.db.models.datetime", Clock)
    created = {}
    for number in (1, 2):
        response = client.post(
            "/leads/",
            json={"title": f"Lead {number}", "url": url(number), "source": "manual"},
        )
        assert response.status_code == 200
        created[url(number)] = response.json()["created_at"]
        assert created[url(number)].endswith(("Z", "+00:00"))

    listed = {lead["url"]: lead["created_at"] for lead in client.get("/leads/").json()}
    assert listed == created
    assert len(set(created.values())) == 2


def test_manual_duplicate_url_returns_conflict_and_keeps_one_lead(client):
    payload = {"title": "Manual lead", "url": url(1), "source": "manual"}

    first = client.post("/leads/", json=payload)
    duplicate = client.post("/leads/", json=payload)

    assert first.status_code == 200
    assert (duplicate.status_code, duplicate.json()) == (
        409,
        {"detail": "A lead with this URL already exists."},
    )
    assert [lead["url"] for lead in client.get("/leads/").json()] == [url(1)]


def test_manual_lead_uses_the_shared_scorer(client):
    response = client.post(
        "/leads/",
        json={"title": "Manual lead", "url": url(1), "source": "manual", "tech_stack": ["python"]},
    )

    assert response.status_code == 200
    assert response.json()["comfort_score"] == 5
    assert client.get("/leads/").json()[0]["comfort_score"] == 5


@pytest.mark.parametrize(
    "url",
    [
        "https://localhost/gig/1",
        "https://service.local/gig/1",
        "https://admin.internal/gig/1",
        "https://127.0.0.1/gig/1",
        "https://192.168.1.10/gig/1",
        "https://[::1]/gig/1",
    ],
)
def test_manual_lead_rejects_local_or_private_urls(client, url):
    response = client.post(
        "/leads/",
        json={"title": "Private destination", "url": url, "source": "manual"},
    )

    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "url_not_public"
    assert client.get("/leads/").json() == []


@pytest.mark.parametrize("source", ["GitHub", "github", "GitHub "])
def test_manual_lead_cannot_claim_a_provider_source(client, source):
    response = client.post(
        "/leads/",
        json={"title": "Misattributed lead", "url": "https://example.com/gig/1", "source": source},
    )

    assert response.status_code == 422
    assert client.get("/leads/").json() == []


def test_manual_lead_may_link_to_a_public_ip_address(client):
    response = client.post(
        "/leads/",
        json={"title": "Public destination", "url": "https://8.8.8.8/gig/1", "source": "manual"},
    )

    assert response.status_code == 200
    assert response.json()["url"] == "https://8.8.8.8/gig/1"


def test_score_averages_skills_rounds_half_up_and_stays_within_zero_to_five():
    engine = ProgressionEngine()
    cases = (
        (["python", "fastapi", "django"], 4),
        (["python", "fastapi"], 5),
        (["python", "unknown"], 3),
        (["unknown"], 0),
        ([], 0),
        (["PYTHON"], 5),
        (["python"] * 10, 5),
    )

    for tech_stack, expected in cases:
        assert engine.calculate_score(tech_stack) == expected

    engine.my_skills["overpowered"] = 20
    engine.my_skills["underpowered"] = -20
    assert engine.calculate_score(["overpowered"]) == 5
    assert engine.calculate_score(["underpowered"]) == 0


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


# S15a: issues are written by strangers. An item no lead can be made of is skipped and counted; it does not fail the
# batch, and nothing it holds reaches the log. Without a user object or a login the author is "Unknown".
MARKER = "kept-out-of-sight"
SKIPPED = "GitHub sync skipped %d item(s) that failed validation"


def mixed_batch(issue):
    """Six usable items, numbered 1 to 6, among eight that are not: three and four in each half of the list."""

    def without(key, number, **fields):
        return {name: value for name, value in issue(number, **fields).items() if name != key}

    return [
        MARKER,  # not an object
        issue(1, login="alice"),
        without("title", 7, login=MARKER),
        {**issue(2), "user": None},
        {**issue(8, login=MARKER), "title": None},
        without("user", 3),
        without("html_url", 9, title=MARKER, login=MARKER),
        {**issue(4), "user": "octocat"},
        {**issue(10, title=MARKER), "user": {"login": 5}},
        {**issue(5), "user": {"login": None}},
        7, None, [MARKER],
        {**issue(6), "user": {}},
    ]


def shown(client, caplog, capsys):
    """The warnings of the GitHub client, and every text a skipped value could have got into."""
    warnings = [record.getMessage() for record in caplog.records if record.name == "app.services.github"]
    return warnings, caplog.text + "".join(capsys.readouterr()) + client.get("/leads/").text


@CALLERS
def test_bad_items_are_skipped_and_the_rest_is_stored(client, fake_github, issue, sync, caplog, capsys):
    batch = mixed_batch(issue)
    # In two answers of seven: one of fourteen would be cut to the first PER_PAGE (S15b).
    for answer, usable in ((batch[:7], (1, 2, 3)), (batch[7:], (4, 5, 6))):
        fake_github(answer)
        assert sync(client) == ([url(n) for n in usable] if sync is by_route else None)
    authors = {lead["url"]: lead["author"] for lead in client.get("/leads/").json()}
    assert authors == {url(1): "alice", **{url(n): "Unknown" for n in range(2, 7)}}
    warnings, texts = shown(client, caplog, capsys)
    assert warnings == [SKIPPED % 4] * 2 and MARKER not in texts


@CALLERS
def test_batch_of_only_bad_items_stores_nothing_and_is_no_failure(client, fake_github, sync, caplog, capsys):
    fake_github([MARKER, 7, None, [MARKER], {}, {"title": MARKER}])
    assert sync(client) == ([] if sync is by_route else None)  # 200 with an empty list, not a 502
    warnings, texts = shown(client, caplog, capsys)
    assert warnings == [SKIPPED % 6] and stored(client) == {}
    assert MARKER not in texts and "ailed" not in texts.replace(SKIPPED % 6, "")


def test_only_a_validation_error_counts_as_a_bad_item(fake_github, issue, monkeypatch):
    # A mistake of our own while a lead is built must stay loud, not be counted as GitHub's bad item.
    def broken(**fields):
        raise TypeError("our own mistake")

    monkeypatch.setattr("app.services.github.LeadCreate", broken)
    fake_github([issue(1)])
    with pytest.raises(TypeError, match="our own mistake"):
        asyncio.run(GitHubProvider().fetch_leads("fastapi"))


# S15b: the request asks for PER_PAGE issues, newest first, and no more than that are taken from the answer. A longer
# list is cut before anything in it is looked at, and the rest is counted in one warning: it is not a failed sync.
IGNORED = "GitHub answer held %d item(s) more than asked for; they were ignored"


def test_request_asks_for_as_many_items_as_are_taken(fake_github):
    github = fake_github()
    asyncio.run(GitHubProvider().fetch_leads("fastapi"))
    asked = {"q": '"fastapi" state:open type:issue', "sort": "created", "order": "desc", "per_page": PER_PAGE}
    assert github.calls[0][1]["params"] == asked and PER_PAGE == 10


@CALLERS
@pytest.mark.parametrize("surplus, warned", [(0, []), (1, [IGNORED % 1]), (4_990, [IGNORED % 4_990])])
def test_only_the_first_items_asked_for_are_taken(client, fake_github, issue, sync, caplog, capsys, surplus, warned):
    first = [url(n) for n in range(1, PER_PAGE + 1)]
    rest = [issue(PER_PAGE + n, title=MARKER, login=MARKER) for n in range(1, surplus + 1)]
    fake_github([issue(n) for n in range(1, PER_PAGE + 1)] + rest)
    assert sync(client) == (first if sync is by_route else None)
    assert sorted(stored(client)) == sorted(first)
    warnings, texts = shown(client, caplog, capsys)
    assert warnings == warned and MARKER not in texts


@CALLERS
def test_answer_is_cut_before_its_items_are_judged(client, fake_github, issue, sync, caplog, capsys):
    # What bounds the work: nothing past the first PER_PAGE is looked at, also when none of those is usable.
    fake_github([None] * PER_PAGE + [issue(1), MARKER, None])
    assert sync(client) == ([] if sync is by_route else None)
    warnings, texts = shown(client, caplog, capsys)
    assert warnings == [IGNORED % 3, SKIPPED % PER_PAGE] and stored(client) == {} and MARKER not in texts


# S15c: what the JSON parser lets through that JSON does not have. `NaN` and `Infinity`, a key written twice (the
# last one counts, as for any reader of that answer) and half of a UTF-16 pair, written `\ud800`: text that cannot be
# encoded. In a field that is read, each ends in one of two ways: the item is skipped and counted, or it is stored
# as a plain lead that can be listed again. Sent as bytes: a dict cannot hold a key twice, nor `NaN` as JSON text.
def odd(title='"odd"', html_url=f'"{url(2)}"', user='{"login": "bob"}', more=""):
    return f'{{"title": {title}, "html_url": {html_url}, "user": {user}{more}}}'


GOOD = odd('"good"', f'"{url(1)}"', '{"login": "alice"}')
HIDDEN = f'{{"login": "{MARKER}"}}'
HALF = r"\ud800"
HALF_AS_BYTES = "\ud800"  # not escaped: three bytes that are not UTF-8, which this parser takes all the same
ODD_ITEMS = {  # the item as GitHub would write it: the title and author it is stored with, or None when it is skipped
    "NaN as title": (odd(title="NaN", user=HIDDEN), None),
    "NaN as url": (odd(f'"{MARKER}"', html_url="NaN"), None),
    "NaN as user": (odd(user="NaN"), ("odd", "Unknown")),
    "NaN as login": (odd(f'"{MARKER}"', user='{"login": NaN}'), None),
    "Infinity as login": (odd(f'"{MARKER}"', user='{"login": -Infinity}'), None),
    "NaN and Infinity unread": (odd(more=', "score": NaN, "rank": [Infinity, -Infinity]'), ("odd", "bob")),
    "title twice": (odd(more=', "title": "last"'), ("last", "bob")),
    "url twice, the last one bad": (odd(f'"{MARKER}"', more=', "html_url": "http://github.com/acme"'), None),
    "url twice, the last one good": (odd(html_url=f'"http://{MARKER}.example/"', more=f', "html_url": "{url(2)}"'), ("odd", "bob")),
    "user twice": (odd(user=HIDDEN, more=', "user": null'), ("odd", "Unknown")),
    "login twice": (odd(user=f'{{"login": "{MARKER}", "login": "last"}}'), ("odd", "last")),
    "unread key twice": (odd(more=', "score": 1, "score": 2'), ("odd", "bob")),
    "half pair in title": (odd(f'"{MARKER} {HALF}"'), None),
    "half pair in url": (odd(f'"{MARKER}"', html_url=f'"{url(2)}{HALF}"'), None),
    "half pair as user": (odd(user=f'"{HALF}"'), ("odd", "Unknown")),
    "half pair in login": (odd(f'"{MARKER}"', user=f'{{"login": "{MARKER}{HALF}"}}'), None),
    "half pair unread": (odd(more=f', "body": "{HALF}", "{HALF}": 1'), ("odd", "bob")),
    "half pair as bytes in title": (odd(f'"{MARKER} {HALF_AS_BYTES}"'), None),
    "half pair as bytes unread": (odd(more=f', "body": "{HALF_AS_BYTES}"'), ("odd", "bob")),
    "whole pair in title": (odd(r'"\ud83d\ude00"'), ("\N{GRINNING FACE}", "bob")),
}


@CALLERS
@pytest.mark.parametrize("item, lead", ODD_ITEMS.values(), ids=ODD_ITEMS)
def test_odd_json_item_is_skipped_or_stored_as_a_plain_lead(client, fake_github, sync, caplog, capsys, item, lead):
    # The odd one first: the good one must outlive it.
    fake_github(body=f'{{"items": [{item}, {GOOD}]}}'.encode(errors="surrogatepass"))
    assert sync(client) == ([url(2)] * bool(lead) + [url(1)] if sync is by_route else None)
    listed = client.get("/leads/")
    leads = {row["url"]: (row["title"], row["author"]) for row in json.loads(listed.content.decode())}
    assert listed.status_code == 200 and leads == {url(1): ("good", "alice"), **({url(2): lead} if lead else {})}
    warnings, texts = shown(client, caplog, capsys)
    assert warnings == [SKIPPED % 1] * (not lead) and MARKER not in texts


@CALLERS
def test_login_with_nothing_in_it_is_no_login(client, fake_github, issue, sync, caplog, capsys):
    # One meaning for "no author" in the table. Only for text: an empty value of another type is not a login at all.
    logins = ["", "   ", "\t", " alice ", 0, False, []]
    fake_github([issue(number, login=login) for number, login in enumerate(logins, 1)])
    sync(client)
    authors = {lead["url"]: lead["author"] for lead in client.get("/leads/").json()}
    assert authors == {url(1): "Unknown", url(2): "Unknown", url(3): "Unknown", url(4): "alice"}
    assert shown(client, caplog, capsys)[0] == [SKIPPED % 3]


# S40a: the rule for lead text is `LeadCreate`'s, so it holds for an issue as for a lead typed in by hand. An item
# whose title or login holds a control or invisible formatting character is skipped and counted, not cleaned; a
# line end around the text is no such character.
@CALLERS
def test_item_with_control_characters_is_skipped_and_the_rest_is_kept(client, fake_github, issue, sync, caplog, capsys):
    fake_github([
        issue(2, title=f"{MARKER} \u202egpj.exe"), issue(1, title="first"), issue(3, title=f"{MARKER}\x00b"),
        issue(4, login=f"{MARKER}\u200b"), issue(5, title="last\n"),
    ])
    assert sync(client) == ([url(1), url(5)] if sync is by_route else None)
    warnings, texts = shown(client, caplog, capsys)
    assert warnings == [SKIPPED % 3] and stored(client) == {url(1): "first", url(5): "last"} and MARKER not in texts


# S40b: a joiner between two other characters is part of the text, so such an issue is a lead like any other: a
# family emoji, the rainbow flag (its joiner follows a variation selector) and a Persian word. One that ends in a
# joiner is still skipped.
JOINED = ["\N{MAN}\u200d\N{WOMAN}\u200d\N{GIRL}", "\N{WAVING WHITE FLAG}\ufe0f\u200d\N{RAINBOW}", "\u0645\u06cc\u200c\u062e\u0648\u0627\u0647\u0645"]


@CALLERS
def test_item_with_a_joiner_between_two_characters_is_kept(client, fake_github, issue, sync, caplog, capsys):
    fake_github([issue(4, title=f"{MARKER}\u200d")] + [issue(number, title=text, login=text) for number, text in enumerate(JOINED, 1)])
    assert sync(client) == ([url(1), url(2), url(3)] if sync is by_route else None)
    leads = {lead["url"]: (lead["title"], lead["author"]) for lead in client.get("/leads/").json()}
    assert leads == {url(number): (text, text) for number, text in enumerate(JOINED, 1)}
    warnings, texts = shown(client, caplog, capsys)
    assert warnings == [SKIPPED % 1] and MARKER not in texts


# S41: a row with the source "GitHub" is shown as GitHub's, so a lead from there links to `https://github.com/` or it
# is skipped and counted like any other bad item. Exactly that host on the default port, as the validator read the
# URL: no look-alike, no longer or shorter name, no other port. The rule is the provider's; a lead typed in by hand
# may link anywhere.
ELSEWHERE = [
    "evil.example", "github.com.evil.example", "evilgithub.com", "www.github.com", "api.github.com", "github.com.",
    "github.com:8443", "g\N{LATIN SMALL LETTER DOTLESS I}thub.com", "github.com@evil.example",  # the last: the validator's
]


@CALLERS
def test_lead_from_github_links_to_github_or_is_skipped(client, fake_github, issue, sync, caplog, capsys):
    others = [{**issue(number), "html_url": f"https://{host}/{MARKER}"} for number, host in enumerate(ELSEWHERE, 2)]
    fake_github(others + [issue(1)])
    assert sync(client) == ([url(1)] if sync is by_route else None)
    warnings, texts = shown(client, caplog, capsys)
    assert warnings == [SKIPPED % len(ELSEWHERE)] and sorted(stored(client)) == [url(1)] and MARKER not in texts


@CALLERS
def test_github_link_is_stored_as_the_validator_reads_it(client, fake_github, issue, sync, caplog, capsys):
    # Judged and stored are one and the same text: what is kept can only say `https://github.com/`.
    written = ["https://GITHUB.COM/acme/repo/issues/1", "https://github.com:443/acme/repo/issues/2", url(3),
               "https://\N{FULLWIDTH LATIN SMALL LETTER G}ithub.com/acme/repo/issues/4"]
    fake_github([{**issue(number), "html_url": text} for number, text in enumerate(written, 1)])
    assert sync(client) == ([url(n) for n in (1, 2, 3, 4)] if sync is by_route else None)
    assert sorted(stored(client)) == [url(n) for n in (1, 2, 3, 4)] and shown(client, caplog, capsys)[0] == []


def test_lead_typed_in_by_hand_may_link_anywhere(client):
    created = client.post("/leads/", json={"title": "Fix my API", "url": "https://example.com/gig/1", "source": "manual"})
    assert (created.status_code, created.json()["url"]) == (200, "https://example.com/gig/1")


@pytest.mark.parametrize("caller", [sync_github_leads, auto_sync_github_gigs])
def test_callers_do_not_build_rows_themselves(caller):
    source = inspect.getsource(caller)
    assert "save_new_leads(" in source and "Lead(" not in source
