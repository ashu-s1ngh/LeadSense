# LeadSense walkthrough and lessons

A guide to how the project works, why it is built this way, and what was learned while working on it. Updated with every task. Dated history is in `PROJECT_JOURNAL.md`; open work is in `TODO_CHECKLIST.md`.

Last updated: 2026-11-27, session 3 in checkout `leadsense-lab` (commit `dcd1be6`, which holds the session 2 work; then B1 and B2 done: one shared function saves fetched leads; then S8: `temp.py` removed; then section 9, recommendations and feature ideas, added; then S7a: size limits on lead text and tags; 85 tests pass). Before that, session 2 in checkout `leadsense-next` (commit `016a7c1`; test harness, S1, S14, S2, S3, S5 and S6 done; two independent test runs merged in; 1.3, S34 and B7 done, 62 tests pass).

## 1. What LeadSense does

It looks for open GitHub issues that mention a keyword, gives each one a "comfort score" from the owner's skill levels, stores them in SQLite, and shows them on a dashboard.

```text
         every 60 minutes (setting)              button on the dashboard
APScheduler ───────────────► auto_sync_github_gigs      POST /leads/sync
                                     │                         │
                                     ▼                         ▼
                         GitHubProvider.fetch_leads(keyword)  (aiohttp → api.github.com/search/issues)
                                     │
                                     ▼
                         save_new_leads(db, fetched)          (app/services/leads.py, the only writer of fetched leads)
                           drop repeats, look up stored URLs, build_lead → ProgressionEngine.calculate_score
                                     │
                                     ▼
                         Lead rows in SQLite (async SQLAlchemy, unique url)
                                     │
                                     ▼
                         GET /leads/  ──►  frontend/index.html (fetch, table, chart)
```

## 2. File map

| File | Job |
|---|---|
| `app/main.py` | Builds the FastAPI app, the CORS allow-list, the write check for foreign origins, `build_scheduler()` and the lifespan that starts and stops the scheduler. Routes `/` and `/health`. |
| `app/api/leads.py` | `POST /leads/` (manual create), `GET /leads/` (list, newest first), `POST /leads/sync` (fetch from GitHub now; 422 for a bad keyword, 429 or 502 with a fixed sentence when GitHub fails; saving is done by `save_new_leads`). |
| `app/core/config.py` | `Settings` (pydantic-settings, reads `.env`): `PROJECT_NAME`, `Database_URL`, `CORS_ORIGINS` (validated allow-list), `SYNC_INTERVAL_MINUTES` (floor 5), `SCHEDULER_ENABLED`, `DB_ECHO`. |
| `app/db/base.py`, `models.py`, `session.py` | Declarative base, the `Lead` table, the async engine, the `get_db` dependency. |
| `app/schemas/lead.py` | `LeadCreate` (input: trimmed text of 1 to 255 characters, URL at most 255 once encoded, at most 20 tags of 1 to 50 characters) and `LeadResponse` (output, no input rules). The limits are named constants. |
| `app/services/github.py` | `GitHubProvider.fetch_leads`: checks the keyword (`KEYWORD_PATTERN`), sends one search request, maps items to `LeadCreate`. Raises `RateLimitError` or `ProviderError` on failure. |
| `app/services/scorer.py` | `ProgressionEngine`: skill table and `calculate_score`. |
| `app/services/leads.py` | `build_lead` (one `LeadCreate` → one scored `Lead` row) and `save_new_leads` (stores the fetched leads that are new, returns them). Used by the sync route and the scheduled job. |
| `app/services/automation.py` | The scheduled job: fetches with the keyword `fastapi`, opens its own session, calls `save_new_leads`, and survives a database error (logs its type). |
| `alembic/` | Migrations: `9a07757368b9` creates `leads`, `26fbbbaef957` adds `author`. |
| `frontend/index.html` | Single-page dashboard: Tailwind (CDN), vanilla JS, calls `http://127.0.0.1:8000`. |
| `tests/conftest.py` | Test harness: network guard, in-memory database, API client, fake GitHub. |
| `tests/test_smoke.py` | 10 smoke tests for the harness and the main paths. |
| `tests/test_sync.py` | Saving fetched leads: each rule is tested through the route and through the job (`@CALLERS`), plus the lost race and the job's database-error path. |
| `tests/test_security.py` | One short test per security defence (S1, S14, S2, S3, S5, S6, S34, S8, S7a so far). |
| `pytest.ini`, `requirements-dev.txt` | Test settings and test-only dependencies. |

