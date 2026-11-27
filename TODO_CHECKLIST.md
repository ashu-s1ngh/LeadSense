# LeadSense TODO checklist

Last updated: 2026-11-27 (session 2, sixth pass: completeness check of the second tester's findings, nine more sub-points written into their items, no new item, no code change. Fifth pass, checkout `leadsense-next` at commit `016a7c1`: second independent test run, 12 findings re-run and recorded, new item S37, sub-points on S10, S11, S35, S36, B4; no code change, 62 tests pass, nothing committed. Fourth pass: S34 and B7 done, new item S36. Second pass: 1.3 done. First pass: `.venv` rebuilt, docs checked against the code and found to match, B11 got one sub-point. Before that, session 1, seventh pass: independent test run, findings merged in; S1, S14, S2, S3, S5, S6 done).

Items marked **tester** were found or re-confirmed on 2026-11-27 by a separate agent that had not seen these docs, and were then checked again before being written here. A table at the end of this file maps each of its 25 findings to the item that holds it. Items marked **second tester** come from a second such agent, run later the same day on the code after 1.3, S34 and B7; its 12 findings have their own table at the very end.

How to use this file
- Security is the top priority. The security phase is first and is done first.
- Every item is self-contained: why, files, steps, tests, done-when.
- Items are small on purpose. One item per request, then the full pytest suite, then update the three docs.
- Mark an item `[x]` only when its "done when" line is true and the full suite passes.
- Every new defence gets a mutation check: switch the defence off by hand, see its test fail, switch it back on.
- Evidence tags: **confirmed** = reproduced by an offline probe on 2026-11-27 (see `PROJECT_JOURNAL.md`); **read** = seen in the code only.
- IDs are stable. New items get the next free number; finished items stay in place, ticked.

Standing rules (from the owner)
- Tests: concise, offline pytest. Mock all HTTP, GitHub API and network calls. No tokens, no logins.
- Stay inside the repo root. `TMPDIR` must point inside it (`.venv/tmp`).
- Keep `TODO_CHECKLIST.md`, `PROJECT_JOURNAL.md` and `PROJECT_WALKTHROUGH_AND_LESSONS.md` up to date with every task.

Commands
```bash
export TMPDIR="$PWD/.venv/tmp" PIP_CONFIG_FILE=/dev/null PIP_NO_CACHE_DIR=1
.venv/bin/python -m pytest          # 62 passed
```

Counts: 14 done, 64 open (30 security, 1 harness, 12 bugs, 15 quality, 6 features). One of the open security items, S12, is on hold.

Next in order: B1 with B2 (the sync button), then S8 (remove `temp.py`), then tier 2 from S7. 1.3, S34 and B7 are done.

---

## Phase S: security (top priority)

The test harness that these items need (1.1 and 1.2 in the next phase) is in place.

Recommended order
0. Found by the independent test, critical: S34 (done).
1. Reachable today from any web page, or leaking data: S1, S14, S2, S3, S5, S6, S8.
2. Hardening of the API and the GitHub client: S7, S37, S16, S4, S15, S9, S10, S11, S17, S18, S36, S19, S20, S25.
3. Supply chain and dashboard: S21, S22, S13, S23, S24, S35.
4. Process: S30, S31, S32, S29.
5. Gates for future features (do with the feature): S26, S27, S28, S33.
6. On hold by the owner: S12.

### Tier 0: critical, from the independent test

- [x] S34 One lead with a long non-ASCII URL makes `GET /leads/` fail for good (**tester**, **confirmed**; done 2026-11-27 together with B7: `URL_MAX_LENGTH = 255` and the `url_fits_the_column` validator on `LeadCreate` (422, error type `url_too_long`), standalone `LeadResponse` with `url: str`, the provider skips items that fail validation and logs only a count; 5 tests (6 cases) in `tests/test_security.py`; 5 mutation checks)
  - Why: `POST /leads/` with `"url": "https://example.com/" + "é"*400` answers 500, but the row is saved. Pydantic accepts the URL (it counts 420 characters), then percent-encodes it to more than 2,083 characters when it is stored. On the way out `LeadResponse` validates the stored text as a URL again, finds it too long, and every later `GET /leads/` returns 500 until the row is deleted by hand. The same URL coming from GitHub through the scheduled job is saved too ("Successfully auto-synced 1 new gigs!") with the same result. One request, or one GitHub issue, takes the dashboard down.
  - Files: `app/schemas/lead.py`, `app/api/leads.py`, `app/services/github.py`.
  - Steps:
    1. Output must never re-validate stored data: make `LeadResponse` a standalone model with `url: str` (this is B7).
    2. Input: check the length of the final, encoded URL (`len(str(url)) <= 255`, the column size) in `LeadCreate`, so the row is refused with 422 before it is saved.
    3. Provider: an item whose URL fails this check is skipped, not fatal (joins S15).
  - Tests: the long `é` URL gives 422 on `POST /leads/` and nothing is stored; a row with an over-long URL placed straight into the database is still listed with 200; the job skips such an item and saves the others.
  - Done when: tests pass and the mutation checks (remove the length check; put `HttpUrl` back on the response) fail as expected.
  - Result: mutation checks run and seen red: no length check (3 tests fail), `HttpUrl` back on the response (2), provider does not skip (1), `from_attributes` off (1), rejected item written to the log (1). Left open on purpose: other bad items from GitHub (`user: null`, missing title) still fail the whole batch, that is S15; `/leads/sync` still answers 500 on any new lead, that is B1.

### Tier 1: reachable today

- [x] S1 CORS allows every site, with credentials (**confirmed**; done 2026-11-27: `CORS_ORIGINS` allow-list, no credentials, `GET`/`POST` only; 5 tests (10 cases) in `tests/test_security.py`; opening the dashboard from `file://` no longer works, see README)
  - Why: a preflight from `https://evil.example` gets `access-control-allow-origin: https://evil.example` and `access-control-allow-credentials: true`. Any web page the owner visits can read all leads and create new ones on the local API.
  - Files: `app/main.py`, `app/core/config.py`.
  - Steps: add a `CORS_ORIGINS` setting (default: the local dashboard origins only), refuse `*` and `null` at start-up, set `allow_credentials=False`, list only `GET`, `POST` and the `Accept`/`Content-Type` headers.
  - Tests: allowed origin gets the header; `https://evil.example` does not; settings with `*` raise.
  - Done when: tests pass and the mutation check fails as expected.

- [x] S14 Cross-site requests can still trigger writes after S1 (**confirmed** for the mechanism: `POST /leads/sync` needs no body and no special header; done 2026-11-27: `reject_foreign_origin_writes` middleware in `app/main.py`, 403 for a foreign or `null` origin; 3 tests (5 cases))
  - Why: CORS only stops a page from reading the answer. A browser still sends a "simple" request, so any page can fire `POST /leads/sync` in a loop and burn the GitHub quota. (`POST /leads/` is safer: a `text/plain` JSON body is rejected with 422, so it needs a preflight.)
  - Files: `app/main.py` (small middleware), `app/core/config.py`.
  - Steps: for every non-GET/HEAD/OPTIONS request, if an `Origin` header is present and not in `CORS_ORIGINS`, answer 403 with a fixed sentence. Requests without `Origin` (curl, the scheduler, tests) pass.
  - Tests: `POST /leads/sync` with `Origin: https://evil.example` gives 403 and the fake GitHub is never called; allowed origin and no origin pass.
  - Done when: tests pass. Do right after S1.

- [x] S2 `/leads/sync` returns internal error text (**confirmed**; done 2026-11-27: `ProviderError`/`RateLimitError` in `app/services/github.py`, route answers 502 or 429 with fixed sentences and logs the real error; 2 tests (6 cases))
  - Why: `HTTPException(500, detail=str(e))` sent `secret internal detail` straight to the client. Raw exception text can leak URLs, tokens and file paths.
  - Files: `app/api/leads.py`, `app/services/github.py`.
  - Steps: add `ProviderError` and `RateLimitError`; the route answers 502 or 429 with a fixed sentence and logs the real error on the server.
  - Tests: provider raising gives 502 and the secret text is absent from the body; rate limit gives 429.
  - Done when: tests pass.

- [x] S3 `keyword` is not validated (**read**; done 2026-11-27: `KEYWORD_PATTERN` in `app/services/github.py`, used by the route (`Query(pattern=...)`, 422) and checked again in the provider (`ValueError`); 3 tests (18 cases))
  - Why: `keyword` goes into the GitHub search string as `"{keyword}" state:open type:issue`. A quote in the keyword breaks out of the phrase and lets a caller add their own search qualifiers. There is no length limit either.
  - Files: `app/api/leads.py`, `app/services/github.py`.
  - Steps: one shared pattern (letters, digits, space, `+ . # -`, 1 to 50 chars) used by the route (`Query(pattern=...)`) and checked again inside the provider, so the scheduled job is covered too.
  - Tests: `keyword=a" repo:x/y` gives 422 and the fake GitHub is never called; the provider raises `ValueError` for the same input.
  - Done when: tests pass.

- [x] S5 Scheduler calls GitHub every 30 seconds (**read**; done 2026-11-27: `SYNC_INTERVAL_MINUTES` (default 60, floor 5), `SCHEDULER_ENABLED`, `build_scheduler()` in `app/main.py` with `max_instances=1` and `coalesce=True`; 3 tests (6 cases))
  - Why: `minutes=0.5` was left in after testing (the comment says to change it to 60). Unauthenticated search allows about 10 requests a minute, so this wastes quota and can get the IP limited. Runs can also overlap.
  - Files: `app/main.py`, `app/core/config.py`.
  - Steps: `SYNC_INTERVAL_MINUTES` setting (default 60, minimum 5), `max_instances=1`, `coalesce=True`, and `SCHEDULER_ENABLED` (default true) so development and tests can switch it off.
  - Tests: build the scheduler through a small helper and assert the job's interval and `max_instances`; with `SCHEDULER_ENABLED=false` no job is added.
  - Done when: tests pass.

- [x] S6 SQL echo is on (**confirmed**, visible in probe output; done 2026-11-27: `DB_ECHO` setting, default off; 1 test)
  - Why: `echo=True` prints every SQL statement with its values (lead titles, authors, URLs) to the console and to any log collector.
  - Files: `app/db/session.py`, `app/core/config.py`.
  - Steps: `DB_ECHO: bool = False` setting.
  - Tests: default settings give `engine.echo is False`.
  - Done when: test passes.

- [ ] S8 Remove `temp.py` (**read**)
  - Why: a scratch script at the repo root that calls the Hacker News API as soon as it is run or imported. Not part of the app, and a trap for any tool that imports every module.
  - Files: delete `temp.py`.
  - Tests: a test asserts that no tracked top-level `.py` file exists outside `app/`, `alembic/`, `tests/`.
  - Done when: file gone, test passes. Needs no harness.

### Tier 2: hardening the API and the GitHub client

- [ ] S7 `LeadCreate` accepts unbounded and empty input (**confirmed**: a 2 MB title with 5,000 tags was stored; an empty title and `http://localhost/x` were accepted)
  - Why: one request can store megabytes, and the columns are `String(255)` (SQLite does not enforce it, another database would fail). Already good: unknown fields such as `id` and `comfort_score` are ignored, and `javascript:` URLs are rejected.
  - Files: `app/schemas/lead.py`.
  - Also seen by the **tester**: an 8 MB title was stored and `GET /leads/` then returned 8.4 MB; a 10,000-character author and 50,000 tags were accepted; URLs with a user name and password inside (`https://user:secret@e.com/4`) were stored; a lone surrogate in a JSON title (`"\ud800"`) gives 500 (`UnicodeEncodeError`).
  - Steps: `Field(min_length=1, max_length=255)` on `title` and `source`, `author` max 255, URL max 255 (see S34), no user name or password in URLs, `https` only for manual input, `tech_stack` max 20 items of 1 to 50 chars, strip surrounding whitespace, refuse text that cannot be encoded as UTF-8, `extra="forbid"`.
  - **Second tester** (confirmed): a 300-character title and a 5,000-character `source` were stored in `String(255)` columns; a 2 MB title with 50,000 tags was stored (the tester used 5 MB and 200,000). `POST /leads/` with `"source": "GitHub"` and `"url": "https://github.com@evil.example/a"` was accepted: the host is `evil.example`, `github.com` is only the user name, and the row then looks like a GitHub lead on the dashboard. Added step: a manual lead must not be able to claim a provider's name; set `source` to `manual` in the route (or refuse the names in use by providers). Add one test for it.
  - Tests: over-long title, empty title, 21 tags, a 300-char URL, a URL with credentials, a lone surrogate and an unknown field each give 422.
  - Done when: tests pass.

- [ ] S37 Some JSON bodies crash the server instead of getting a 4xx (**second tester**, **confirmed** 2026-11-27)
  - Why: three kinds of body on `POST /leads/` raise an unhandled error, so the caller gets a bare 500 and the server log gets a traceback. Each needs only a few bytes to a few kilobytes, so the body size limit (S16) does not stop them.
    1. Deep nesting: `{"title": [[[...]]], ...}` with 5,000 opening and 5,000 closing brackets (10 KB) raises `RecursionError` in the JSON parser. 500 levels is fine (422). Unclosed brackets are fine (422).
    2. `NaN` or `Infinity`: `{"title": NaN, ...}` or `"tech_stack": [Infinity]` is refused by validation, but building the 422 answer then raises `ValueError: Out of range float values are not JSON compliant`, because the answer repeats the input (see S36).
    3. Lone surrogate: `"title": "\ud800"` raises `UnicodeEncodeError` (already listed under S7; keep the test there or here, not both).
  - Files: `app/main.py` (handlers), `app/schemas/lead.py` (surrogate check, with S7).
  - Steps: handle `RecursionError` raised while reading the body and answer 400 with a fixed sentence; S36 (drop `input` from 422 answers) removes case 2, so do S36 first or together; case 3 is the UTF-8 check in S7.
  - Tests: each of the three bodies gets a 4xx with a fixed body, nothing is stored, and `GET /leads/` still answers 200 afterwards.
  - Done when: tests pass and the mutation check (remove the handler) fails as expected.

- [ ] S16 Request body size limit (**confirmed**: a 2 MB body was accepted)
  - Why: uvicorn and FastAPI set no limit, so a client can send a body of any size and the server reads all of it into memory before validation.
  - Files: `app/main.py` (middleware), `app/core/config.py`.
  - Steps: reject when `Content-Length` is above `MAX_BODY_BYTES` (default 65,536) with 413; reject bodies without a valid `Content-Length` on POST.
  - Tests: 70 KB body gives 413; normal body passes.
  - Done when: tests pass.

- [ ] S4 GitHub client has no timeout, no headers, no rate-limit handling (**read**)
  - Why: `aiohttp.ClientSession()` with defaults can hang for 5 minutes; GitHub asks for a `User-Agent`; 403/429 rate limits are reported as a generic failure.
  - Files: `app/services/github.py`, `app/core/config.py`.
  - Steps: `ClientTimeout(total=10)`, `Accept: application/vnd.github+json` and `User-Agent` headers, optional `GITHUB_TOKEN` as `SecretStr` sent as `Authorization: Bearer`, `X-GitHub-Api-Version` header, `allow_redirects=False`, TLS checks left on, wrap `aiohttp.ClientError` and timeouts in `ProviderError`. **Tester** confirmed the effective timeout today is aiohttp's default (`total=300`, `sock_connect=30`), so a stalled GitHub can hold the sync button for five minutes. (The 403/429 mapping to `RateLimitError` was done with S2.)
  - **Second tester**: confirmed that `ClientSession()` is called with no arguments and `get` only with `params`. By reading only: the size of GitHub's answer is not capped. Added step: refuse an answer whose `Content-Length` is above a fixed limit (for example 1 MB) and read at most that many bytes before parsing; one test with an oversized fake answer raising `ProviderError`.
  - Tests: the fake session records its kwargs (timeout, headers, no redirect); a timeout raises `ProviderError`; the token never appears in `repr(settings)` or in any raised message.
  - Done when: tests pass.

- [ ] S15 Treat GitHub's answer as untrusted input (**tester**, **confirmed**)
  - Why: issue titles and logins are written by strangers. Confirmed: one good item plus one bad item saves 0 rows (`user: null`, a missing title, `items: null` and a list instead of an object all fail the whole batch); a 5,000-item answer and a 2 MB title were stored in full; `http://evil.example/phish?x=1` was stored as a "GitHub" lead. A single odd issue blocks all syncing until it leaves the first 10 results.
  - Files: `app/services/github.py`.
  - Steps: require `html_url` to start with `https://github.com/`; cut `title` to 255 chars; `user` may be `null` (author `Unknown`); skip a bad item and log a count; refuse a non-JSON content type; accept at most `per_page` items.
  - Already in place since S34 (2026-11-27): the loop in `fetch_leads` skips an item that raises `ValidationError` and logs a count. Extend that same loop here (`KeyError`, `TypeError`, `AttributeError` for missing or `null` fields); do not add a second one.
  - **Second tester** (confirmed, after S34): `user: null` (`AttributeError`), a missing `title` (`KeyError`) and an item that is not an object, such as a plain string (`TypeError`), each still drop the whole batch: the job saves 0 of 3 and the route answers 502. `http://evil.example/phish` as `html_url` was stored with source `GitHub`. Add the non-object item to the test batch.
  - Tests: a batch with one good item, one `user: null`, one non-GitHub URL and one missing title stores exactly the valid ones.
  - Done when: tests pass.

- [ ] S9 `GET /leads/` returns the whole table (**read**)
  - Why: no limit. The response and the dashboard grow without bound.
  - Files: `app/api/leads.py`, `frontend/index.html` (only if the page needs more than the default).
  - Steps: `limit` (default 100, max 500) and `offset` (min 0) query parameters.
  - **Second tester** (confirmed): after one oversized lead was stored, `GET /leads/` answered 2.2 MB in one piece (5.8 MB in the tester's run).
  - Tests: 3 seeded leads with `limit=2` return 2; `limit=501` gives 422.
  - Done when: tests pass.

- [ ] S10 Host check, security headers, dashboard served by the API (**confirmed**: `Host: evil.example` gets 200; responses carry no security headers; **tester**: `GET /leads` with `Host: evil.example` answers 307 with `location: http://evil.example/leads/`)
  - Why: without a host check, DNS rebinding lets a hostile site talk to the local API as if it were same-origin. No `X-Content-Type-Options`, `X-Frame-Options` or `Referrer-Policy`. The dashboard is opened from `file://`, whose origin is `null` and cannot be put on a CORS allow-list safely.
  - Files: `app/main.py`, `app/core/config.py`, `README.md`.
  - Steps: `TrustedHostMiddleware` with an `ALLOWED_HOSTS` setting (default `127.0.0.1`, `localhost`); a small headers middleware; mount `frontend/` at `/dashboard/` (the API's own origins on port 8000 are already in the `CORS_ORIGINS` default, so the mounted page passes the S14 check; if the API runs on another port, that origin must be added).
  - **Second tester** (confirmed): `POST /leads` with `Host: evil.example` answers 307 with `Location: http://evil.example/leads/`, so the redirect is built from the untrusted header; the host check closes it. Also, a write with no `Origin` header but with `Sec-Fetch-Site: cross-site` is accepted. Browsers send `Origin` on every cross-site `POST`, so this is not a hole today; as a cheap second line, the write check can also refuse `Sec-Fetch-Site: cross-site` (add one test case if done).
  - Tests: wrong `Host` gives 400; headers present on API and dashboard answers; `/dashboard/` returns the page. Tests then use `TestClient(app, base_url="http://127.0.0.1:8000")`.
  - Done when: tests pass. Do after S1.

- [ ] S11 Sync cooldown (**read**)
  - Why: anything that can reach the API can press sync in a loop and burn the GitHub quota.
  - Files: new `app/services/limits.py`, `app/api/leads.py`, `app/core/config.py`.
  - Steps: `Cooldown(seconds, clock)`; the route answers 429 with `Retry-After` inside the window; `SYNC_COOLDOWN_SECONDS` default 10. Not shared with the scheduled job.
  - **Second tester** (confirmed): 40 `POST /leads/sync` calls in a row gave 40 answers of 200 and 40 calls to GitHub.
  - Tests: two calls with a hand-moved clock: the second is 429, then 200 after the window.
  - Done when: tests pass.

- [ ] S17 Interactive API docs are open, and nothing says which address to bind (**confirmed**: `/docs`, `/redoc`, `/openapi.json` return 200)
  - Why: the docs pages load scripts from a CDN and describe every endpoint. Fine in development, not wanted once the API is reachable by others. The README does not warn against `--host 0.0.0.0`, which would expose an API with no login to the whole network.
  - Files: `app/main.py`, `app/core/config.py`, `README.md`.
  - Steps: `ENABLE_DOCS` setting (default false) that sets `docs_url`, `redoc_url`, `openapi_url` to `None`; README: run on `127.0.0.1` only until S12 is done.
  - Tests: default gives 404 for all three paths; enabled gives 200.
  - Done when: tests pass.

- [ ] S18 One global error handler (**confirmed**: unhandled errors give a bare 500)
  - Why: errors are handled case by case today. A single handler guarantees that no stack trace or exception text ever reaches a client, and that every failure is logged once. **Tester**: on a real server an unhandled 500 carries no CORS header, so the dashboard sees a network failure instead of an error answer; check that the handler's answer passes through `CORSMiddleware`.
  - Files: `app/main.py`.
  - Steps: `@app.exception_handler(Exception)` returning `{"detail": "Internal error"}` with 500, logging the traceback; never run with `debug=True`.
  - Tests: a route patched to raise gives exactly that body; the exception text is absent.
  - Done when: tests pass.

- [ ] S19 Secret handling (**confirmed**: a scan of all 11 commits found no secrets)
  - Why: there is no `.env.example`, so the first real token is likely to be put in the wrong place. `.gitignore` already covers `.env*`, databases and key files.
  - Files: new `.env.example` (names and safe defaults only, no values for secrets), `README.md`.
  - Steps: list every setting; note that `GITHUB_TOKEN` should be a fine-grained token with no repository permissions (public search needs none).
  - Tests: every field of `Settings` appears in `.env.example`; `.env.example` holds no value for secret fields; `git check-ignore .env` succeeds.
  - Done when: tests pass.

- [ ] S20 Logging without leaks (**read**)
  - Why: the job uses `print`; there is no record of who triggered a sync. When logging is added, headers and tokens must never be written.
  - Files: `app/services/automation.py`, `app/services/github.py`, `app/api/leads.py`.
  - Steps: `logging.getLogger(__name__)`; log counts and status codes, never headers, tokens or full response bodies.
  - Tests: with a fake token set, run a failing sync and assert the token is absent from `caplog.text`.
  - Done when: tests pass. Overlaps B10; do them together.

- [ ] S25 Database file location and permissions (**read**)
  - Why: `./leadsense.db` is created in whatever folder the server is started from, with default permissions (readable by other users on a shared machine).
  - Files: `app/core/config.py`, `app/db/session.py`, `.gitignore`, `README.md`.
  - Steps: default to `data/leadsense.db` relative to the repo, create `data/` with mode `0700`, ignore `data/` in git.
  - Tests: with the path pointed at a temp folder inside the repo, the folder is created with mode `0700`.
  - Done when: tests pass.

- [ ] S36 Validation errors send the caller's input back (**confirmed** 2026-11-27, session 2)
  - Why: FastAPI's default 422 answer has the keys `type`, `loc`, `msg`, `input` and `ctx`. `input` repeats what the caller sent (for the long-URL test, all 424 characters), and for a bad `keyword` both `msg` and `ctx.pattern` show the server's pattern. Low risk today (the caller only sees their own data), but it grows responses, and it would copy secrets into any client log once a request carries one (the API key of S12).
  - Files: `app/main.py` (one `RequestValidationError` handler); joins S18 (global error handler).
  - Steps: answer 422 with a list of `{type, loc, msg}` only; drop `input` and `ctx`; for a pattern mismatch use a fixed `msg` that does not quote the pattern.
  - **Second tester** (confirmed): a 1 MB invalid URL comes back in a 422 answer of 1,000,142 bytes, so the answer is as large as the request. `NaN` in the input makes building the 422 fail with a 500 (S37, case 2).
  - Tests: a 422 from `POST /leads/` and one from `POST /leads/sync?keyword=...` have exactly the keys `type`, `loc`, `msg`; the sent value and the pattern are absent from the body.
  - Done when: tests pass and the mutation check (remove the handler) fails as expected.

### Tier 3: supply chain and dashboard

- [ ] S21 Trim and audit dependencies (**read**)
  - Why: `requirements.txt` pins 70 packages; the app imports about 8 of them directly. `sentry-sdk`, `opentelemetry-*`, `fastapi-cloud-cli`, `agent-detector` and others are never used. Every extra package is extra code that runs with the app's rights. The file is also UTF-16 with CRLF, which many tools cannot read or diff.
  - Files: `requirements.txt` (UTF-8, direct dependencies), new `requirements.lock` (full pinned set).
  - Steps: list direct imports, rebuild the venv from the short list, freeze to the lock file, run `pip-audit` once (needs network, so only on the owner's say-so). Look up the unusual pins by hand (`agent-detector`, `detect-installer`, `httpx2`) and confirm each is the intended package (**tester** could not verify them offline).
  - Tests: a test reads `requirements.txt` as UTF-8 and checks every direct import of `app/` is listed.
  - Done when: a fresh venv from the new files passes the suite.

- [ ] S22 Hash-pinned installs (**read**)
  - Why: version pins alone do not protect against a replaced package file.
  - Files: `requirements.lock`, `README.md`.
  - Steps: generate hashes (`pip hash` or `pip-compile --generate-hashes`), install with `--require-hashes`.
  - Tests: none (install-time check).
  - Done when: install with `--require-hashes` succeeds. After S21.

- [ ] S13 Dashboard loads Tailwind from a CDN script without integrity (**read**, needs owner decision D3)
  - Why: `<script src="https://cdn.tailwindcss.com">` runs third-party code with full access to the page and the API. If the CDN is changed or compromised, so is the dashboard.
  - Files: `frontend/index.html`, plus a built CSS file or hand-written CSS.
  - Steps: depends on D3: build Tailwind once to a local CSS file, or replace it with hand-written CSS.
  - Tests: a test asserts `frontend/index.html` has no `<script src="http`.
  - Done when: the page works with the network off.

- [ ] S23 Content-Security-Policy and local fonts (**read**)
  - Why: the page has no CSP, uses inline scripts, and loads Google Fonts (every visit tells Google the owner's IP address).
  - Files: `frontend/index.html`, new `frontend/app.js`, `app/main.py` (header for `/dashboard/`).
  - Steps: move inline scripts to `app.js`; use system fonts or local font files; send `Content-Security-Policy: default-src 'self'; connect-src 'self'; frame-ancestors 'none'`.
  - Tests: `/dashboard/` carries the header; the HTML has no inline `<script>` and no `https://` resource.
  - Done when: tests pass. After S10 and S13.

- [ ] S24 Dashboard link scheme check (**read**)
  - Why: the page escapes values and uses `rel="noopener noreferrer"` (good), but puts `lead.url` into `href` as it is. The API rejects `javascript:` today; a row written to the database by another path would still be clickable.
  - Files: `frontend/index.html`.
  - Steps: a `safeUrl()` helper that returns `#` unless the value starts with `https://` or `http://`.
  - Tests: no JS test setup exists; check by running the script block in Node with stubs, and add a Python test that the HTML contains `safeUrl(`.
  - Done when: a `javascript:` URL renders as `#`.

- [ ] S35 `CORS_ORIGINS` follow-ups (**tester**, **confirmed**)
  - Why: the validator accepts values that can never match a browser's `Origin`: `http://a.example:99999`, `http://a.example:abc`, `http://.`, and `http://a.example:80` (browsers leave out the default port). A typo then gives a dashboard that cannot reach the API, with no error. The default list trusts port 5500, which is Live Server's default for any project on this machine, so any other page served there may write to the API. The Swagger page at `/docs` on a port other than 8000 gets 403 on writes.
  - Files: `app/core/config.py`, `README.md`.
  - Steps: check the port (number, 1 to 65535; drop `:80` for http and `:443` for https); allow only letters, digits, dots and hyphens in the host (the tester's `http://a.example\` was accepted), with at least one letter or digit; once S10 serves the dashboard from the API, remove port 5500 from the defaults; document that the API's own origin must be listed when the port is not 8000.
  - **Second tester** (confirmed): `http://a.example?` and `http://a.example\.evil.example` are accepted too. The host rule in the steps above (letters, digits, dots, hyphens only) refuses both; add them to the test values.
  - Tests: the four values above are refused or normalised; defaults hold only the API's own origins after S10.
  - Done when: tests pass.

### Process

- [ ] S30 Write down the threat model (**doc only**)
  - Why: decisions above assume a threat model; it should be visible and reviewed by the owner.
  - Files: `PROJECT_WALKTHROUGH_AND_LESSONS.md` (section 5 has the first version), optional `SECURITY.md`.
  - Steps: owner reads section 5 and corrects it; add how to report a problem.
  - Done when: the owner has confirmed it.

- [ ] S31 Security regression suite
  - Why: each fix above needs a test that fails when the fix is removed, kept together so a reviewer can see the whole security surface.
  - Files: `tests/test_security.py`.
  - Steps: one short test per defence; record the mutation check in the journal.
  - Done when: every ticked S item has a test here.

- [ ] S32 Secret scanning before commit (**read**)
  - Why: `.gitignore` stops known file names, not a token pasted into code.
  - Files: new `.pre-commit-config.yaml` or a small `scripts/check_secrets.py` run by a test.
  - Steps: prefer the small script (no new tool, works offline): scan tracked files for token patterns (`ghp_`, `github_pat_`, `-----BEGIN`, Discord webhook URLs).
  - Tests: the test runs the scan on the tracked files and on a sample string that must be caught.
  - Done when: tests pass.

- [ ] S29 CI that runs the suite offline (needs the owner's approval to push)
  - Why: tests only protect if they run on every change.
  - Files: new `.github/workflows/tests.yml`.
  - Steps: one job, Python version pinned, actions pinned by commit SHA, `permissions: contents: read`, no secrets, `pytest`.
  - Done when: the workflow is green on a pushed branch.

### Gates for future features (do together with the feature)

- [ ] S26 Discord webhook rules (with 3.2)
  - Why: issue titles are written by strangers and would be sent to a chat. A title containing `@everyone` would ping the whole server; the webhook URL is itself a secret.
  - Steps: `DISCORD_WEBHOOK_URL` as `SecretStr`, must start with `https://discord.com/api/webhooks/`; send `allowed_mentions: {"parse": []}`; cut text to Discord's limits; timeout; never log the URL.
  - Tests: mocked HTTP; payload has no allowed mentions; the URL is absent from logs and errors.

- [ ] S27 New provider rules (with 3.1)
  - Why: each provider is a new source of untrusted text and a new credential. Scraping Upwork may break its terms of service.
  - Steps: a `Provider` interface; same validation as S15 for every provider; credentials only from settings as `SecretStr`; check each site's API terms before coding.
  - Tests: one shared test set run against every provider with a fake transport.

- [ ] S28 Desktop wrapper rules (with 3.3)
  - Why: a wrapper gives web content access to the machine.
  - Steps: no remote content, strict CSP, smallest possible command allow-list, API bound to `127.0.0.1` on a random port with a per-launch key.

- [ ] S33 Authorisation for future write endpoints (with Q5)
  - Why: delete and edit endpoints must not exist before S12.
  - Steps: build Q5 only after S12; every new write route gets the key check and an S31 test.

### On hold

- [ ] S12 API key on write endpoints (**on hold: owner decision D2, do not start until told**)
  - Why: `POST /leads/` and `POST /leads/sync` are open to anything that can reach the port.
  - Files: `app/core/config.py`, new `app/api/deps.py`, `app/api/leads.py`, `frontend/index.html`.
  - Steps: `API_KEY` as `SecretStr`; dependency comparing the `X-API-Key` header with `secrets.compare_digest`; refuse to start with an empty key unless `ALLOW_NO_AUTH=true`; the dashboard asks for the key and keeps it in memory only.
  - Tests: missing and wrong key give 401; right key passes; `GET` stays open (or not, owner's choice).

---

## Phase 1: test harness (prerequisite for almost everything)

- [x] 1.1 Dev requirements file (done 2026-11-27)
  - Why: `pytest` and `httpx2` (needed by FastAPI's `TestClient`) are installed by hand today, so the setup cannot be repeated from a file.
  - Files: new `requirements-dev.txt` (UTF-8): `-r requirements.txt`, `pytest==9.2.0`, `httpx2==2.16.2`.
  - Steps: add the file, reinstall with it, update the README setup section.
  - Tests: none (setup only).
  - Done when: a fresh `.venv` built from this one file can run `pytest`.

- [x] 1.2 `tests/conftest.py` and first smoke tests (done 2026-11-27: 9 tests pass; fixtures `no_network`, `session_factory`, `client`, `issue`, `fake_github`; loopback is left open on purpose, see the journal)
  - Why: there are no tests at all, so no fix can be checked or protected.
  - Files: new `pytest.ini` (`testpaths = tests`, `pythonpath = .`, cache dir inside `.venv/tmp`), `tests/conftest.py`, `tests/test_smoke.py`.
  - Steps:
    1. At the top of conftest, before importing `app`: set `TMPDIR` inside the repo and `Database_URL=sqlite+aiosqlite://` (the engine is built at import time). Pin every other setting through the environment so a real `.env` never reaches the tests.
    2. Autouse fixture `no_network`: make `socket.socket.connect` raise.
    3. Fixture `session_factory`: in-memory engine with `StaticPool`, `Base.metadata.create_all`, and patch the session factory used by `app/services/automation.py`.
    4. Fixture `client`: override `get_db`; build `TestClient(app)` without `with`, so the lifespan and the scheduler never start.
    5. Fixture `fake_github(items, status, headers, error)`: replace `app.services.github.aiohttp.ClientSession` with a fake that records its kwargs and calls.
    6. Style: plain sync tests; coroutines run with `asyncio.run`; no async plugin.
  - Tests: `GET /` returns 200; `GET /leads/` returns `[]`; `POST /leads/` stores a lead; `fetch_leads` maps a fake GitHub item to `LeadCreate`; a test that opens a socket fails.
  - Done when: `pytest` passes with the network blocked and creates nothing outside the repo.

- [x] 1.3 The test database session must be built like the real one (**tester**, **confirmed**; done 2026-11-27: `SESSION_OPTIONS` in `app/db/session.py`, used by `AsyncSessionLocal` and by the `session_factory` fixture; 1 test, `test_test_sessions_are_built_like_real_ones` in `tests/test_smoke.py`; mutation check: with the old fixture line the test fails on `autoflush` and `autocommit`)
  - Why: `app/db/session.py` builds sessions with `autoflush=False`; the `session_factory` fixture uses the default `autoflush=True`. They behave differently exactly where it matters: with GitHub returning the same URL twice in one batch, the real session raises `IntegrityError` and saves nothing, while the test session saves quietly. So the tests pass on a path that fails in production.
  - Files: `app/db/session.py` (expose the options, for example `SESSION_OPTIONS = dict(autocommit=False, autoflush=False, expire_on_commit=False, class_=AsyncSession)`), `tests/conftest.py` (build the fixture from the same options).
  - Steps: one shared options dict; the fixture only swaps the engine.
  - Tests: a test asserts the fixture's factory and `AsyncSessionLocal` have the same `kw` apart from `bind`; the repeated-URL batch test (B2) then fails until B2 is fixed, which is correct.
  - Done when: the options test passes.
  - Result: the repeated-URL batch `[1, 2, 2]` through the scheduled job now fails in tests the same way it fails for real (`IntegrityError`, 0 rows saved); with the old fixture it saved 2 rows without an error. No test sends such a batch yet; that test belongs to B2. The probe is kept at `.venv/tmp/test_probe_batch.py` (copy it into `tests/` to run it).

- [ ] 1.4 Widen the network guard (**tester**, by inspection)
  - Why: the guard patches `connect` and `getaddrinfo`. `connect_ex`, `sendto` and `sendmsg` (UDP) are not patched, and an event loop that does not use Python's `socket` module (uvloop is installed, though not used by the tests) would bypass it. The app's real path is covered today.
  - Files: `tests/conftest.py`.
  - Steps: patch `connect_ex`, `sendto`, `sendmsg` the same way; assert in a test that the running loop is the standard asyncio loop.
  - Tests: each patched call raises for a non-loopback address (no packet is sent, the guard raises first).
  - Done when: tests pass.

## Phase 2: bugs

- [ ] B1 `/leads/sync` crashes on every new lead (**confirmed**: 500; **tester** rated it critical: the main feature is broken while 55 tests pass, because no test sends a new issue through this route)
  - Why: `app/api/leads.py` line 45 builds `Lead(..., score=calculated_score)`, but the column is `comfort_score`. SQLAlchemy raises `TypeError`. The "Force Sync Now" button only works when GitHub returns nothing new.
  - Files: `app/api/leads.py` (fixed for good by B2).
  - **Second tester** (confirmed, rated high): still true with 62 tests passing. Every test that calls the route gives the fake GitHub an empty list, so the failing line never runs. The scheduled job uses `comfort_score=` and works.
  - Tests: fake GitHub returns one issue; `POST /leads/sync` gives 200 and one lead with the expected `comfort_score`.
  - Done when: test passes.

- [ ] B2 One shared "save new leads" function
  - Why: the route and the scheduled job each have their own copy of the fetch, de-duplicate, score, save loop. B1 exists because the two copies drifted apart.
  - Files: new `app/services/leads.py` (`build_lead`, `save_new_leads`), `app/api/leads.py`, `app/services/automation.py`.
  - Steps: move the loop into the service; also drop repeated URLs inside one batch (**tester**, **confirmed** with the real session settings: `[issue 1, issue 2, issue 2]` raises `IntegrityError` and saves 0 rows, and the error escapes the job uncaught); catch database errors in the job and log them; one `IN (...)` query instead of one query per lead.
  - **Second tester**: confirmed `[issue 1, issue 1, issue 2]` through the job: uncaught `IntegrityError`, 0 rows. Not tested by anyone yet: the job and a manual sync running at the same moment and both inserting the same URL. The shared function must treat a lost race like any duplicate (roll back, log, return what was saved); add one test where a second session commits the same URL between the lookup and the commit.
  - Tests: route and job both store the same lead once; a batch with a repeated URL stores one row. Since 1.3 the test session is as strict as the real one, so the repeated-URL test will be red before the fix and green after it.
  - Done when: tests pass and neither caller builds `Lead(...)` itself.

- [ ] B3 `created_at` is the same for every lead (**confirmed**)
  - Why: `default=datetime.now(timezone.utc)` is called once at import, so every row gets the server start time (two leads created 1.1 s apart had identical timestamps). The "newest first" order and the dashboard chart are wrong. The value also comes back without a time zone.
  - Files: `app/db/models.py`.
  - Also (**tester**, **confirmed**): on a running server 62 rows had one distinct `created_at`, and the dashboard's "Newest first" showed the oldest row first. Because the value has no time zone, the dashboard reads it as local time and shows the wrong day for part of every day (`2026-11-28T02:00:00` UTC is Nov 27 in Los Angeles, shown as Nov 28).
  - Steps: `default=lambda: datetime.now(timezone.utc)`; a small `TypeDecorator` that stores UTC and returns aware datetimes. No migration needed (column type is unchanged). The dashboard's `formatDate` (`frontend/index.html`) then receives an offset and needs no change; check it.
  - Tests: two leads created with a patched clock get different times; the JSON value ends in `Z` or `+00:00`.
  - Done when: tests pass.

- [ ] B4 Duplicate URL on `POST /leads/` gives 500 (**confirmed**)
  - Why: the unique index raises `IntegrityError`, which is not handled. **Tester**: `HTTPS://EXAMPLE.com/gig/1` after `https://example.com/gig/1` also gives 500 (the URL is normalised to the same text), and 20 parallel posts of one URL gave one 200 and nineteen 500s. A "look first, then insert" check cannot fix the parallel case; only catching the database error can.
  - Files: `app/api/leads.py`.
  - Steps: catch `IntegrityError`, roll back, answer 409 with a fixed sentence.
  - **Second tester** (confirmed): `HTTPS://EXAMPLE.com:443/1` after `https://example.com/1` also gives 500: upper case and the default port are normalised away, so it is the same stored URL. Treating them as the same lead is right; the answer should be 409. The raised error text holds the SQL and its values, so it must not be sent to the client or logged in full (S20).
  - Tests: same body twice gives 200 then 409.
  - Done when: test passes.

- [ ] B5 Score is not "out of 5" (**confirmed**: `python + fastapi + django` gives 12)
  - Why: the score is a sum, the README and dashboard say 0 to 5. Owner decision D1: score = average of the owner's level for each tech in the lead, unknown tech counts as 0, empty stack = 0.
  - Also (**tester**, **confirmed**): `["python"]*10` scores 50; the dashboard shows the score as "/ 10" and offers a "Score 7+" filter that no synced lead can reach (`frontend/index.html` lines 146 and 171).
  - Files: `app/services/scorer.py`, `frontend/index.html` ("/ 10" label, score filter options and colours).
  - Steps: average, round half up to an integer, clamp 0 to 5; a database `CHECK` is optional (needs a migration).
  - Tests: table of stacks and expected scores, including empty, unknown and mixed case.
  - Done when: tests pass and no input can score above 5. Stored rows: see Q8.

- [ ] B6 Manual `POST /leads/` never scores the lead (**confirmed**: `comfort_score` 0 for `["python"]`)
  - Why: only the sync paths call the scorer.
  - Files: `app/api/leads.py` (uses `build_lead` from B2).
  - **Second tester** (confirmed): `["python", "fastapi"]` on `POST /leads/` gives `comfort_score` 0.
  - Tests: posting `["python"]` returns score 5.
  - Done when: test passes.

- [x] B7 `LeadResponse` config typo (**read**; done 2026-11-27 with S34: `model_config = ConfigDict(from_attributes=True)`, standalone model; tests `test_stored_rows_are_listed_without_input_checks` (3,000-char URL and 300-char title listed with 200) and `test_lead_response_reads_a_row_without_fastapi`; the deprecation warning is gone from the test run)
  - Why: `class Config: from_attribute = True` is misspelled (`from_attributes`) and uses the old Pydantic v1 style. It works today only because FastAPI validates responses with `from_attributes=True` itself.
  - Files: `app/schemas/lead.py`.
  - Steps: `model_config = ConfigDict(from_attributes=True)`; make `LeadResponse` a standalone model so stored rows are not re-validated as input (needed once S7 tightens `LeadCreate`).
  - Tests: `LeadResponse.model_validate(lead_row)` works; an old row with a 300-char title can still be listed.
  - Done when: tests pass. Do before or with S7.

- [ ] B8 Model details and migration check (**read**)
  - Why: `tech_stack` uses a shared mutable `default=[]`; `author` is `Mapped[str]` but `nullable=True`. Nothing checks that models and migrations agree.
  - Files: `app/db/models.py`, new `tests/test_migrations.py`.
  - Steps: `default=list`, `Mapped[str | None]`; the test runs `alembic upgrade head` on a temp file inside the repo and requires `compare_metadata` to be empty, then `downgrade base`.
  - Tests: as above. Note: Alembic's `fileConfig` disables existing loggers, which can break later `caplog` tests; pass `disable_existing_loggers=False` in `alembic/env.py`.
  - Done when: test passes with no new migration.

- [ ] B9 `/health` always says `not_connected` (**confirmed**)
  - Why: the value is hard-coded, so the endpoint cannot detect a broken database. **Tester**: on a database where the migrations were never run, `/health` says healthy while `GET /leads/` gives 500 (`no such table: leads`). That is the most likely set-up mistake.
  - Files: `app/main.py`.
  - Steps: query the `leads` table through `get_db` (`SELECT 1 FROM leads LIMIT 1`; a bare `SELECT 1` would still pass on an unmigrated database); answer 200 `connected` or 503 with a fixed sentence.
  - Tests: healthy case; a session that raises gives 503; a database without the table gives 503.
  - Done when: tests pass.

- [ ] B10 Job uses `print`, keyword `fastapi` is hard-coded (**read**)
  - Why: no log levels or timestamps, and only one keyword can ever be searched.
  - Files: `app/services/automation.py`, `app/core/config.py`.
  - Steps: `logging` (the job still prints the provider's error text to the console today); `SYNC_KEYWORDS` setting (list, each checked with `KEYWORD_PATTERN` at start-up); one failure does not stop the other keywords.
  - Tests: `caplog` sees the summary line; the job calls the fake GitHub once per keyword.
  - Done when: tests pass. Do with S20.

- [ ] B11 Housekeeping (**read**)
  - Why: small traps for the next reader.
  - Files and steps: `Settings` forbids unknown keys in `.env` (pydantic-settings default), so a `.env` holding a key the code does not know stops the app and the tests at import; set `extra="ignore"`. (The class-based `Config` warning of `LeadResponse` went away with B7, done.) `app/main.py` imports `leads` twice (remove one); `Database_URL` has mixed case with `case_sensitive=True` (rename to `DATABASE_URL`, accept the old name as an alias); `alembic.ini` still holds the placeholder `driver://user:pass@localhost/dbname` (replace with a comment, the real URL comes from settings); README architecture tree says `core/` holds scorers (it is `services/scorer.py`).
  - More from the **tester**: `PROJECT_NAME` is never used; `POST /leads/` answers 200 where 201 is usual; lower-case names such as `scheduler_enabled=false` are silently ignored (`case_sensitive=True`); `.env` and the default database path depend on the folder the server is started from (see S25); `HEAD /leads/` answers 405 (low priority: nothing uses `HEAD` today).
  - Ignore file (found 2026-11-27, session 2): commit `016a7c1` removed the `.ink/` line from `.gitignore`. `.ink/worktrees.noindex/` is now hidden only by this clone's `.git/info/exclude`, so a fresh clone shows it as untracked and a careless `git add -A` could stage it. Step: put the `.ink/` line back in `.gitignore`. Check: `git check-ignore -v .ink/worktrees.noindex` names `.gitignore`.
  - **Second tester** (confirmed): `GITHUB_TOKEN=abc` in `.env` raises `ValidationError` at import ("Extra inputs are not permitted"); `DATABASE_URL` set in the environment is ignored without any message, and the app keeps using the default database.
  - Tests: settings read both `DATABASE_URL` and the old name.
  - Done when: tests pass and the README matches the tree.

- [ ] B12 `SYNC_INTERVAL_MINUTES` has no upper limit (**tester**, **confirmed**)
  - Why: `SYNC_INTERVAL_MINUTES=999999999999` passes the settings check and then stops start-up with `OverflowError: date value out of range` inside the scheduler.
  - Files: `app/core/config.py`.
  - Steps: `Field(default=60, ge=5, le=10080)` (one week).
  - Tests: a value above the limit raises `ValidationError`.
  - Done when: test passes.

- [ ] B13 A `%` in `Database_URL` breaks Alembic (**tester**, **confirmed**)
  - Why: `alembic/env.py` passes the URL to `config.set_main_option`, which treats `%` as the start of a placeholder. `.../a%20b.db` gives `ValueError: invalid interpolation syntax`. Any URL-encoded password or path will fail the day the database moves off SQLite.
  - Files: `alembic/env.py`.
  - Steps: `settings.Database_URL.replace("%", "%%")`.
  - Tests: the migration test (B8) runs `upgrade head` on a file whose name contains `%20`.
  - Done when: test passes.

## Phase 3: quality and operations

- [ ] Q1 Commit policy (owner decision D5)
  - Why: nothing from this work is committed. Earlier work on this project was lost to this checkout for that reason.
  - Steps: owner decides: one commit per finished checklist item on a branch, or keep everything uncommitted. No push without approval.

- [ ] Q2 Lint and format
  - Why: catches unused imports, duplicate imports and undefined names (the `score=` typo is a run-time error, but a type checker with the SQLAlchemy plugin would flag it).
  - Files: `pyproject.toml` (ruff settings), `requirements-dev.txt`.
  - Tests: `ruff check` is clean.

- [ ] Q3 Pin the Python version
  - Why: the venv uses 3.15.2, where several packages compile from source. The README does not say which version is supported.
  - Files: `README.md`, `.python-version` or `pyproject.toml`.

- [ ] Q11 One scheduler when several server processes run
  - Why: the scheduler lives inside the web process. `uvicorn --workers 2` starts two schedulers, so every fetch happens twice. `max_instances=1` only limits overlap inside one process.
  - Files: `README.md`, `app/main.py`.
  - Steps: document "one worker only"; or take a lock file in `data/` at start-up and skip the scheduler when it is held.
  - Tests: with the lock held, `build_scheduler()` adds no job.

- [ ] Q4 SQLite settings for two writers
  - Why: the route and the scheduled job can write at the same time; SQLite then raises "database is locked".
  - Files: `app/db/session.py`.
  - Steps: on connect set `journal_mode=WAL` and `busy_timeout=5000`.
  - Tests: the pragmas are set on a file database inside `.venv/tmp`.

- [ ] Q5 Lead status and edit/delete endpoints (after S12, see S33)
  - Why: a lead cannot be marked as applied or ignored, or removed.
  - Files: `app/db/models.py`, new migration, `app/api/leads.py`, `frontend/index.html`.
  - Tests: status change, delete, 404 for unknown id, migration test still clean.

- [ ] Q6 Real tech-stack detection
  - Why: `tech_stack` is always `[keyword]`, so the score only repeats the owner's level for the search word. The "scoring engine" does nothing useful yet.
  - Files: `app/services/github.py`, new `app/services/tech.py`.
  - Steps: find known skill names in the issue title, labels and the first part of the body (bounded length, whole-word match).
  - **Second tester** (confirmed): every row saved by a sync has `comfort_score` 4, the owner's level for the keyword `fastapi`.
  - Tests: table of titles and expected stacks.

- [ ] Q7 Skills table out of the code
  - Why: skill levels are hard-coded in `scorer.py`; changing one needs a code edit.
  - Files: `app/services/scorer.py`, new `skills.json` or a setting.
  - Tests: scorer reads levels from the file; values outside 0 to 5 are refused.

- [ ] Q8 Re-score stored rows after B5
  - Why: rows saved before B5 keep sum-based scores.
  - Files: new Alembic data migration or a one-off command.
  - Tests: seeded old rows get new scores between 0 and 5.

- [ ] Q9 Index and server-side order for `created_at`
  - Why: the list is ordered by `created_at` with no index; it also has no tiebreak, so equal times give an unstable order.
  - Files: `app/db/models.py`, new migration, `app/api/leads.py` (`order_by(created_at.desc(), id.desc())`).
  - Tests: stable order for equal timestamps; migration test clean.

- [ ] Q12 "Top stack" card breaks on some tag names (**tester**, **confirmed**)
  - Why: `renderStats` counts tags in a plain object (`const stacks = {}`), so a tag named like a built-in member is read from the prototype. A lead tagged `constructor` makes the card show `function Object() { [native code] }1 leads`. Caller-supplied data corrupts a dashboard number.
  - Files: `frontend/index.html` (`renderStats`).
  - Steps: count with a `Map`.
  - Tests: run the script block in Node with stubs: tags `constructor` and `toString` are counted as 1 and 2.
  - Done when: the card shows the right tag and count.

- [ ] Q13 The chart and several badges are fixed decoration (**tester**, **confirmed**)
  - Why: `renderChart` draws a hard-coded list of 16 points under MON/WED/FRI/SUN labels; it is identical with 0 leads and with 20. "Live sync", "Engine active" and the user name "Aashu M." are static text, and "Sign out" does nothing. The page shows pipeline data that does not exist.
  - Files: `frontend/index.html`.
  - Steps: owner decides per element: draw leads per day from `created_at` (needs B3) or remove the chart; wire the status badge to `/health` (needs B9) or remove it; remove "Sign out" until S12 exists.
  - Tests: Node stub run: the chart differs for different lead sets.
  - Done when: nothing on the page shows invented data.

- [ ] Q14 README matches the product (**tester**, by reading)
  - Why: the README says "brutalist, dark-themed" (the page is light), "platforms like GitHub" and a "predefined technical skill matrix" (one hard-coded keyword), "Duplicate Prevention" (B4), "out of 5" (B5); the architecture tree leaves out `app/api/`, `automation.py`, `scorer.py` and `tests/`. The search box is hidden on small screens.
  - Files: `README.md`.
  - Steps: rewrite the feature list to what works today; update the tree; move the rest to the roadmap.
  - Done when: every sentence in the README is true.

- [ ] Q10 Dashboard checks
  - Why: no JS tests; the sync button shows a generic message (**tester**: 429, 502, 500 and 403 all show "Sync failed. Check that the backend is running.", so a rate limit looks like a dead backend; and when the sync works but the reload fails, the toast still says "1 new opportunity added."); the API address is fixed unless `window.LEADSENSE_API_URL` is set.
  - Files: `frontend/index.html`.
  - Steps: show the API's `detail` sentence in the toast (the API now sends fixed, safe sentences for 429 and 502; the page still shows one generic message); do not show the "added" toast when the reload after a sync fails; same-origin API address once S10 mounts the page; show the search box on small screens (it is hidden below the `sm` width); keyboard and screen-reader pass.

- [ ] Q15 Checks that nobody has run yet (**tester**: "could not test")
  - Why: everything so far was tested offline with a fake GitHub and without a browser. These need the owner, or the owner's permission, because they use the network or a real browser.
  - Steps:
    1. Open the dashboard in a real browser on port 5500 against a running API: layout, fonts, the sync button, a blocked origin.
    2. Build a fresh `.venv` from `requirements-dev.txt` on a clean machine (and on Windows, where the project started).
    3. One real `POST /leads/sync` against GitHub, to compare the real answer with the fake.
    4. Run the server with the scheduler on for one interval; run with `--reload`.
    5. Try a non-SQLite database, where the `String(255)` limits are enforced.
  - Done when: each line has a result written in the journal.

## Phase 4: features from the README roadmap

- [ ] 3.1 Upwork and Reddit providers. Needs a provider interface and S27 first.
- [ ] 3.2 Discord webhook for score 4+ leads. Needs B5 and S26.
- [ ] 3.3 Desktop wrapper (Tauri or Electron). Needs S12 and S28.
- [ ] 3.4 More GitHub coverage: several keywords (B10), labels such as `help wanted`, more than 10 results with paging and a hard page cap.
- [ ] 3.5 Server-side search and filter for the dashboard (after S9).
- [ ] 3.6 Old-lead clean-up: remove or archive leads after N days (after Q5).

## Phase 0: setup and audit (done)

- [x] 0.1 Create `.venv` in the repo root with the project's dependencies, `pytest` and `httpx2`.
- [x] 0.2 Read every tracked file, list bugs and risks, confirm the main ones with offline probes.
- [x] 0.3 Create the three living docs.

## Owner decisions

- D1 Score scale: **decided**, true 0 to 5 average, unknown tech = 0 (see B5).
- D2 API key on write endpoints: **decided**, wanted but not now (S12 on hold).
- D3 Dashboard CSS: built Tailwind or hand-written. **Open** (blocks S13, S23).
- D4 Earlier uncommitted work: **settled for now, 2026-11-27**. It is not in this repository in any form (checked: branches, stash, the five Ink worktrees inside `.ink/`, and the GitHub remote). It can only be in another folder on this machine, which the stay-inside-the-repo rule forbids reading. So the work is redone here, item by item, from this checklist. This changes only if the owner names that folder and allows reading it, or commits and pushes the work from there.
- D5 Commit policy: **open** (see Q1).

## Where each finding of the independent test went (2026-11-27)

Checked line by line on 2026-11-27. Every finding and every sub-point is in an item; nothing was left out.

| # | Tester's finding | Item(s) |
|---|---|---|
| 1 | "Force sync now" returns 500 on a new issue | B1, B2; missing CORS header on the 500: S18 |
| 2 | Long non-ASCII URL makes `GET /leads/` fail for good | S34 (done) |
| 3 | `created_at` is the start time for every row; wrong order | B3 |
| 4 | Duplicate URL on `POST /leads/` gives 500 (also upper-case variant, parallel posts) | B4 |
| 5 | Repeated URL in a batch loses the batch; tests cannot see it | B2, 1.3 |
| 6 | No login, no input limits, no throttle, no paging | S12 (on hold), S7, S16, S11, S9 |
| 7 | One bad GitHub item discards the batch; answers not bounded; non-GitHub URL stored | S15 |
| 8 | Scoring: constant for synced leads, 0 for manual, unbounded sum, "/ 10" and "Score 7+" | Q6, B6, B5 |
| 9 | Timestamps without time zone, wrong day on the dashboard | B3 |
| 10 | No test sends a new issue through sync; duplicates, `created_at`, migrations, dashboard untested | B1, B4, B3, B8, Q10 |
| 11 | Same message for every sync failure; "added" toast when the reload fails | Q10 |
| 12 | "Top stack" card breaks on tags like `constructor` | Q12 |
| 13 | Chart and badges are fixed decoration; "Sign out" does nothing | Q13 |
| 14 | `/health` always healthy, also on an unmigrated database | B9 |
| 15 | No Host check; redirect to the attacker's host | S10 |
| 16 | Config traps: `DATABASE_URL` and lower-case names ignored, unknown `.env` key stops start-up, relative paths | B11, S25 |
| 17 | `%` in `Database_URL` breaks Alembic | B13 |
| 18 | No explicit timeout, token or API headers; only 10 results for one fixed keyword | S4, B10, 3.4 |
| 19 | Third-party script without integrity check, no CSP, Google Fonts | S13, S23 |
| 20 | Link scheme safety depends on the backend alone | S24 |
| 21 | `CORS_ORIGINS` accepts values that never match; `/docs` on other ports; port 5500 shared | S35 |
| 22 | Interval overflow; two workers; job uses `print`; database errors escape the job | B12, Q11, B10 and S20, B2 |
| 23 | README does not match the product; search box hidden on small screens | Q14, Q10 |
| 24 | Network guard misses `connect_ex`, `sendto`, `sendmsg`; uvloop would bypass it | 1.4 |
| 25 | Hygiene: `temp.py`; UTF-16 requirements; `from_attribute` typo; double import; mutable default; unused `PROJECT_NAME`; 200 instead of 201; `HEAD` 405; lone surrogate 500; stale `.pyc` | S8; S21; B7; B11; B8; B11; B11; B11; S7; deleted on 2026-11-27 |
| n/a | Things the tester could not test | Q15 |

## Where each finding of the second independent test went (2026-11-27, session 2)

Checked line by line a second time on 2026-11-27 (sixth pass): every finding and every sub-point is now written inside the item named in the last column, tagged **Second tester**, not only in this table. Added in that pass: S7 (a manual lead can claim source `GitHub`), S15 (non-object item), S4 (answer size cap), S9, B1, B2 (job and route racing), B6, Q6, B11.

Run on the code after 1.3, S34 and B7 by a fresh agent that was told not to read the three docs. All 12 findings were run again afterwards (`.venv/tmp/test_probe_tester2.py`, copy it into `tests/` to run it) and all 12 were confirmed. One detail was corrected: deep nesting needs closed brackets and about 5,000 levels; unclosed brackets give a normal 422. No code was changed.

| # | Second tester's finding | Severity (tester) | Re-run result | Item(s) |
|---|---|---|---|---|
| 1 | `POST /leads/sync` answers 500 when GitHub has a new issue (`score=` argument); the job works; no test sends a new issue through the route | high | confirmed, 0 rows | B1, B2 (already open, next in order) |
| 2 | One malformed GitHub item (`user: null`, no `title`, non-object) drops the whole batch: job saves 0 of 3, route 502 | high | confirmed | S15 (already open) |
| 3 | Repeated URL in one batch: uncaught `IntegrityError` in the job, 0 rows | medium | confirmed | B2 (already open) |
| 4 | `POST /leads/` with an existing URL gives 500, also with upper case and `:443` | medium | confirmed | B4 (sub-point added) |
| 5 | JSON bodies that give 500: lone surrogate, deep nesting, `NaN`/`Infinity` | medium | confirmed (nesting corrected, see above) | **S37 (new)**; surrogate also in S7 |
| 6 | Every lead has the same `created_at` (import time); list order is then not newest first; no UTC offset in the answer | medium | confirmed | B3 (already open) |
| 7 | No size limits (300-char title, 5,000-char source, 2 MB title with 50,000 tags stored; list answer 2.2 MB); 1 MB 422 echo; 40 syncs = 40 GitHub calls; writes without `Origin` accepted | medium | confirmed | S7, S16, S9, S36 (sub-point), S11 (sub-point), S10 (sub-point), S12 (on hold) |
| 8 | GitHub call has no timeout of its own (`ClientSession()` with no arguments, aiohttp default 300 s), no size cap | medium | confirmed (no arguments passed) | S4 (already open) |
| 9 | Manual leads are never scored; sync scores only the keyword (always 4); `https://github.com@evil.example/a` accepted as a "GitHub" lead; `http://evil.example/phish` from GitHub stored | low | confirmed | B6, Q6, S7, S15, S24 (all already open) |
| 10 | `Host` not checked (200, and a 307 to `http://evil.example/leads/`); `/docs`, `/redoc`, `/openapi.json` open | low | confirmed | S10 (sub-point), S17 |
| 11 | Unknown `.env` key stops start-up; `DATABASE_URL` in the environment is ignored; `CORS_ORIGINS` accepts `:99999`, `?`, `\.evil.example` | low | confirmed | B11, S35 (sub-point) |
| 12 | `/health` always says `healthy` and `not_connected` | low | confirmed | B9 (already open) |
| n/a | Read only, not run: Tailwind CDN script without integrity; fixed chart data; a tag named `constructor` breaks the top-stack count | n/a | not run | S13, Q13, Q12 (already open) |
| n/a | Could not test: dashboard in a real browser, a slow or oversized GitHub answer, job and route racing | n/a | n/a | Q15, S4, B2 |

Checked and found clean by the second tester: Alembic upgrade, `alembic check` and downgrade; HTML escaping of lead fields on the dashboard; keyword validation (S3); the foreign-origin write block (S14). The S34 fix was not reported again.
