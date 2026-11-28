# LeadSense walkthrough and lessons

A guide to how the project works, why it is built this way, and what was learned while working on it. Updated with every task. Dated history is in `PROJECT_JOURNAL.md`; open work is in `TODO_CHECKLIST.md`.

Last updated: 2026-11-28, session 7 in checkout `leadsense-edit` (commit `4f036ca`, which holds all of session 6; setup and read-only survey; then two agents with one item each: S37b, a lone surrogate in a lead is pinned as a 422 by a test, and Q24, placeholder rows while the first load runs; then the same agents again: S16a, a request that declares a body above 64 KB gets 413 before it is read, and Q25, the stat numbers count up; then S16b, the bytes that really arrive are counted against the same limit, and Q26, a tick on the sync button after a sync that worked; then S16d, the 413 closes the connection, and Q27a, one visible keyboard focus ring for every control; then S16e, a deadline for the whole request body with a 408, and Q27b, buttons press and stat cards lift; then S16f, any answer sent while a body is unread closes the connection, and Q27c, every transition on the page takes its timing from the motion tokens; 230 tests pass, uncommitted). Before that: 2026-11-28, session 6 in checkout `leadsense-try` (commit `8757fbe`, which adds only session 5's docs edits; setup and read-only survey; then two agents with one item each: S7e, a lead URL must use `https`, and S24, the dashboard links only to `http` and `https` URLs; then the same agents again: S36, a 422 answer repeats nothing that was sent, and Q22, the motion foundation of the dashboard with a fade-up on load; then S37, deep JSON bodies, found already fixed by S36 and pinned with tests, and Q23, lead rows appear in a short stagger; 133 tests pass, uncommitted). Before that: 2026-11-28, session 5 in checkout `leadsense-core` (commit `787fe01`, which holds all of session 4; setup and read-only survey, 97 tests pass, no code change). Before that: 2026-11-28, session 4 in checkout `leadsense-base` (commit `a965c0a`, which holds all of session 3; setup and survey; then S7b: a lead URL may not carry a user name or password; then a security review, a good-practice review and two scanners, with S38 done: `aiohttp` 3.14.4; then official documentation looked up for 12 open items; then the first of them done, S7d: unknown fields in a lead are refused; 97 tests pass, uncommitted). Before that: 2026-11-27, session 3 in checkout `leadsense-lab` (commit `dcd1be6`, which holds the session 2 work; then B1 and B2 done: one shared function saves fetched leads; then S8: `temp.py` removed; then section 9, recommendations and feature ideas, added; then S7a: size limits on lead text and tags; 85 tests pass). Before that, session 2 in checkout `leadsense-next` (commit `016a7c1`; test harness, S1, S14, S2, S3, S5 and S6 done; two independent test runs merged in; 1.3, S34 and B7 done, 62 tests pass).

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
| `app/main.py` | Builds the FastAPI app, the body size limit (adds `BodyLimitMiddleware`), the CORS allow-list, the write check for foreign origins, the 422 handler that answers with `type`, `loc` and `msg` only (`hide_input_in_validation_errors`), `build_scheduler()` and the lifespan that starts and stops the scheduler. Routes `/` and `/health`. |
| `app/api/leads.py` | `POST /leads/` (manual create), `GET /leads/` (list, newest first), `POST /leads/sync` (fetch from GitHub now; 422 for a bad keyword, 429 or 502 with a fixed sentence when GitHub fails; saving is done by `save_new_leads`). |
| `app/core/config.py` | `Settings` (pydantic-settings, reads `.env`): `PROJECT_NAME`, `Database_URL`, `CORS_ORIGINS` (validated allow-list), `SYNC_INTERVAL_MINUTES` (floor 5), `MAX_BODY_BYTES` (64 KB, floor 32 KB), `BODY_TIMEOUT_SECONDS` (30, floor 5), `SCHEDULER_ENABLED`, `DB_ECHO`. |
| `app/core/body_limit.py` | `BodyLimitMiddleware`, a plain ASGI layer: refuses a declared body above `MAX_BODY_BYTES` without reading it, counts every other body as it is read, and answers both with the same fixed 413, which also tells the server to close the connection. A body not read to its end within `BODY_TIMEOUT_SECONDS` of the first read gets a fixed 408 the same way. Any answer that starts while a body is unread, a refusal or a normal one, is given `Connection: close`; a request without a body keeps its connection. `BodyTooLarge` and `BodyTooSlow` (base `BodyRefused`) are the errors it raises into the reader to stop the reading. |
| `app/db/base.py`, `models.py`, `session.py` | Declarative base, the `Lead` table, the async engine, the `get_db` dependency. |
| `app/schemas/lead.py` | `LeadCreate` (input: trimmed text of 1 to 255 characters, URL `https` only, without user name or password, at most 255 once encoded, at most 20 tags of 1 to 50 characters) and `LeadResponse` (output, no input rules). The limits are named constants. |
| `app/services/github.py` | `GitHubProvider.fetch_leads`: checks the keyword (`KEYWORD_PATTERN`), sends one search request, maps items to `LeadCreate`. Raises `RateLimitError` or `ProviderError` on failure. |
| `app/services/scorer.py` | `ProgressionEngine`: skill table and `calculate_score`. |
| `app/services/leads.py` | `build_lead` (one `LeadCreate` → one scored `Lead` row) and `save_new_leads` (stores the fetched leads that are new, returns them). Used by the sync route and the scheduled job. |
| `app/services/automation.py` | The scheduled job: fetches with the keyword `fastapi`, opens its own session, calls `save_new_leads`, and survives a database error (logs its type). |
| `alembic/` | Migrations: `9a07757368b9` creates `leads`, `26fbbbaef957` adds `author`. |
| `frontend/index.html` | Single-page dashboard: Tailwind (CDN), vanilla JS, calls `http://127.0.0.1:8000`. Escapes every value (`escapeHtml`) and links only to `http`/`https` URLs (`safeUrl`). Motion: tokens on `:root` (`--motion-*`), every moving rule inside one `prefers-reduced-motion: no-preference` block, class `rise-in` for the entrance on load, class `row-enter` for lead rows (set by `renderTable(true)` only). Loading: `showSkeleton()` puts one page of placeholder rows and `aria-busy` on the table body during the first load; `setRows()` is the only writer of real rows and clears both. Stat numbers are written by `countTo()`, which counts up when motion is allowed. The sync button gets the class `synced` (a tick) for `--motion-hold` after a sync that worked. Keyboard focus: one `:focus-visible` rule for everything, ring colour from `--focus-ring` (white inside `.bg-ink`). Enabled buttons and boxed links shrink a little while pressed; stat cards lift 2 px under a pointer that can hover. Colour and opacity changes of links, buttons and fields are eased by one default rule from the motion tokens; no Tailwind `transition` utility is used. |
| `tests/conftest.py` | Test harness: network guard, in-memory database, API client, fake GitHub. |
| `tests/test_smoke.py` | 10 smoke tests for the harness and the main paths. |
| `tests/test_sync.py` | Saving fetched leads: each rule is tested through the route and through the job (`@CALLERS`), plus the lost race and the job's database-error path. |
| `tests/test_security.py` | One short test per security defence (S1, S14, S2, S3, S5, S6, S34, S8, S7a, S7b, S7d, S7e, S36, S37 so far). |
| `tests/test_dashboard.py` | Text checks on `frontend/index.html`: every link built from a lead URL goes through `safeUrl` (S24); motion rules of the `<style>` block (Q22, Q23); the loading skeleton (Q24); the count-up of the stat numbers (Q25); the toast and the sync button's tick (Q26); the focus ring and its contrast (Q27a); press and lift (Q27b); transitions from the tokens only (Q27c). Behaviour of the page script is checked by hand in Node, see section 7. |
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

- **A lead URL is checked twice, by two sides that do not trust each other (S7e, S24).** The API refuses anything but `https` when a lead is created (`url_uses_https` in `LeadCreate`, first of three URL validators: scheme, then credentials, then length, so a caller gets one error for the leftmost fault). The dashboard, on its own, turns a URL into a link only when the text starts with `http://` or `https://` (`safeUrl`). The page is the looser of the two on purpose: it must still show rows stored before the `https` rule, and its job is only to make sure that no stored value can run as script. Trade-off: the rule exists in two languages and the two can drift; the page's rule was kept so simple (one prefix test) that there is little to drift.

- **What a client is told when its input is refused (S36).** Status 422 and, per fault, three things: `type` (a stable code such as `url_not_https`), `loc` (where), `msg` (a sentence). Nothing the caller sent comes back. Messages pass only for the error types on an allow-list in `app/main.py`; any other type reads "Invalid value". Trade-off: adding a field with a new kind of rule means adding its type to the list, or its message stays generic. That cost is small and visible; the opposite mistake (a message that quotes a password or the server's pattern) is silent.
- **How much and how slowly a client may send (S16a, S16b, S16d, S16e, S16f; S16c, S16g, S16h open).** One setting, `MAX_BODY_BYTES` (64 KB; a full lead is at most about 22 KB). A request that declares more is answered 413 before a byte of the body is read. Every other body is counted while the route reads it and gets the same 413 the moment it passes the limit, so a chunked body or an understated length gains nothing. The check is the innermost of the three layers, so the origin rules apply to it like to any other request. Trade-offs: 64 KB is far above what a lead needs, chosen so that no real client ever meets the limit; a declared size is used only to refuse early, never as a reason to accept; the app's own 400 for an interrupted read is dropped and replaced, which means the layer wraps `send` as well as `receive` (more code, one answer); every answer that goes out while a body is still unread carries `Connection: close`, because without it the server would go on taking in the rest with no idle timeout; the price is one reconnect for a client that was refused or that sent a body to a route that ignores it, and requests without a body, which is everything the dashboard sends, are not touched; the body also has one deadline as a whole (30 s from the first read, then 408), because the server has no timer of its own for a body that trickles in; a deadline per piece would have been simpler to write and useless against one byte a minute; what happens before the first read (slow headers, a silent connection) is out of the app's reach and left to the run command and a proxy (S16g); the field limits (S7a) are still needed, because 64 KB of title is still not a title.

- **How the dashboard moves (Q22, plan Q23 to Q29).** No library: CSS in the page's own `<style>` block, values from eight custom properties (`--motion-*`). Only `opacity` and `transform` are animated, 150 to 400 ms, ease-out for what enters and ease-in for what leaves. The static page is the default; every rule that moves something lives in one `@media (prefers-reduced-motion: no-preference)` block, so a user who asked for less motion, an old browser and a broken script all get the same complete page. Trade-offs: no spring physics or scroll effects (a library would give them, at the price of a download, a CDN or a build step, and a harder Content-Security-Policy); delays come from classes (`rise-1` to `rise-6`), not inline styles, which is a little more CSS but keeps S23 possible.
- **How the dashboard shows loading (Q24).** During the first request the table body holds eight placeholder rows built by the script, and is marked `aria-busy`. Three choices, each with its price. Built by the script, not written in the HTML: the skeleton appears a moment later, but a broken script leaves an empty table and not an endless shimmer. One exit (`setRows`) for every kind of real content: one more small function, and in return no branch can forget to remove the placeholders. First rows appear without the row stagger: the page loses one small flourish on first load, and gains a single entrance (the section's) in place of two overlapping ones. Not solved here: the footer text and the screen-reader announcement (Q30, Q31).
- **How the stat numbers move (Q25).** Motion written in JavaScript is outside the CSS opt-in block, so the script asks the same question itself and counts only on a clear yes (visible tab, `prefers-reduced-motion: no-preference`, readable tokens). Duration and curve are read from the CSS tokens, not repeated in the script. The end value is written by a timer as well as by the last frame, so a hidden tab cannot freeze a card half-way. Trade-off: a small cubic-bezier solver lives in the page; the alternative was a second copy of the motion numbers.
- **How keyboard focus is shown (Q27a).** One rule for the whole page, `:focus-visible`, naming no element, so nothing can be left out. It is forced with `!important` because the Tailwind CDN build adds its styles after the page's own; the alternative, relying on load order, would have worked until it did not. The ring's colour comes from a custom property that dark surfaces override, and the default is chosen to remain visible even where the override is forgotten. Trade-off: `!important` is a blunt tool, accepted here because a focus ring that loses a tie is an invisible failure.
- **How controls answer the pointer (Q27b).** Press: every enabled button, by element, plus links drawn as boxes. Lift: stat cards, only where the device can hover. Both only when motion is allowed. Trade-offs: "a link with its own horizontal padding" is a rule of thumb for "looks like a button" and can miss one; the card shadow does not change with the lift, because the only allowed way to fade a shadow did not fit the cards' markup; the lift may make cards look clickable, which is for the owner to judge in a browser.
- **Where transitions get their timing (Q27c).** From the motion tokens and nowhere else. One rule with no weight covers every link, button and text field and names the four properties they change (three colours and opacity); the press rule adds `transform` when motion is allowed. Tailwind's `transition` utility is not used any more: its numbers only happened to match, and its property list is wider than this project allows. Trade-off: the search box's focus ring (a `box-shadow` in Tailwind) now appears at once, and the selects are not in the default.
- **What may be searched for (S3).** One allow-list pattern, `KEYWORD_PATTERN`, kept next to the code that builds the GitHub query. It is checked at the route (422) and again inside the provider (`ValueError`), so the scheduled job and future callers are covered. Cost: unusual keywords are refused until the pattern is widened.

- **How often GitHub is called in the background (S5).** `SYNC_INTERVAL_MINUTES`, default 60, never below 5. One run at a time, missed runs merged, first run one interval after start-up. `SCHEDULER_ENABLED=false` runs the API with no background calls. Cost: no automatic fetch right after start-up; the dashboard button does that.
- **SQL logging (S6).** Off by default, `DB_ECHO=true` turns it on for debugging.
- **Input model and output model are separate (S34, B7).** `LeadCreate` is strict: the URL must be `http`/`https` and at most 255 characters after percent-encoding (`URL_MAX_LENGTH`, the column size; error type `url_too_long`). `LeadResponse` is lenient and stands alone (`url: str`, `from_attributes=True`): it describes what is in the database, whatever rules were in force when the row was written. Cost: field names are listed twice. Gain: tightening input can never break reading.
- **Limits on what a lead may hold (S7a).** The limits are the column sizes (`TEXT_MAX_LENGTH = 255`, tied to the model by a test) plus two chosen numbers for tags (20 tags, 50 characters each: far above any real tech list, far below anything that hurts). Text is trimmed first, so `"   "` counts as empty. Two callers, two policies: a person posting a lead gets a 422 and can fix the input; text from GitHub is cut to fit by `clip()` in the provider, because nobody is there to fix it and a long title is still a good lead. Cost: a cut title loses its end without a mark, and a title made only of spaces is skipped.
- **A lead URL is a plain address, nothing more (S7b).** `LeadCreate.url_has_no_credentials` refuses any URL with a user name or password. Two reasons: the URL is stored and shown, so a password in it is published; and a user name can be dressed up as a host (`https://github.com@evil.example/`). The rule is in the model, not the route, so the same line protects manual input and the GitHub sync, where such an item is skipped. Decided on the parsed URL, never on the raw text: `@` in a path or query is ordinary, and the parser already settles tricks such as `\` before the host. Cost: a real link with credentials (rare, and bad practice) cannot be stored. The error names the rule and carries no values.
- **The lead input model says what it takes, and refuses the rest (S7d).** `LeadCreate` has `extra="forbid"`. Before, an unknown field was dropped in silence: safe, since nothing unknown reached the database, but a caller who misspelt `title` as `titel` got an error about a missing title and one who sent `comfort_score: 5` got 200 and a score of 0. Now each unknown field is named in a 422. Second gain: a column added to the model later cannot become settable from outside just because the name happens to match; it has to be added to `LeadCreate` on purpose. Cost: stricter for clients that send extras. Only the input model is strict; `LeadResponse` and the provider's reading of GitHub's JSON stay tolerant, because GitHub may add keys at any time.
- **A dependency with a published advisory gets the fixed patch release, even when the risk here is small (S38).** `aiohttp` 3.14.3 had 17 advisories, nearly all for its server side, which the app does not use. Reading each one to prove "not affected" costs more than a patch bump and has to be repeated at every audit; the bump costs one line and a test run. The line is drawn at patch releases with a green suite: a minor or major jump is its own item with its own reading of the change log. Not done on purpose: the three other flagged packages, because the app does not import them and the right fix is to stop installing them (S21).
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
BodyLimitMiddleware            declared above MAX_BODY_BYTES -> 413, body never read;
                               otherwise bytes are counted as the route reads them -> 413 once past the limit;
                               body not complete within BODY_TIMEOUT_SECONDS of the first read -> 408;
                               any answer while a body is unread -> Connection: close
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

### Third review (2026-11-28, session 4): two agents and two scanners

- Asked for: relevant MCP servers, good practice, security, at most two agents. `context7` and `semgrep` were added to the owner's Ink account; both need the owner's sign-in before they offer any tool, so the work used what needs no account: web documentation, `bandit` and `pip-audit`.
- Security review: no critical or high finding. Ten low or medium ones, the main one being that the default allow-list trusts port 5500, which other local projects use too (S39, D7).
- Good-practice review: the two that matter are a scheduled sync that is dropped when it starts more than a second late (B14) and logging that is never set up (Q18).
- Scanners: `bandit` found nothing in 426 lines. `pip-audit` found advisories in four of 78 packages; the one the app uses, `aiohttp`, was moved to the fixed patch release (S38).
- All 23 results are mapped to items in a table near the end of `TODO_CHECKLIST.md`.
- Fourth pass, same day: are there MCP servers without sign-in? Yes: `context7` and `deepwiki` answer `tools/list` and `tools/call` over plain HTTPS with no account. `deepwiki` was added to the Ink account too. Ink's own connection to all three servers failed ("error sending request"), so the lookups were made from the repo with a 25-line script (`.venv/tmp/mcp/call.py`). Twelve open items got a **Docs 2026-11-28** line with the documented practice; the sources are in the last table of the checklist.
- One recorded claim was wrong and is corrected: a hung GitHub fetch does not stop the background sync for good. aiohttp ends it after its default 300 s.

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
- **A sync commit copies a folder, not a history.** `fcd6d49` ("Sync ... from leadsense-alt") copied an older folder over the newer one: 1,031 lines gone, `temp.py` back, `tests/test_sync.py` deleted. `a965c0a` put everything back two minutes later, and `git diff bcef39b a965c0a` is empty, so nothing was lost. Before a sync from another folder, compare it with `HEAD` (`git diff --stat`); a large count of deleted lines in tests and docs means the folder is the older one.
- **Ask the parser, not the string.** "Does the URL contain `@`?" is the wrong question: `https://example.com/a@b` is harmless and `https://github.com@evil.example/` is not. `url.username` and `url.password` answer the right one, and the stored text is the parser's normalised form, so what was checked is what is shown.
- **`is not None`, not truthiness, for "is it there".** A password with an empty user name gives `username=None, password="secret"`. A check written as `if url.username and url.password` lets it through; the mutation check with exactly that line turned two cases red.
- **An error message is output too.** The custom error has a fixed sentence and no context, so the validator cannot leak the value it refused. The framework's own `input` field still does (S36): closing one echo showed the other.
- **Allowed cases need tests as much as refused ones.** Three URLs with `@` in harmless places are in the suite, so a later "simpler" check on the raw text fails at once.
- **A mutation runner must report the mutated run.** The first version of the S7b runner printed the result of a second run made after the file was restored, so every line said "92 passed". Six green lines for six broken defences looked wrong, and were: the script was at fault, not the tests. Print the run made while the mutation is in place, and distrust a mutation check that never goes red.
- **A reviewer who is told what is already known finds new things.** The first two independent tests were given nothing and reported mostly items that were already open (8 of 8 in one run). This time both agents got the list of open items as "do not report again". Result: 20 findings, 9 of them new items and the rest new evidence on old ones. Independence matters for the judgement, not for the inventory.
- **Check what a tool needs before counting on it.** Both MCP servers were added in seconds and then offered no tools: each wants a sign-in by the owner. A scanner that runs from a scratch venv (`bandit`, `pip-audit`) did the job the same hour. Have the plain route ready.
- **Keep scanners out of the app's venv.** They bring 30 packages of their own. In `.venv/tmp/scan/venv` they cannot change what the app runs with, and the audit reads a `pip freeze` of the real venv.
- **An audit result needs reading, not only counting.** "17 advisories" sounds like an emergency; 13 were about a server the app never starts. The count decides nothing, the affected code path does. The bump was still right, because it was cheaper than the proof.
- **Defaults are part of the attack surface.** The origin check held against every trick the reviewer tried, and the weak point was the list it trusts: a port that a popular editor extension serves other projects on. A correct check with a generous default is a generous check.
- **A library's default can cancel a setting next to it.** `coalesce=True` reads as "missed runs are caught up once". With the default grace time of one second the late run is dropped first, so the setting never applies. Check the defaults of the options not written down.
- **Change a file in its own encoding.** `requirements.txt` is UTF-16. The pin was replaced at byte level and checked with `iconv ... | diff`, which showed one line. Opening and saving it as UTF-8 in the same step would have mixed a format change into a security fix.
- **Documentation has a version, and the default answer is the newest one.** The first hit for APScheduler's late-run rules described version 4 (`add_schedule`, `coalesce="latest"`), which does not exist in the pinned 3.11.3. The pinned package itself was the reliable source: its `add_job` signature and `_configure` defaults. For a question about a default, read the installed code or run it.
- **Research is also a review of what was already written.** The aiohttp page says the default total timeout is 300 s. The checklist had said so in S4, and the same day a sub-point claimed that one hung fetch blocks the sync "until the server restarts". The reviewer's probe had used a job that never returns, which is not what a network hang does. A finding that was reproduced can still be wrong about the real cause; compare the probe with the real code path.
- **A protocol with a plain transport has a plain fallback.** MCP over HTTP is JSON-RPC in a POST. When the client's connection failed, `initialize` and `tools/call` from a short script gave the same answers. Knowing the layer below a tool keeps the work moving.
- **A guideline can overrule a tidy design.** S40 planned to strip control characters from GitHub titles, in the style of `clip()`. OWASP lists "cleaning" input as a pitfall, because it changes meaning. Cutting a title at 255 characters keeps a prefix; deleting characters inside it makes a different string. The item now records both options.
- **"No sign-in" and "connected" are two questions.** Whether a server wants an account is decided by the server. Whether the app can reach it is decided on this side. Test each one separately (`curl` showed 200 for two servers and 401 for the third) before concluding anything about either.
- **Strict on what you accept from people, tolerant on what you read from services.** The same day's change refused unknown fields in a posted lead and left GitHub's answer free to carry any extra key. The difference is who can fix it: a caller can correct a request, nobody can correct GitHub's format.
- **Safe is not the same as honest.** Dropping unknown fields was already safe. The fix was for the caller, who was told "200" about a request that was partly ignored. An API that hides what it did with the input makes its own bugs look like the client's.
- **A validation option also changes the published contract.** After `extra="forbid"` the OpenAPI schema carries `additionalProperties: false`. A check of the generated schema is a cheap second witness that the rule is on.
- **"Align with best practices" is a list, not a task.** The request named a whole research table. It became twelve items in a fixed order, security first, with the first one done and the larger ones marked for splitting. Progress is then a tick per turn, each with its own tests and mutation checks.
- **A fresh checkout is the cheapest audit of the docs.** Session 5 began in a new folder with nothing but the pushed commit. The install recipe, the test count (97) and the tick counts (21 done, 73 open) were each taken from the docs and then measured. All three matched, which says the docs can be trusted as the starting point; the day one of them does not match is the day to find out why before doing anything else.
- **Ask the commit what changed before reading everything again.** Session 6 started from `8757fbe`. `git diff --stat 787fe01 HEAD` listed the three docs and no code file, so the code was the same code session 5 had surveyed. The survey could then be a spot check (the files the next items touch) plus the two measurements that cannot be read off a diff: a fresh install and the full suite. Trade-off: this trusts the earlier survey; it is right only while the diff is docs-only.
- **Two agents can share one folder when the files are split before they start.** The backend agent got `app/schemas/lead.py` and `tests/test_security.py`, the frontend agent got `frontend/index.html` and a new `tests/test_dashboard.py`; neither was allowed to touch the three docs or to commit, and the docs were written afterwards from both reports. The one place they met was the shared test run: each saw the other's half-written test fail once. Telling each agent beforehand "judge only your own file, run the whole suite at the end" was enough. The backend agent also ran its mutation checks on a copy, so the other agent never saw a broken validator.
- **Validate first, escape second.** `escapeHtml(safeUrl(url))`, never the other way round. Escaping changes the text (`&` becomes `&amp;`), so a check after it would test something the browser never sees. The same order holds on the server: Pydantic parses the URL, the validators look at the parsed parts, and only then is it stored as text.
- **For "is this link safe", test the raw text, do not parse.** `new URL(value).protocol` looks more correct, but it forgives a leading space, accepts `http:example.com`, throws on bad input and behaves as its version decides. A string that starts with `https://` at position 0 cannot become another scheme in any browser. The narrow rule refuses a few harmless URLs; for a link on a dashboard that is the right side to err on.
- **A text check on the page proves the wiring, not the logic.** `tests/test_dashboard.py` fails when a link skips `safeUrl`, and stays green when `safeUrl` itself is broken (seen in the mutation check). Knowing which half a test covers is part of the test. The other half is the Node run, which is not in the suite yet (Q10).
- **Order validators so the caller gets one clear answer.** With the scheme check last (tried as a mutation), `http://user:pw@host/` is reported as a credentials fault and an over-long `http` URL as a length fault; fixing either would only lead to the next refusal. Scheme first, and each bad URL is refused once, for the leftmost reason.
- **An error message is output too.** The 422 answer was the one place where the API repeated whatever it was given: 2 MB in, 2 MB out, a password in, a password out. Nothing was "leaked" to a stranger, yet the fix removed three problems at once: answer size, secrets in other people's logs, and a crash (`NaN` could not be written back as JSON). When one small change closes several items, the items shared a cause; it is worth asking which other open items repeat input (S36b does).
- **Allow-list, not block-list, also for messages.** "Pass every message except the pattern one" is correct today and wrong the day someone adds a validator. "Pass only the messages that were read and found fixed" stays correct by default; what is new starts out generic.
- **A probe outside pytest is outside the safety net.** The network guard is a pytest fixture. A probe script that imports the app and calls `POST /leads/sync` with a keyword that passes validation makes a real request; one did (`?keyword=a&keyword=b`: FastAPI takes the last value, `b` is valid). Rule since then: a probe never calls the sync route or the job without first replacing `app.services.github.aiohttp.ClientSession`, or it is written as a pytest file so the guard applies.
- **Motion needs a budget before it needs ideas.** The request was "smooth animations". The first step was a list of numbers (three durations, three curves, one stagger) and one rule (movement is opt-in), not an animation. Eight later items can now each be small, and they will look like one design because they cannot pick their own timing.
- **Make the animated state the exception, not the default.** The entrance keyframes have only a `from`. If the animation never runs (reduced motion, an old browser, a blocked stylesheet rule), the element is in its normal state; nothing has to "arrive" for the content to be visible. The common opposite, hiding with `opacity: 0` and revealing by script, fails closed: one script error and the page is blank.
- **Reduced motion is not "no feedback".** Removing the spinner's rotation and leaving a still icon would tell the user nothing during a slow sync. The reduced version keeps the signal and drops the movement: an opacity pulse.
- **Find the cause before choosing the cure (S37).** The item said "the JSON parser raises `RecursionError` at 5,000 levels" and offered three defences. The agent was asked to reproduce it first and found the parser was innocent: the crash came from writing the caller's nested input back into the 422 answer, which S36 had removed the turn before. Result: zero lines of new app code, where a depth-check middleware had been the leading idea. A symptom recorded by a tester is evidence; the cause written next to it is a guess until someone measures.
- **Three crashes, one cause.** Deep nesting, `NaN` and a lone surrogate looked like three bugs in three layers (parser, JSON writer, text encoding). All three were the same act: repeating untrusted input in an answer. Fixing the shared cause closed them together; three separate patches would have left the cause in place for a fourth.
- **A test that was never red is a different kind of test.** The S37 tests passed the first time they ran, because the fix already existed. They are regression tests: their proof is the mutation check (remove the S36 handler, four cases fail), not a red-then-green history. Saying which kind a test is keeps the record honest.
- **Keep machine limits out of tests.** The first version sent 5,000 nested levels. That passes on a 16 MB thread stack; on a 1 MB stack the parser may give up earlier and answer 400 where the test expects 422. 2,000 levels proves the same point (the crash began at 1,000) and stays far from any stack limit. Pick the smallest input that shows the fault, not the one from the bug report.
- **Adding a parameter changes what every existing caller passes.** `addEventListener('input', applyFilters)` was fine while `applyFilters` took no argument. With `applyFilters(enter = false)` the same line hands it an Event object, which counts as true. Nothing fails loudly; rows would just have re-animated on every keystroke. When a callback gains a parameter, look at every place that passes the function itself and not a call.
- **State that lives on throwaway elements cannot go stale.** The entrance class sits on the rows, which the next render replaces. A class on the table body would have needed removing at the right moment, and a missed case would replay the animation for ever after. Putting short-lived state on short-lived things removes the clean-up, and with it the bug.
- **Give a temporary state one door out.** The skeleton had four ways to end (rows, empty, no match, error). Clearing it in each branch means four chances to forget. Routing every write of real content through `setRows()`, which also drops `aria-busy`, turns "did every branch clean up" into "is there any other writer", and that second question can be counted by a test.
- **A loading state is new state for every other handler.** Nobody listed "typing in the search box during the first load", yet that handler writes the same table body and would have replaced the placeholders with "No matching opportunities". When a new state is added to shared UI, list every function that writes there and decide what each does during it.
- **A doubt is worth a test case even when it turns out wrong.** I expected the surrogate as a key name to be a 500 (key names come back in `loc`). The agent was told to reproduce before asserting and found a clean 422: Pydantic refuses a key that is not valid text before it treats it as an unknown field. The case stayed in the test anyway. It cost one line, and it now guards the day someone changes how `loc` is built (S36b).
- **Mutate a copy when someone else is running the suite.** The S37b mutation removes a line from `app/main.py`. Done in place, the frontend agent's suite runs would have failed for reasons it could not see. A copy of the repo under `.venv/tmp/mut/` costs a second and keeps two workers out of each other's way.
- **A new limit changes what old tests mean.** Three tests sent bodies above 64 KB to prove other things (no echo, parser depth, ignored bodies). With the limit in place each had to be asked again: is your point still reachable? One kept its point with a smaller body, one now proves the limit, and one can only be reached by raising the limit inside the test, and says so. The tempting shortcut, a large limit for the whole suite, would have kept every test green and made the suite describe an app that does not exist.
- **Order of layers is a decision about answers.** The size check could sit in three places. Outermost, a foreign site learns the size limit and the dashboard cannot read its own 413 (no CORS headers). Innermost, both come out right, and nothing is lost because the outer layers never touch the body. When layers do not read the same things, order them by which answer each caller should see.
- **To prove something was not done, watch the thing itself.** "The body is not read" cannot be seen in a status code. The test hands the app a `receive` function that notes each call. The mutation that moves the check after the read fails only that test: without it, the most important property of the item would have had no guard.
- **Do not turn outside text into a number just to compare it.** `int()` on a 5,000-digit `Content-Length` raises in Python. Comparing length and digits as text judges any run of digits and cannot fail.
- **Say what a defence does not cover, next to the defence.** S16a believes the client's own number. Written down as "done: body size limit", a reader would assume chunked bodies are limited too. The item's last result line and the open S16b say otherwise.
- **Ask the question whose "don't know" is the safe answer.** `matchMedia('(prefers-reduced-motion: reduce)')` answers no in a browser that does not know the feature, and the page would animate. Asking for `no-preference` gives the same no, and the page stays still. Same information, opposite failure.
- **One source for a design number.** The count-up reads its 400 ms and its curve from the CSS tokens. A copy in the script would have been three lines shorter and wrong the first time someone tuned the CSS.
- **A frame is not a clock.** Animation frames stop in a hidden tab. Anything that must end (a number reaching its value, a class being removed) needs a second way to end that does not depend on being seen.
- **A number from the client is a claim, not a fact.** S16a refused what a client admitted to. S16b stopped believing the rest: a declared length can only make the refusal earlier, never the acceptance. Whenever a caller describes its own request (a size, a type, a count), use the description to say no sooner, and measure before saying yes.
- **Know what the framework does with your error before you raise it.** The stop signal raised into FastAPI's body reader comes out as FastAPI's own 400, because the reader catches everything. We knew that answer from S37, so the brief named it and the agent designed for it: drop whatever the app answers after the stop, send the 413 from the layer. Raising an error is half a design; the other half is who catches it.
- **Replace, don't add, when a rule grows.** S16b could have been a second layer next to S16a's function: two checks, two sentences to keep equal, two positions to reason about. Moving the old check into the new class kept one rule. The old tests passing unchanged was the evidence that the move changed nothing.
- **Read the page before briefing the work.** Q26 listed four things. Two were already true, one belonged to another item, one had to be built. Five minutes of reading turned a vague item into one clear job and two checklist entries, and kept the agent from rebuilding what existed.
- **True by accident is not the same as protected.** The toast already entered and left on the right curves, as a side effect of Q22. No test said so. The pin added in Q26 was green the first time, and is still worth having: it is what stops the next refactor from undoing it quietly.
- **Name a new kind of number.** The tick's 1.6 s is not a duration of change like the other tokens; it is how long a state stays. Borrowing an existing token times four would have hidden that. A new token, `--motion-hold`, says what it is, and the toast's hold time now has somewhere to go.
- **Clear the old timer before starting the new state.** Anything that sets a timer to undo itself must cancel the previous one first, or a quick repeat is undone early by its predecessor. It is one line, and the kind of bug that only shows when a user clicks twice.
- **You can test a server's behaviour without a server.** "What does uvicorn do with the rest of a refused body" sounds like it needs a running server and a client. Its HTTP classes are plain objects that are given a connection; given a stand-in that records writes and closes, they show the same behaviour with no socket. The rule "no server in tests" did not block the question, it only decided the method.
- **Reading source gives a hypothesis; running it gives the surprise.** The reading said "the rest of the body is drained". The run added what nobody had read: during the drain the connection has no idle timer. That second fact is what made the fix worth doing.
- **"Change nothing" must be an allowed result.** S16d was briefed as: establish the facts, add the header only if they say it helps, otherwise report and stop. An item that can only end in a code change invites a change whether or not it is right.
- **One place for an answer makes the next change one line.** Because S16b left a single spot that builds the 413, closing the connection was one argument, and both ways of being too large got it together.
- **A rule that names nothing covers what does not exist yet.** The focus rule has no selector in front of `:focus-visible`. A list of today's controls would have needed someone to remember it on every later change, and rows made by the script could not have been listed at all.
- **When you cannot control the order, do not depend on it.** Tailwind's CDN build adds its stylesheet after ours. Whether our outline or its reset wins a tie depends on that order. `!important` plus a test that bans outline removal takes the order out of the question.
- **Choose a default that fails safe, then add the better case.** The blue ring is right for light surfaces and merely sufficient on dark ones; the white ring for dark surfaces is the improvement on top. A dark area that forgets the override is still usable.
- **Compute what can be computed.** "Enough contrast" was turned into a formula in a test, fed with the colours from the page. A look in a browser is still needed (Q15), but a colour change that breaks the ratio now fails without anyone looking.
- **Order split items by what they unblock for the user.** Q27's three parts were press feedback, tidier transitions and a focus ring. Only the last decides whether someone on a keyboard can use the page, so it went first.
- **Bytes and time are two limits.** A size limit says nothing about how long the bytes may take. One byte a minute passes any size check for weeks. Whenever a resource is held while input arrives, ask both questions: how much, and for how long.
- **Time the whole, not the step.** A timeout per read looks like a time limit and is not one: each small step resets it. The deadline is set once, and every read gets only what is left. The test that tells the two apart sends pieces that are each on time and together too late.
- **Make the clock a thing the test controls.** The deadline reads the event loop's clock, and the test loop's clock jumps to the next timer. So a 30 second rule is tested in milliseconds, the test can assert the exact second, and a broken deadline cannot hang the suite. If code asks the system for the time directly, its tests either sleep or lie.
- **Stopping the answer is not stopping the work.** A 408 with the read still waiting in the background would have looked fixed. The tests also assert that the waiting read was cancelled and that no task is left. When something is ended early, check what it was holding.
- **Know where the app's reach ends.** The app cannot time what happens before it is called: slow headers, a silent connection. Writing that down as its own item (S16g, advice for the run command and a proxy) is better than a middleware that pretends to cover it.
- **A rule with no weight is a default, not an override.** `:where(...)` lets the page say "buttons ease their press like this unless they say otherwise" without fighting any class. It also means the rule does nothing where an element already has its own list, which the next item (Q27c) has to remember.
- **Hover is a capability, not a given.** On touch screens `:hover` sticks after a tap. Effects that only make sense under a moving pointer belong behind `(hover: hover)`.
- **Write a rule of thumb down as one.** "Links with a `px-` class are buttons" is not true in general; it is true of this page. The comment next to the rule says so, and the next person knows what to check when a button-like link does not press.
- **Write a rule as a table when the inputs are few and the mistakes are costly.** "Close when a body is unread" hides seven cases. As a table (headers present or not, length zero, positive, not a number, read or unread), each row needs its own reason, and each row became a test. The row that looked like a detail (`Content-Length: 0`) is the one that keeps the dashboard's syncs from reconnecting.
- **Decide the tie-breaker before the cases.** "When unsure, close" was in the brief. It turned three arguments (small unread body, empty length, both headers) into one line each. A stated default for doubt is worth more than a clever rule for each doubt.
- **Name the cost of a safe default.** Closing on a small unread body makes an honest but sloppy client reconnect. That is written next to the rule. A defence whose cost is hidden gets removed later by someone who meets the cost without the reason.
- **Inventory before replacing.** The seven Tailwind classes were not swapped one for one. Listing what each element actually changes showed five properties in use, where the utility declared a dozen. The replacement names the five.
- **Equal by coincidence is a bug waiting for a change.** Tailwind's 150 ms and curve matched the tokens exactly, so nothing looked wrong and nothing would have, until someone tuned a token. Two sources that agree today are still two sources.
- **Change a pin in the open.** The Q27b pin allowed colour, opacity and transform; Q27c needed `border-color`. The agent edited the pin and said so in its report. A pin that is widened quietly stops meaning anything; one that is widened with a stated reason records a decision.
- **A good default deletes special cases.** Once every link and button had the default, `.nav-item`'s own transition line said nothing new and went away. If a general rule does not let you remove at least one particular rule, check whether it is general.
- **Check a sync commit by its file list, not by its message.** `4f036ca` says only "Sync LeadSense updates from leadsense-try". `git diff --stat 8757fbe HEAD` names eight files, and the session 6 journal entries name the same eight. That comparison takes one command and answers two questions at once: did all the described work arrive, and did anything arrive that nobody described. It mattered more this time than before, because the code in this commit was written by two agents and only reported to the session that wrote the docs.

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
- The dashboard has no JS test runner. `tests/test_dashboard.py` checks the page as text. To check behaviour, run the page's last `<script>` block in Node's `vm` with stub `document`, `window` and `fetch` (scratch file under `.venv/tmp/dash/`, as done for S24 with `run_s24.js`); nothing is installed for this, and Node itself is the only thing used from outside the repo.
- Q24's Node check is `.venv/tmp/dash/run_q24.js` (21 checks; run with `node .venv/tmp/dash/run_q24.js`). Its stub `fetch` hands out answers that the script resolves by hand, so "before the first answer" and races between two loads can be looked at step by step. `.venv/` is not in Git, so the script is lost with the folder; Q10 holds the question of a kept dashboard check.
- Q25's Node check is `.venv/tmp/dash/run_q25.js` (37 checks): stub clock, frames and timers are moved by hand, so a count can be looked at frame by frame, and a hidden tab is a run where no frame ever comes.
- To prove that a request body is not read, call the app as an ASGI function with your own `receive` (see `test_oversized_body_is_never_read`); the test client always supplies the body.
- For a body that arrives in pieces (chunked, or with a wrong declared length) use the helper `call_app(pieces(size), headers)` in `tests/test_security.py`: it feeds one piece per `receive` and reports the status, the headers, how many pieces were asked for and any error that escaped.
- To find out what the server itself does (not the app), drive uvicorn's protocol classes in-process with a stand-in connection, as the S16d probe did (`.venv/tmp/s16d/test_probe_s16d.py`). It stays a probe: the suite tests our header, not uvicorn.
- To test anything with a time limit, give `call_app` the argument `waits=[...]`: the seconds before each piece of the body is handed over (`None` = never). The request then runs on a loop whose clock jumps to the next timer; the result has `.clock` (the second at which it ended), `.cancelled` and `.left` (tasks left behind). No test sleeps.
- A new setting still needs its three places: a pinned line at the top of `tests/conftest.py`, a default-and-floor test through `defaults`, a row in the README table (`BODY_TIMEOUT_SECONDS` is the latest example).
- To assert a response header appears exactly once, use `call_app(...).connection` (every `Connection` value of the answer); `.headers` is a dict and would hide a doubled header.
- Q26's Node check is `.venv/tmp/dash/run_q26.js` (36 checks). All three dashboard checks run with `for f in q24 q25 q26; do node .venv/tmp/dash/run_$f.js | tail -1; done`.
- A test that needs a larger body limit raises it for itself with `monkeypatch.setattr(settings, "MAX_BODY_BYTES", ...)` and says why; `conftest.py` keeps the real default.
- A probe script (anything run with `.venv/bin/python some_probe.py`) is not protected by the `no_network` fixture. Patch `app.services.github.aiohttp.ClientSession` in it before any call that can reach the sync route or the job, or write the probe as a pytest file.

## 8. How to run things

```bash
export TMPDIR="$PWD/.venv/tmp" PIP_CONFIG_FILE=/dev/null PIP_NO_CACHE_DIR=1
.venv/bin/python -m pip install -r requirements-dev.txt   # app + test dependencies
.venv/bin/python -m pytest                      # 133 tests, offline
.venv/bin/python -m http.server 5500 --bind 127.0.0.1 --directory frontend   # dashboard at http://127.0.0.1:5500
.venv/bin/alembic upgrade head                  # creates ./leadsense.db
.venv/bin/uvicorn app.main:app --reload         # starts the API and the scheduler (calls GitHub)
```

Note: the server calls GitHub every 60 minutes, first after one interval. `SCHEDULER_ENABLED=false` switches that off.

Security scans (these need the network; run them when dependencies change, not in the test suite):

```bash
export TMPDIR="$PWD/.venv/tmp" PIP_CONFIG_FILE=/dev/null PIP_NO_CACHE_DIR=1
python3 -m venv .venv/tmp/scan/venv && .venv/tmp/scan/venv/bin/python -m pip install bandit pip-audit   # scratch venv, not the app's
.venv/tmp/scan/venv/bin/bandit -r app alembic                     # static check of the code; 2026-11-28: no finding
.venv/bin/python -m pip freeze > .venv/tmp/scan/freeze.txt
.venv/tmp/scan/venv/bin/pip-audit -r .venv/tmp/scan/freeze.txt --no-deps --disable-pip --cache-dir .venv/tmp/scan/pip-audit-cache
```

The scanners live in their own venv so that the app's venv stays equal to `requirements-dev.txt`. `--cache-dir` keeps `pip-audit` from writing into the home folder.

Documentation lookup without any sign-in (Context7's public MCP endpoint, called over HTTPS; needs the network):

```bash
.venv/bin/python .venv/tmp/mcp/call.py https://mcp.context7.com/mcp --list '{}'
.venv/bin/python .venv/tmp/mcp/call.py https://mcp.context7.com/mcp query-docs '{"libraryId": "/sqlalchemy/alembic", "query": "render_as_batch for SQLite"}' 2000
```

The script lives in `.venv/tmp/` (git-ignored scratch). Put only library names and questions into a query, never code or secrets: the text goes to an outside service.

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