## 3. Architectural decisions already in the code, with their trade-offs

- **FastAPI with async SQLAlchemy and `aiosqlite`.** One event loop serves requests, the GitHub call and the scheduler, so a slow GitHub response does not block the API. Cost: everything touching the database must be `async`, tests need an async-aware setup, and SQLite still allows only one writer at a time.
- **SQLite file database.** No server to run, fits a personal tool. Cost: weak type enforcement (`String(255)` is not enforced), one writer, in-memory databases need `StaticPool` to be shared between connections in tests.
- **Engine created at import time** (`app/db/session.py`). Simple. Cost: settings must be in place before the first `import app`, which is why tests must set the database URL at the very top of `conftest.py`.
- **Scheduler inside the web process** (APScheduler in the lifespan). No extra worker to run. Cost: every server process runs its own copy of the job (so `--workers 2` doubles the GitHub calls), and tests must avoid starting the lifespan.
- **Uniqueness by URL** (unique index plus a "select first" check). Simple and good enough for one process. Cost: the check-then-insert is not atomic, and repeats inside one batch are not caught by the check. (Both are handled since B2, see below.)
- **Alembic for schema changes.** History of the table is reviewable. Cost: every model change needs a migration; nothing checks today that models and migrations agree.
- **Static dashboard, separate from the API.** Can be opened without a build step. Cost: needs CORS, and opening it from `file://` gives the origin `null`, which is why CORS was set to `*`.

### Decisions made during this work

- **Who may call the API from a browser (S1, S14).** One setting, `CORS_ORIGINS`, is the single list of trusted pages. It is used twice: `CORSMiddleware` decides who may *read* answers, and `reject_foreign_origin_writes` decides who may *send* writes. Wildcards and `null` are refused at start-up. Requests with no `Origin` header (curl, scripts, the scheduled job) are not affected. Cost: the dashboard can no longer be opened from disk; it is served on port 5500.

- **What a client is told when GitHub fails (S2).** Two fixed sentences: 429 "GitHub rate limit reached. Try again later." and 502 "Could not fetch leads from GitHub." The real error is written to the server log. The route catches every exception, so nothing unexpected can reach a client.
- **What may be searched for (S3).** One allow-list pattern, `KEYWORD_PATTERN`, kept next to the code that builds the GitHub query. It is checked at the route (422) and again inside the provider (`ValueError`), so the scheduled job and future callers are covered. Cost: unusual keywords are refused until the pattern is widened.

- **How often GitHub is called in the background (S5).** `SYNC_INTERVAL_MINUTES`, default 60, never below 5. One run at a time, missed runs merged, first run one interval after start-up. `SCHEDULER_ENABLED=false` runs the API with no background calls. Cost: no automatic fetch right after start-up; the dashboard button does that.
- **SQL logging (S6).** Off by default, `DB_ECHO=true` turns it on for debugging.
- **Input model and output model are separate (S34, B7).** `LeadCreate` is strict: the URL must be `http`/`https` and at most 255 characters after percent-encoding (`URL_MAX_LENGTH`, the column size; error type `url_too_long`). `LeadResponse` is lenient and stands alone (`url: str`, `from_attributes=True`): it describes what is in the database, whatever rules were in force when the row was written. Cost: field names are listed twice. Gain: tightening input can never break reading.
- **Limits on what a lead may hold (S7a).** The limits are the column sizes (`TEXT_MAX_LENGTH = 255`, tied to the model by a test) plus two chosen numbers for tags (20 tags, 50 characters each: far above any real tech list, far below anything that hurts). Text is trimmed first, so `"   "` counts as empty. Two callers, two policies: a person posting a lead gets a 422 and can fix the input; text from GitHub is cut to fit by `clip()` in the provider, because nobody is there to fix it and a long title is still a good lead. Cost: a cut title loses its end without a mark, and a title made only of spaces is skipped.
- **One bad item from GitHub costs one item (S34, first part of S15).** `fetch_leads` builds leads in a loop, skips an item that fails validation and logs how many were skipped, never their content.
- **One definition of a database session (1.3).** `SESSION_OPTIONS` in `app/db/session.py` holds every session option (`autocommit=False`, `autoflush=False`, `expire_on_commit=False`, `class_=AsyncSession`). The app and the test fixture both build their factory from it; only the engine differs. A test compares the two. Cost: one more public name. Gain: a test can no longer pass because its session is more forgiving than the real one.
- **One writer for fetched leads (B1, B2).** `save_new_leads(db, fetched)` in `app/services/leads.py` is the only code that turns fetched leads into rows; the sync route and the scheduled job both call it. Its rules: a URL repeated in one batch is kept once (first copy wins, because GitHub returns newest first and the first copy is what the user would see); one `IN (...)` query finds the URLs already stored; one commit. If the commit fails with `IntegrityError` (another writer stored the same URL in between), it rolls back, logs a count and returns `[]`. Alternatives weighed: `INSERT OR IGNORE` (atomic, but SQLite-only SQL and it bypasses the ORM), and a commit per row (saves the non-clashing rows, but ten commits per sync and a half-saved batch on other errors). Cost of the choice: a lost race drops that run's whole batch until the next sync. The function does not `refresh` the rows: `expire_on_commit=False` keeps their values, which saves one query per lead.
- **A database error in the job is logged by type only (B2).** `SQLAlchemyError` text contains the statement and its parameters, so the job writes `OperationalError`, not the message. The job then ends normally, so APScheduler keeps the schedule.

```text
browser request
   |
   v
reject_foreign_origin_writes   POST/PUT/... with an Origin not on the list -> 403
   |
   v
CORSMiddleware                 adds allow-origin only for listed origins; preflight 400 for others
   |
   v
routes
```

## 4. What the audit found (2026-11-27)

Confirmed by running the app offline against an in-memory database with GitHub mocked:

1. **The sync button is broken.** The route passes `score=` to `Lead`, the column is `comfort_score`. Any new lead gives a 500. The scheduled job has its own copy of the same loop without the typo, so background sync works. Two copies of one rule drifted apart.
2. **All leads share one timestamp.** `default=datetime.now(timezone.utc)` runs once when the module is imported. A default must be a function to be called per row.
3. **Scores are sums.** Three known skills gave 12 on a scale described as 0 to 5.
4. **Manual leads are never scored**, and a repeated URL gives a 500 instead of a clear 409.
5. **CORS trusts every origin with credentials**, and internal exception text is sent to clients.
6. **`echo=True`** prints every SQL statement and value.

Seen in the code, not yet run: 30-second scheduler interval left from testing, no timeout or rate-limit handling in the GitHub client, unvalidated `keyword`, UTF-16 `requirements.txt` with many unused pins.

A second probe added: a 2 MB lead with 5,000 tags is stored, an empty title is accepted, any `Host` header is accepted, `/docs` and `/openapi.json` are open, and responses carry no security headers.

What is already good: the dashboard escapes every value before writing HTML, external links use `noopener noreferrer`, `.gitignore` covers env files, databases and keys, the git history holds no secrets, unknown input fields (`id`, `comfort_score`) are ignored, `javascript:` URLs are rejected, and a JSON body sent as `text/plain` is refused.

### Independent test (2026-11-27, seventh pass)

A separate agent that had not seen these docs tested the project and reported 25 findings; the new ones were re-run before being accepted. The security defences built so far held. The main gaps it found:

1. **One long non-ASCII URL takes the lead list down for good** (S34, fixed 2026-11-27). Input was checked before encoding, the stored value was longer, and the response checked again.
2. **The sync button is still broken, and no test covers it** (B1). The suite was green the whole time.
3. **The test database was configured differently from the real one** (1.3), hiding a failure when GitHub repeats a URL in one batch (B2).
4. **The dashboard shows invented data**: a fixed chart, static "Live sync" and "Engine active" badges, a "/ 10" score scale (Q13, B5), and a "Top stack" card that breaks on tags named like built-in object members (Q12).
5. Smaller ones: no upper limit on the sync interval (B12), `%` in the database URL breaks Alembic (B13), the origin list accepts values that can never match (S35).

### Second independent test (2026-11-27, session 2, after 1.3, S34 and B7)

A second fresh agent, again without the docs, reported 12 findings. All 12 were re-run and confirmed; the full table is at the end of `TODO_CHECKLIST.md`.

1. **Still the two biggest:** the sync button fails on any new issue (B1, B2), and one malformed GitHub item drops the whole batch (S15).
2. **One new class of bug:** JSON bodies that crash the server instead of being refused (S37). A 10 KB body of nested brackets raises `RecursionError`; `NaN` crashes while the error answer is being built, because the answer repeats the input.
3. **Known gaps measured again:** no size limits, no sync cooldown (40 calls in a row reached GitHub), no timeout on the GitHub call, no `Host` check, open `/docs`, wrong `/health`, frozen `created_at`.
4. **What held:** the S34 fix, keyword validation, the foreign-origin write block, HTML escaping on the dashboard, and the migrations.

## 5. Threat model (first version, for the owner to review: checklist S30)

**What is worth protecting**
- The lead list (integrity: no junk or hostile rows; availability: the table stays usable).
- The GitHub quota and, later, the GitHub token and the Discord webhook URL.
- The owner's machine and browser session, since the API runs on `127.0.0.1` next to everything else.

**Who can attack, and how**

| Attacker | Way in | Today | Checklist |
|---|---|---|---|
| A web page open in the owner's browser | Calls `http://127.0.0.1:8000` from script | Closed by S1 and S14 (2026-11-27): cannot read answers, writes get 403. Before: could read all leads, add leads, trigger sync | S1, S14 done; S10 open |
| A hostile site using DNS rebinding | Makes its own name point to `127.0.0.1` | Works, any `Host` is accepted | S10 |
| A stranger writing a GitHub issue | Title, login and URL are stored and shown | Escaped on the dashboard; no length or shape checks; one odd item blocks the whole sync (an over-long URL is now skipped, other odd items still block it); would reach Discord later | S15, S24, S26 (S34 done) |
| Anyone on the network, if the server is started with `--host 0.0.0.0` | Direct HTTP | Full read and write, no login | S17, S12 |
| A compromised package or CDN | Code runs in the app or in the dashboard | 70 pinned packages, most unused; Tailwind loaded from a CDN | S21, S22, S13, S23 |
| Another user on the same machine | Reads the database file or the console log | Default file permissions. SQL is no longer echoed (S6 done) | S25 |
| The owner's own mistakes | Token pasted into code, leftover test values | `.gitignore` helps; no scan. The 30-second interval is fixed and a floor of 5 minutes now stops a repeat (S5 done) | S19, S32 |

**Why the order in the checklist**
1. First close what a web page can do today without the owner noticing (S1, S14), and what leaks (S2, S6).
2. Then limit what any caller can send or cause (S3, S7, S16, S9, S11) and make the GitHub client safe (S4, S15).
3. Then reduce the amount of third-party code (S21, S22, S13, S23).
4. Login (S12) is the strongest single defence but is on hold by the owner's choice, so the server must stay on `127.0.0.1` until then.

**Out of scope for now:** multi-user accounts, encryption of the database file, attacks needing local admin rights.

## 6. Lessons so far

- **A value written as `default=f()` is computed once; `default=f` is computed per row.** This applies to SQLAlchemy columns, Pydantic fields and Python function arguments alike. The same family of bug is `default=[]`, one list shared by everything.
- **Duplicate logic hides bugs.** The job worked, so the project looked healthy, while the route copy was broken. One shared function plus one test for each caller removes the whole class.
- **A keyword argument typo on an ORM model fails only at run time.** No test meant nobody saw it. A single route test with a fake GitHub would have caught it.
- **A config typo can pass silently.** `from_attribute` (missing `s`) is ignored by Pydantic; the code only works because FastAPI turns that option on itself.
- **`allow_origins=["*"]` with `allow_credentials=True` is not "open for development".** Starlette answers by echoing the caller's origin, so every site gets full access.
- **Never return `str(e)` to a client.** Log it, send a fixed sentence.
- **Leftover test values ship.** `minutes=0.5` had a comment to change it later. A setting with a safe default cannot be forgotten this way.
- **Testing an app with a scheduler and an import-time engine:** set the database URL before importing the app, use an in-memory SQLite engine with `StaticPool`, override `get_db`, and create `TestClient(app)` without `with` so the lifespan (and scheduler) never run. Block `socket.socket.connect` so a missed mock fails loudly instead of calling the internet.
- **Keeping everything inside the repo takes explicit settings:** `TMPDIR`, pip's cache and config, pytest's cache and Python's bytecode all default to other places or leave files behind.
- **A script outside the repo root needs `PYTHONPATH`.** The probe in `.venv/tmp` could not import `app` until the root was put on the path.
- **Uncommitted work is fragile.** Earlier work on this project lived only in one folder's working tree and is absent from this checkout. Small commits after each finished item would have carried it over.
- **CORS is not a firewall.** It decides who may read an answer, not who may send a request. A request with no body and no special header (`POST /leads/sync`) is sent by the browser from any page. Stopping it needs a server-side check of the `Origin` header, or a login.
- **A local server is not private.** Every page in the browser can reach `127.0.0.1`, and DNS rebinding can make a hostile site look same-origin unless the `Host` header is checked.
- **Data fetched from an API is still user input.** Issue titles and logins are written by strangers. Validate them like a form field, and think about every place they travel to later (HTML, logs, chat messages).
- **Check what the framework already does before adding a defence.** The probe showed that unknown fields are dropped, `javascript:` URLs are refused and wrong content types are rejected. Those need a test to keep them, not new code.
- **Plan the security of a feature with the feature.** The Discord, provider and desktop items each have a gate item written before any code exists.
- **Look for lost work inside git first.** Branches, stash, worktrees and the remote can all be checked without leaving the repository. `git log --all` also includes tool snapshot refs, which can show working-tree text that was never committed.
- **A long list needs an order.** 62 open items are only useful with a stated order and small, self-contained entries; otherwise the list itself becomes the obstacle.

- **A network guard must cover DNS, not only connections.** An unmocked HTTP call looks up the host name first. Blocking only `connect` would still let that lookup leave the machine.
- **"Block everything" can break the test runner itself.** asyncio on Windows uses a loopback connection internally. The guard therefore blocks everything except loopback.
- **Test the test tools.** The guard has its own test, and it was checked by switching the guard off and watching that test fail. A guard nobody has seen fail proves nothing.
- **One fake that records its use is enough.** A single small class stands in for both the HTTP session and its response, and keeps the arguments it was given, so later tests can check timeouts and headers without new machinery.
- **Strict settings cut both ways.** pydantic-settings refuses unknown keys in `.env`. That catches typos, but one stray key stops the app at import.

- **The origin `null` is not "nobody".** Pages opened from disk and sandboxed frames on any website all send `Origin: null`. Allowing it to make `file://` work would allow far more than the one local file.
- **Do not trust `Host` to prove same-origin.** In a DNS-rebinding attack the attacker controls both `Origin` and `Host`, so comparing them proves nothing. Compare against a fixed list.
- **Lists in environment variables need care.** pydantic-settings expects JSON for a list field. `NoDecode` plus a small validator gives the plain comma-separated form people actually type.
- **Fail at start-up, not at request time.** A bad `CORS_ORIGINS` stops the app with a clear sentence. A security setting that is silently ignored is worse than a crash.
- **A mutation check can lie.** `if False and a or b` still runs `b`. After mutating, confirm that every test meant to fail did fail.
- **Security fixes can change how the product is used.** Closing CORS ended "open the HTML file". The README was changed in the same step, so the instructions never describe something that no longer works.

- **Allow what is known to be safe instead of escaping what is known to be dangerous.** The keyword rule lists the permitted characters. There is no quote or colon to escape, so there is no escaping bug to make.
- **Validate at the edge and again at the point of use.** The edge check gives a good error message; the inner check protects callers that never pass the edge (the scheduled job). One shared constant keeps them equal.
- **Regex details matter for security.** Python's `$` matches before a final newline, so use `fullmatch`. Pydantic's engine has no lookahead, so the "not blank" rule was written as a first-character class.
- **Status codes are part of the design.** 502 for "the service behind me failed" and 429 for "wait" let a client react correctly without reading any text.
- **Make test doubles behave like the real thing where it matters.** Real HTTP headers ignore case; a plain dict in the fake would have passed tests that fail against GitHub.
- **Two layers show their value in mutation runs.** With the route check removed, the provider check still stopped every bad keyword. Defence in depth is visible, not just claimed.

- **Turn a "remember to change this" comment into a rule the program enforces.** The 30-second interval had a comment asking for 60. A setting with a safe default and a floor cannot be forgotten.
- **Think about restarts when choosing "run at start-up".** With auto-reload, start-up happens on every file save. A job that runs at start-up would call GitHub each time.
- **Pull construction out of start-up code to make it testable.** `build_scheduler()` returns an object that can be inspected without running it. No sleeping, no clocks.
- **Test what ships, not what the test environment sets.** The `defaults` fixture removes every environment value before building `Settings`, so a test fails when a shipped default becomes unsafe.
- **Limits inside one process do not hold across processes.** `max_instances=1` cannot see a second worker's scheduler.
- **Keep debugging aids, but off.** SQL echo is one setting away, instead of deleted or always on.

- **Get someone who has not seen your notes to test the work.** The independent tester found a critical bug that two audits by the author missed, and a flaw in the test harness itself. Hiding the notes cost some repeated findings and was worth it.
- **Check a reviewer's report before acting on it.** Every new finding was re-run here first. All held this time; the habit is what matters.
- **A green suite only proves what the tests ask.** 55 tests passed with the main feature broken, because every test was about a defence or the harness. Each documented feature needs at least one test that uses it the way a user does.
- **Test doubles must be configured like the real thing.** The test session used default options, the real one `autoflush=False`. Build both from one shared set of options, so they cannot drift.
- **What goes in must be able to come out.** Input was validated in one form (before encoding) and output in another (after). Validate the exact value that will be stored, and never let reading stored data fail on a rule that writing did not enforce.
- **One bad record should cost one record.** A single bad row made the whole list fail; a single bad GitHub item made the whole batch fail. Skip and count the bad one.
- **Limits need both ends.** The sync interval had a floor but no ceiling, and a huge value crashed start-up in another library.
- **Do not use a plain object as a counter for outside data in JavaScript.** Keys such as `constructor` already exist on it. Use a `Map`.
- **Placeholder UI becomes a bug when it looks real.** A fixed chart and "Live sync" badge tell the user something that is not true.

- **When merging a review, map every finding to an item.** The first merge covered each headline but missed eight sub-points. A table "finding → checklist item" makes gaps visible and lets anyone check the claim "everything is in".
- **End a work session by checking what is still running.** Background tasks, helper agents, servers and open ports were listed and found clean. Processes that belong to other projects were identified and left alone; never stop a process before knowing whose it is.
- **A health check must test what the app needs.** "Can I reach the database" passes on an empty database; "can I read the table I serve" does not.
- **A fresh checkout starts by proving the docs, not trusting them.** In a new clone the first steps are: rebuild `.venv` from `requirements-dev.txt`, run the suite, and compare each open checklist item with the code. Only then pick work. Here that took one command and a few file reads, and it showed the docs were accurate.
- **Autoflush changes what a query sees.** With `autoflush=True` a `SELECT` first writes pending rows, so "is this URL already there" finds a row added a moment ago in the same session. With `autoflush=False` it does not, and the duplicate only shows up as an error at commit. Code that checks before inserting must not depend on which setting is on.
- **A red test must be red for the right reason.** The first failing run was an import error, which says nothing about the behaviour under test. Get the test to fail on its own assertion before making it pass.
- **Count characters where they are stored, not where they are typed.** One `é` is one character in the request and six (`%C3%A9`) in the stored URL. A length rule must be applied to the final form.
- **Column defaults appear at flush, not at construction.** `Lead(...)` built in memory has `tech_stack = None` until it is written. A test that validates an unsaved object must set such fields itself.
- **Keep failing output short when the data is long.** A traceback that repeats a 2,400-character URL hides the one line that matters. Use `--tb=line` and cut long lines.
- **Log counts, not content, for rejected outside data.** The reason something was rejected is often that it is too long or oddly shaped; that is exactly what should not go into a log.
- **Re-run a reviewer's finding with its exact input.** "100,000 nested brackets" crashed only when the brackets were closed, and already at 5,000. A finding is recorded with the smallest input that triggers it, found by running it.
- **Error answers are code too.** `NaN` was refused correctly, then the 422 answer crashed while repeating it. An error path that echoes input inherits every problem of that input.
- **A size limit does not stop a small hostile body.** 10 KB of brackets is enough to exhaust the parser's recursion. Limits on size, depth and shape are separate defences.
- **Repeat the outside test after fixes.** The second run showed which fixes held and that the open list is nearly complete: 12 findings, 1 new item.
- **An index of findings is not the findings.** The table "finding → item" showed where each finding belonged, but nine items did not yet hold the detail. Check both directions: every finding names an item, and every named item states the finding.
- **A clean `git status` can hide a missing ignore rule.** A folder can be hidden by the private `.git/info/exclude` of one clone while `.gitignore` no longer lists it. `git check-ignore -v <path>` shows which file does the hiding.
- **Status words about Git go stale; commit hashes do not.** The docs said "nothing committed" and were then committed themselves, so the sentence was false in every later checkout. Write "as of commit `abc1234`" or "committed in `abc1234`" instead. The same holds for line numbers in checklist items: quote the code, and treat the number as a hint.
- **Fix the cause, not the typo.** `score=` → `comfort_score=` would have made the button work, and left two copies of the loop to drift again. Moving the loop into one function removed the line that held the typo.
- **Pin two entry points to one behaviour by parametrising the caller.** `@CALLERS` runs the same test body once through `POST /leads/sync` and once through the job. If the two ever differ again, one of the pair goes red.
- **A safety net can hide a broken step.** With the `IntegrityError` catch in place, a plain "sync twice, expect the same rows" test still passes when the lookup of stored URLs is removed: the insert fails, the catch swallows it, the rows look right. A mixed batch (`[1, 2]`, then `[1, 2, 3]`) shows the difference, because issue 3 is then lost. The mutation check "no lookup" confirmed it: 3 tests red.
- **A race can be tested without threads.** Wrap the session's `commit` so that a second session stores the clashing row first, then call the real commit. The order is fixed, so the test is not flaky.
- **After an expected failure, use the same object again in the test.** Reading the result through the rival session would pass even if the rollback were missing. Reading through the failed session proves it is usable; the mutation check "no rollback" turned exactly this test red.
- **Database error messages are data.** SQLAlchemy puts the SQL and its parameters into the exception text. Logging `str(e)` writes lead titles and URLs into the log; log the type name and a count.
- **`expire_on_commit=False` makes `refresh` optional, and shows a hidden difference.** The objects keep their values after commit, so the answer can be built without another query. It also showed that a fresh object and a row read back are not identical: `created_at` has a zone in one and not in the other (B3).
- **Scratch files belong outside the tracked tree.** `temp.py` called the Hacker News API at import (`asyncio.run(main())` at module level, no `if __name__ == "__main__"`). Any tool that imports every module, or a test collector pointed at the root, would have made a network call. Experiments go into a git-ignored folder (`.venv/tmp/` here), and a test keeps the root clean.
- **A rule about the repository can be a test.** "No scripts at the root" is one line with `Path.glob`. It runs in the normal suite, so the rule does not depend on anyone remembering it.
- **Split an item when its rules are independent.** S7 held size limits, URL rules, a naming rule and unknown-field refusal. Each has its own design question and its own tests; done together they would have been one large change that is hard to review. The split cost five lines in the checklist.
- **A limit is a policy for each caller, not one number.** The same 255 means "refuse" for a person at the API and "shorten" for text fetched from GitHub. Deciding this per caller avoided a regression: with the limit alone, every GitHub issue with a 256-character title would have vanished without a trace.
- **Tie a limit to the thing it protects.** `TEXT_MAX_LENGTH` and the column size were two 255s in two files. A three-line test compares them, so changing one without the other fails the suite (mutation: 5 cases red).
- **Know the order of trimming and measuring.** Pydantic strips first and measures after, which is what makes a title of spaces invalid and lets a 255-character title with spaces around it pass. The provider cuts before the trim, so it can only make text shorter than the limit, never longer.
- **Refusing input is not the same as not paying for it.** The 2 MB title is refused now, but the server still read it, parsed it and sent 2 MB back in the error. Field limits, a body size limit (S16) and a quiet error answer (S36) are three separate defences.
- **Committed work makes the next setup short.** This checkout started with all 62 tests and the finished items already in place, because the previous session's work had been committed and pushed. The earlier checkouts each had to redo the same items by hand.

## 7. How the tests work

```text
conftest.py (top)   set TMPDIR and pin every setting (Database_URL, CORS_ORIGINS, ...)   → then import app
no_network          every test: non-loopback connect or DNS lookup raises
session_factory     new in-memory SQLite (StaticPool) per test, built from the app's SESSION_OPTIONS; also given to the scheduled job
client              get_db override + TestClient(app) without `with` (scheduler never starts)
fake_github(...)    replaces aiohttp.ClientSession; records session_kwargs and calls
issue(...)          builds one GitHub search item
```

- Tests are plain functions; coroutines are run with `asyncio.run`.
- A new test for an API route asks for `client`; one for the GitHub client asks for `fake_github`; one for the scheduled job asks for both.
- A rule about saving fetched leads goes into `tests/test_sync.py` with `@CALLERS`, so it is checked through the route (`by_route`) and through the job (`by_job`).
- Every new defence gets a mutation check: switch it off, see the test fail, switch it back.
- A new setting gets a line at the top of `conftest.py` (so a real `.env` cannot change test results) and, if its default matters for safety, a test through the `defaults` fixture in `tests/test_security.py`.

## 8. How to run things

```bash
export TMPDIR="$PWD/.venv/tmp" PIP_CONFIG_FILE=/dev/null PIP_NO_CACHE_DIR=1
.venv/bin/python -m pip install -r requirements-dev.txt   # app + test dependencies
.venv/bin/python -m pytest                      # 85 tests, offline
.venv/bin/python -m http.server 5500 --bind 127.0.0.1 --directory frontend   # dashboard at http://127.0.0.1:5500
.venv/bin/alembic upgrade head                  # creates ./leadsense.db
.venv/bin/uvicorn app.main:app --reload         # starts the API and the scheduler (calls GitHub)
```

Note: the server calls GitHub every 60 minutes, first after one interval. `SCHEDULER_ENABLED=false` switches that off.

## 9. Recommendations and feature ideas (2026-11-27)

Given when the owner asked "any recommendations?", and recorded here and in `TODO_CHECKLIST.md` at the owner's request. They are proposals, not decisions. The checklist item named in each line holds the steps and tests.

### What the product is missing most

LeadSense promises two things: leads ranked by how well they fit the owner's skills, and a view of how those skills grow. Today it delivers neither, although the plumbing (fetch, store, list, sync) works.

| Idea | What it gives the user | Why now | Cost or trade-off | Item |
|---|---|---|---|---|
| True 0 to 5 score | A score that matches the README and the dashboard | Decided already (D1); small change | Stored rows need a re-score (Q8) | B5 |
| Tech read from the issue | Different leads get different scores | Today every lead found with `fastapi` scores 4, so ranking is impossible | Word matching gives false hits ("go", "rust" in prose); needs a whole-word rule and a test table. Repository language needs one extra request per repository, so it is left for later | Q6 |
| Several keywords | Leads beyond one search word | One hard-coded keyword limits the whole product | More requests per run; keep the list short | B10, 3.4 |
| Lead status (new, saved, dismissed, applied) | The list becomes a to-do list, not a pile | Needed by clean-up (3.6) and notifications (3.2) | A migration and the first write endpoints that change rows, so authorisation rules apply (S33, D6) | Q5 |
| Skill level history | The "progression" the README promises | Builds on Q7 | A new table and endpoint; only worth it once the score is useful | Q7, Q17 |
| Notifications, more sources, desktop wrapper | Reach and convenience | Later: they multiply a score that is not useful yet | Each brings its own security gate (S26, S27, S28) | 3.1 to 3.3 |

### Simpler designs for a tool that runs on one machine

- **Serve the dashboard from the API (S10).** One origin, so the browser needs no CORS for the page. The allow-list and the origin check stay as a safety net. Trade-off: the page is no longer a file that can be opened by double-click (already true since S1).
- **CSS file in the repo, no CDN script (D3, S13, S23).** Works offline, allows a strict Content-Security-Policy, removes a third party that could change the page. Trade-off: a build step (Tailwind) or more hand-written CSS.
- **Listen on `127.0.0.1`, check `Host`, check `Origin` on writes (S17, S10, S14).** Three cheap checks that cover the realistic attacks on a local tool (another web page, DNS rebinding, another machine on the network). The API key (S12) adds little on top until the API must be reachable from elsewhere. Trade-off: no protection against other programs on the same machine; that is accepted for a personal tool.
- **Optional GitHub token and conditional requests (S4, Q16).** 30 searches a minute in place of 10, and an unchanged answer costs nothing. Trade-off: a secret to keep out of logs, the repo and error messages (S19).

### Process

- **One commit per finished item (Q1, D5).** The largest waste in this project so far was redoing finished work in new checkouts.
- **Short dependency list (S21).** 70 pinned packages for about 8 direct imports. Fewer packages: faster setup, less to audit.
- **Defer what does not fit the threat model.** Hash-pinned installs (S22), file permissions (S25) and the multi-worker lock (Q11) protect against situations a one-laptop tool is not in. Keeping them open but deferred is cheaper than doing them and more honest than deleting them.

### Lesson

- **Hardening a feature that does not work yet has an order problem.** The security list was right to come first for what any web page could reach (tiers 0 and 1). After that, each further defence protects a score that says the same thing for every lead. Checking "is the thing we protect useful yet" belongs in the ordering, next to "how bad is the hole".
