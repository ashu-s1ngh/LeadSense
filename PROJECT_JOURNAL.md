# LeadSense project journal

Newest entry first. Each entry says what was asked, what was done, what was found, what was decided and why.

---

## 2026-11-27, session 2, eighth pass: check that nothing is left in the background

**Asked:** close or delete any background task or automation.

**Checked:** background tasks and monitors of this chat (none), routines of this chat (none), helper agents (the independent tester, finished, not running), processes started from this folder (only the Ink chat itself), servers on ports 8000 and 5500 (none). Nothing had to be stopped or deleted.

---

## 2026-11-27, session 2, seventh pass: final test run

**Asked:** run the tests one last time.

**Result:** `.venv/bin/python -m pytest` with `TMPDIR` inside the repo: 62 passed in 0.13 s, no warnings (52 in `tests/test_security.py`, 10 in `tests/test_smoke.py`). Nine files are modified and uncommitted: the three docs, `app/db/session.py`, `app/schemas/lead.py`, `app/services/github.py`, `tests/conftest.py`, `tests/test_security.py`, `tests/test_smoke.py`. Nothing is running.

---

## 2026-11-27, session 2, sixth pass: findings checked into the checklist item by item; open promises checked

**Asked:** add the findings to the TODO list, and carry out any promise made.

**Findings in the checklist**
- The fifth pass had already added the table of all 12 findings, the new item S37 and five sub-points. This pass checked the opposite direction: for each finding and each of its sub-points, is the detail written inside the item itself, so that someone who opens only that item sees it?
- Nine items were missing a detail and got a line tagged **Second tester**: S7 (sizes measured; a manual lead can claim source `GitHub` with `https://github.com@evil.example/a`, with an added step and test), S15 (an item that is not an object), S4 (the answer size is not capped, with an added step and test), S9 (2.2 MB list answer), B1 (still true with 62 tests), B2 (job and manual sync racing, with an added test), B6, Q6, B11.
- No new item was needed. Counts stay 14 done, 64 open.
- Lesson repeated from the first tester's merge: a table that says "finding 7 → S7, S16, S9" is not the same as the items saying it. The table is the index; the items must hold the facts.

**Promises**
- Went back through every reply of this session. One promise was made, when the tester was started: re-run each finding and record the confirmed ones in the three docs, fixing nothing. That was done in the fifth pass and completed here.
- The "Next steps" and "Left for later turns" sections named the checklist order (B1 with B2, then S8, then S7). They were not commitments to start unasked, so nothing was started.
- Result: no promise is open.

**State**
- Only `TODO_CHECKLIST.md` and this journal changed. No code or test change, 62 tests pass. Nothing committed, nothing running.

---

## 2026-11-27, session 2, fifth pass: second independent test, findings re-run and recorded

**Asked:** run a separate agent that knows nothing about the project, have it check for bugs and security vulnerabilities, and record the findings.

**How it was run**
- One fresh general-purpose agent, in the background. Its brief: test only, fix nothing, edit no tracked file; do not open the three docs or `.ink/`; stay inside the repo root; fully offline with HTTP mocked; no server left running; scratch files in `.venv/tmp/tester/`; every finding reproduced by running code or marked "by reading only"; about 40 tool calls or 12 findings; a report under 700 words ordered by severity.
- Why no docs: a tester who has read the checklist looks where the checklist points. One who has not shows what a newcomer or an attacker finds first, and whether the open items are the real ones.

**What came back**
- 12 findings: 2 high, 6 medium, 4 low. It left no files behind (`git status` unchanged, suite still 62 passed).

**Re-run before recording (my own probe, `.venv/tmp/test_probe_tester2.py`)**
- All 12 confirmed. Numbers seen: sync on a new issue raises `TypeError` and stores 0 rows; a batch with one malformed item stores 0 of 3 and the route answers 502; a repeated URL in a batch raises `IntegrityError` in the job; a 1 MB invalid URL returns a 422 of 1,000,142 bytes; 40 syncs made 40 GitHub calls; `ClientSession` gets no arguments at all; two leads created 1.1 s apart have the same `created_at` and come back oldest first.
- One correction. The report said a title of "100,000 nested `[`" gives `RecursionError`. With unclosed brackets I got a normal 422. With closed brackets it is confirmed, and already at 5,000 levels (a 10 KB body); 500 levels is fine. The finding stands, the trigger is now written down exactly.

**What was new, and where it went**
- New item **S37**: JSON bodies that give a 500 instead of a 4xx (deep nesting; `NaN`/`Infinity`, where the crash happens while building the 422 because the answer repeats the input; lone surrogate, which S7 already listed).
- Sub-points on existing items: B4 (upper case and `:443` are the same stored URL), S36 (the 422 is as large as the request), S11 (40 calls measured), S10 (307 built from the `Host` header; `Sec-Fetch-Site`), S35 (`?` and `\.evil.example` accepted).
- Everything else was already an open item: B1, B2, S15, B3, S7, S16, S9, S4, B6, Q6, S24, S17, B11, B9. A table at the end of `TODO_CHECKLIST.md` maps all 12 findings.

**What this says about the project**
- The order of work holds. The tester's two "high" findings are B1 with B2 (next in order) and S15.
- Fixed things stayed fixed: S34 was not found again, and the tester listed S3 (keyword check) and S14 (foreign-origin write block) as clean.
- 12 of 12 findings map to open items, and only one needed a new item. The checklist is close to complete for what a careful outsider can reach in one pass.

**Decided**
- No fix in this turn: the request was to test and record. S37 is placed in tier 2 after S7; the top of the order is unchanged.
- The no-`Origin` write with `Sec-Fetch-Site: cross-site` is recorded as optional hardening, not as a hole: browsers always send `Origin` on a cross-site `POST`, so a request without it is not from a web page. Real protection for non-browser callers is the API key (S12, on hold by the owner).

**State**
- No code or test change. 62 tests pass. Counts: 14 done, 64 open (30 security). Nothing committed. The agent has finished; no background task or server is running.

---

## 2026-11-27, session 2, fourth pass: S34 with B7 (one long URL no longer breaks the lead list)

**Asked:** continue with the next step and keep the docs updated. The next step in the checklist order was S34, done together with B7 because S34's first step is B7.

**The bug, in one line**
- `POST /leads/` with `https://github.com/acme/` + 400 × `é` answered 500 but saved the row; after that every `GET /leads/` answered 500 until the row was deleted by hand.

**Why it happened**
1. `HttpUrl` checks the length of the text as typed (424 characters, under its limit of 2,083).
2. On the way to the database the URL is turned into text with `str(url)`, which percent-encodes each `é` as `%C3%A9`: six characters for one. The stored text is over 2,400 characters. SQLite does not enforce `String(255)`, so it is stored.
3. `LeadResponse` inherited from `LeadCreate`, so every answer validated the stored text as an `HttpUrl` again. Now it is over the limit, FastAPI raises `ResponseValidationError`, and the whole list fails for one row.

**Done (tests first)**
1. Wrote four tests in `tests/test_security.py` and ran them against the old code: 4 failed, 57 passed. Three failed with `ResponseValidationError` (the crash itself), one with `200 == 422` (the 256-character URL was accepted).
2. `app/schemas/lead.py`: `URL_MAX_LENGTH = 255` (the column size) and a `url_fits_the_column` validator on `LeadCreate` that measures `len(str(url))`, the encoded text that will be stored. It raises `PydanticCustomError("url_too_long", ...)`, so the 422 has a stable error type.
3. Same file: `LeadResponse` is now a standalone model with `url: str` and `model_config = ConfigDict(from_attributes=True)` (this is B7: the old `class Config: from_attribute = True` was misspelled and in the Pydantic v1 style).
4. `app/services/github.py`: the list comprehension became a loop; an item that raises `ValidationError` is skipped and counted, and one warning line gives the count only.
5. Suite: 62 passed, 0 warnings (the deprecation warning seen since the start is gone).

**Debugging notes**
- My first version of the B7 test failed after the fix, with a `ValidationError` for `LeadResponse`. Cause: the test built a `Lead` in memory without `tech_stack`, and SQLAlchemy only fills column defaults when a row is flushed, so the attribute was `None`. The model was right and the test was wrong; the test now passes `tech_stack=[]` and is its own test, `test_lead_response_reads_a_row_without_fastapi`.
- Failing tests here must not be printed in full: the traceback repeats the 2,400-character URL many times. `--tb=line` or `--tb=no` with `cut -c` keeps the output readable.

**Mutation checks (each seen red, then restored; originals kept in `.venv/tmp/mut/`)**
| Defence switched off | Tests that failed |
|---|---|
| Length check (`if False:`) | 3: refused-and-not-stored, limit 256, job skips |
| `HttpUrl` back on `LeadResponse.url` | 2: stored rows listed, row read without FastAPI |
| Provider catches nothing | 1: job skips |
| `from_attributes` removed | 1: row read without FastAPI |
| Skipped item written to the log | 1: job skips (`"acme" not in caplog.text`) |

**Probes (not part of the suite; `.venv/tmp/test_probe_s34.py`)**
- The 422 body has the keys `ctx, input, loc, msg, type`. `input` sends the caller's 424 characters back. For a bad `keyword`, `msg` and `ctx.pattern` both show the server's pattern. New open item S36.
- `POST /leads/sync` with one good and one over-long item still raises `TypeError` (the `score=` argument). That is B1, unchanged and next in order.

**Decided, with trade-offs**
- Limit 255, not 2,083: the column is `String(255)`. SQLite ignores it, another database would not. Cost: a rare real URL longer than 255 characters is refused; for GitHub issue links that does not happen.
- Measure after encoding: the rule is about what is stored, so it is applied to what is stored.
- `LeadResponse` repeats five field names instead of inheriting them. Cost: two places to edit when a field is added. Gain: tightening input rules (S7 is next in that line) can never make old rows unreadable.
- Skip and count, not fail the batch: one bad issue from a stranger should cost one lead, not the sync. Only `ValidationError` is caught now; missing or `null` fields are S15 and will extend the same loop.
- The log line holds a number only. The rejected value is outside text and may be long or crafted.
- `PydanticCustomError` instead of `ValueError`: a `ValueError` puts the exception object into the error's `ctx`; the custom error gives a fixed type and message.

**Security review of the change**
- Closes a one-request denial of service on the list endpoint, reachable through the API and through a GitHub issue.
- The response model is now more lenient (`url: str`). The dashboard already checks nothing about the scheme of a stored URL; that risk is S24 (link scheme check) and is unchanged by this, because input still requires `http`/`https`.
- No new setting, route or dependency (`pydantic_core` is already installed with Pydantic).

**State**
- Changed: `app/schemas/lead.py`, `app/services/github.py`, `tests/test_security.py`, the three docs. 62 tests pass. Counts: 14 done, 63 open. Nothing committed, nothing left running.

---

## 2026-11-27, session 2, third pass: "what's next?" answered, no work started

**Asked:** what comes next.

**Answer given:** the checklist order: S34 with B7, then B1 with B2, then S8. No promise is open from earlier replies; the two items listed as "left for later turns" are waiting for the owner to pick one.

**State:** no code, test or checklist change. 56 tests pass. Nothing committed, nothing running.

---

## 2026-11-27, session 2, second pass: 1.3 (test sessions built like real ones)

**Asked:** "go ahead" after a three-item next-steps list. Under the one-small-step rule only the first item, 1.3, was done.

**Problem**
- The app builds database sessions with `autocommit=False, autoflush=False, expire_on_commit=False`. The `session_factory` fixture built its own with `async_sessionmaker(engine, expire_on_commit=False)`, so tests ran with SQLAlchemy's default `autoflush=True`.
- Why it matters: with autoflush on, every `SELECT` first writes pending rows to the database. In the sync loop that means the second copy of a repeated URL is found by the "does it exist" query and skipped. With autoflush off (the real setting) both copies stay pending and the commit fails on the unique index. Tests would pass on a path that fails for real.

**Done (test first)**
1. Wrote `test_test_sessions_are_built_like_real_ones` in `tests/test_smoke.py`. It compares the options of the fixture's factory, of `AsyncSessionLocal`, and the shared dict, with `bind` set aside (the engine is the one thing that must differ).
2. Added `SESSION_OPTIONS` to `app/db/session.py` and built `AsyncSessionLocal` from it. Ran the suite with the fixture still unchanged: 1 failed, 55 passed, the diff named `autoflush: True != False` and the missing `autocommit`. This is the mutation check, done before the fix.
3. Changed the fixture to `async_sessionmaker(bind=engine, **SESSION_OPTIONS)`. 56 passed, 1 warning (B7, unchanged).

**Debugging notes**
- `async_sessionmaker` keeps `class_` as its own attribute, not inside `.kw`, so the test compares `{**factory.kw, "bind": None, "class_": factory.class_}`. Comparing `.kw` alone would not notice a wrong session class.
- The first red run was an `ImportError` at collection (the name did not exist yet). That proves nothing about the fixture, so the name was added first and the test run again to get a red on the comparison itself.

**Probe (not part of the suite)**
- A batch `[issue 1, issue 2, issue 2]` through the scheduled job: with the new fixture `IntegrityError`, 0 rows; with the old fixture line no error, 2 rows. So the harness now shows the real behaviour that B2 has to fix. Probe kept at `.venv/tmp/test_probe_batch.py`.

**Decided, with trade-offs**
- The shared dict lives in the app (`app/db/session.py`), not in the tests: the app is the source of truth and the tests follow it. Cost: one more public name in that module.
- `class_=AsyncSession` is inside the dict, so a future custom session class reaches the tests too.
- No test for the repeated-URL batch was added now. It would be red until B2 and a red suite blocks every other item; it is written down in B2 instead.

**Security review of the change**
- No new input, route, setting or dependency. The effect is on the tests only: they are stricter, which is the safe direction.

**State**
- Changed: `app/db/session.py`, `tests/conftest.py`, `tests/test_smoke.py`, the three docs. 56 tests pass. Counts: 12 done, 64 open. Nothing committed, nothing left running.

---

## 2026-11-27, session 2 (checkout `leadsense-next`): setup and read-only survey

**Asked:** record the four standing rules again (offline mocked tests with `.venv` and `TMPDIR` inside the repo and short replies; the three docs kept current; one small scoped step per turn; next steps in their own closing section). Then build `.venv`, install the dependencies with `pytest`, read the three docs, inspect the code, and change no source code.

**Done**
- Dependency files: `requirements.txt` (UTF-16 LE, 70 pinned packages, read with `iconv -f UTF-16 -t UTF-8`) and `requirements-dev.txt` (`-r requirements.txt`, `pytest==9.2.0`, `httpx2==2.16.2`). There is no `pyproject.toml`, `setup.py` or `setup.cfg`.
- `.venv` created with `python3 -m venv .venv` (Python 3.15.2) and `pip install -r requirements-dev.txt`, with `TMPDIR=$PWD/.venv/tmp`, `PIP_CONFIG_FILE=/dev/null` and `PIP_NO_CACHE_DIR=1` so pip reads and writes nothing outside the repo. Log: `.venv/tmp/pip-install.log`. The install ran in the background because several packages compile from source on 3.15.
- Full suite: 55 passed in 0.11 s, 1 warning (the class-based `Config` in `LeadResponse`, already item B7).
- Docs against code: this checkout is commit `016a7c1`, clean tree. The code is the committed state the docs describe: `app/db/session.py` still builds the session inline (1.3 open), `LeadResponse` still inherits `HttpUrl` from `LeadCreate` (S34 and B7 open), `/leads/sync` still passes `score=` to `Lead` and has its own save loop (B1 and B2 open), `temp.py` is still there (S8 open). Counts are unchanged: 11 done, 65 open.

**Found**
- The head commit `016a7c1` changes only `.gitignore`: it removes the `.ink/` line. The folder `.ink/worktrees.noindex/` (five Ink worktrees) is still hidden from `git status`, but only by this clone's private `.git/info/exclude`. A fresh clone would show it as untracked. Added as a sub-point of B11; `.gitignore` was not touched in this turn.

**Decided**
- Order of work stays as written in the checklist: 1.3 first (so the test database behaves like the real one), then S34 with B7 (critical), then B1 with B2. Reason: 1.3 is a small harness change that makes the later tests honest; S34 is the only critical open security item.

**State**
- No source code changed. Docs edited (this entry, the checklist header and B11, one lesson in the walkthrough), nothing committed. Nothing left running.

---

## 2026-11-27, session 1, ninth pass: open promises checked, none found

**Asked:** carry out any promise that is still open; otherwise make no further recommendations or promises.

**Check**
- Went back through every reply of this session. One promise was made: when the independent tester was started, to check its findings, report them and add them to the checklist. That was done in the seventh and eighth passes.
- The "Next steps" lines in other replies named the checklist order. They were not commitments to do the work unasked.
- Result: no promise is open, so no work was started.

**Owner instruction recorded**
- From now on replies carry no recommendations and no "next steps" unless a real promise was made. The order of work stays in `TODO_CHECKLIST.md`, where the owner can pick from it.

**State**
- No code or checklist change. 55 tests pass. Nothing committed. Nothing running.

---

## 2026-11-27, session 1, eighth pass: completeness check of the tester's findings, and clean-up of background work

**Asked:** are all findings in the checklist? And nothing may keep running in the background: close or delete any background task or automation.

**Completeness check**
- Went through the tester's 25 findings and every sub-point against `TODO_CHECKLIST.md`. Most were there after the seventh pass. Eight details were missing or too thin and were added:

| Detail from the report | Where it went |
|---|---|
| `/health` says healthy on a database without tables | B9: the check must query the `leads` table, because a bare `SELECT 1` would still pass |
| An unhandled 500 has no CORS header, so the dashboard sees a network failure | S18 |
| No GitHub API-version header; the default timeout is 300 s | S4 |
| `http://a.example\` accepted as an origin | S35: allow only letters, digits, dots, hyphens in the host |
| Upper-case variant of a URL and 20 parallel posts both give 500 | B4: only catching the database error fixes the parallel case |
| "Added" toast when the reload fails; search box hidden on small screens | Q10 |
| `HEAD /leads/` answers 405 | B11 (was left out on purpose in the seventh pass; now listed as low priority, so the list is complete) |
| The tester's "could not test" list | new Q15: real browser, fresh install, one real GitHub call, scheduler on, non-SQLite database |

- Added a table at the end of the checklist that maps each of the 25 findings to its item, so the answer to "is everything in?" can be checked by anyone. A script confirmed that every item ID named in the table exists.
- Counts: 11 done, 65 open.
- Lesson from this: "merged the findings" was true for the headline of each finding but not for every sub-point. A mapping table would have shown the gaps at once.

**Background work**
- This conversation: no background shell tasks, no monitors, no routines (all three lists are empty). The tester agent has status "completed"; it is not running.
- Processes: nothing from this project is running. Ports 8000, 8765 and 5500 are closed. No database file was left in the repo.
- A process list showed Python and pytest processes on this machine. Their working folders belong to other projects (other Ink sessions), not to this repo, so they were left alone. To tell whose they were, their working-folder paths were read from the process table; no file outside this repo was opened.
- Scratch clean-up inside `.venv/tmp`: removed `conftest.bak` and `mut.bak` (left from mutation checks). Kept on purpose: `probe.py`, `probe2.py` and `fresh-eyes/` (reproduction scripts named in this journal), `install.log`, pytest's cache and temp folders.

**State at end of pass**
- No code changed. 55 tests pass. Nothing committed. Nothing running.

---

## 2026-11-27, session 1, seventh pass: independent test by a separate agent

**Asked:** run a separate agent that knows nothing about the project, have it test the project and find bugs.

**How it was set up**
- One general-purpose agent, started with a written brief only. It was told not to read `TODO_CHECKLIST.md`, `PROJECT_JOURNAL.md` or `PROJECT_WALKTHROUGH_AND_LESSONS.md`, so its findings would not be shaped by ours. It could read the code, the README and the tests.
- Its rules were the owner's rules: stay inside the repo, no real network (GitHub faked), temporary files under `.venv/tmp/fresh-eyes/` only, existing `.venv`, no changes to project files, no fixes. It could start the real server only on `127.0.0.1` with `SCHEDULER_ENABLED=false` and a database inside `.venv/tmp`.
- It was asked for evidence: a reproduction and the real output for each finding, and a clear split between "ran it" and "read it".
- Trade-off of hiding our notes: it spent time re-finding known bugs. That was wanted, as a check that the checklist is right and nothing was mis-rated.

**What it did**
- Ran the suite (55 passed), wrote its own harness modelled on `tests/conftest.py`, ran the app in-process and as a real server on `127.0.0.1:8765`, ran the Alembic migrations on a fresh file, and ran the dashboard's script in Node with a stubbed page.
- It reported 25 findings. Its verdict: the security work held up under attack, but the product is not reliable, because the main feature (the sync button) is broken and the green test suite does not show it.

**Checking its report**
- Its report is a claim, not a fact, so the new findings were re-run here before they went into the checklist (throwaway script in `.venv/tmp/verify/`, deleted afterwards). All of them reproduced:

| Finding | Re-run result | Checklist |
|---|---|---|
| Long non-ASCII URL: `POST` 500, row saved, `GET /leads/` 500 from then on; same through the scheduled job | reproduced both ways | new S34 (critical) |
| Repeated URL in one GitHub batch: real session settings raise `IntegrityError`, the test fixture saves quietly | reproduced: `autoflush=False` fails, `autoflush=True` passes | new 1.3, B2 |
| Lone surrogate in a JSON title gives 500 | reproduced | S7 |
| `GET /leads` with `Host: evil.example` redirects to `http://evil.example/leads/` | reproduced (307) | S10 |
| `CORS_ORIGINS` accepts `:99999`, `:abc`, `http://.`, `:80` | reproduced | new S35 |
| `SYNC_INTERVAL_MINUTES=999999999999` crashes start-up with `OverflowError` | reproduced | new B12 |
| `%` in `Database_URL` breaks Alembic | reproduced | new B13 |
| "Top stack" card reads tags from the object prototype | confirmed in the code (`const stacks = {}`) | new Q12 |
| Chart is a fixed list of 16 points; status badges are static text | confirmed in the code | new Q13 |
| Dashboard says "/ 10" and offers "Score 7+" | confirmed in the code (lines 146, 171) | B5 |

- Findings that matched items already on the list (and so confirm them): sync 500 (B1), frozen `created_at` (B3), duplicate URL 500 (B4), no limits or login (S7, S16, S9, S11, S12), bad GitHub items (S15), score sum (B5), `/health` (B9), no host check (S10), config traps (B11), no timeout (S4), CDN script (S13, S23), link scheme (S24), one toast for every failure (Q10), two workers (Q11), README drift (now Q14), `temp.py`, UTF-16 requirements, `from_attribute` typo.
- What it said works: migrations (upgrade, downgrade, `alembic check` clean), create and list on a real server including 60 parallel creates, the scheduled job, the sync error mapping, the keyword allow-list (it also tried tabs, slashes, full-width and Arabic digits), CORS and the Origin check (also trailing-slash and comma-joined origins), and HTML escaping in the dashboard for every payload it tried.

**What this showed about our own work**
- *The harness had a real flaw.* The test session was built with default options, the real one with `autoflush=False`. On the duplicate path the two behave differently, so a test would pass where production fails. This is item 1.3 and is first in the order now: tests on a different configuration prove less than they seem to.
- *A green suite was read as more than it is.* All 55 tests are about the harness and the defences. No test sends a new issue through `POST /leads/sync`, so the suite stayed green with the main feature broken. That was a deliberate order (security first, B1 with its own item), but the tester is right that the README's main promise fails today. B1 with B2 moves up to directly after S34.
- *One critical bug was missed in two audits.* The long-URL case needs three facts together: Pydantic checks the length before encoding, the stored value is the encoded one, and the response model validates again. The second probe even tried a 3,000-character URL (refused) and stopped there.
- *Leftovers.* The tester found `tests/__pycache__/test_zz_probe...pyc`, left from the mutation check in the third pass. Deleted. Git-ignored, but untidy.

**Rule check on the agent**
- `git status --short` after its run is identical to before. No server process is left (`pgrep` is empty). Its scripts and one `server.log` remain in `.venv/tmp/fresh-eyes/`.
- It reported two incidental touches outside the repo, neither read by it: the tool runner stored one oversized output under `~/Library`, and one `lsof` call printed a system warning. Noted here because the rule is strict.

**Checklist changes**
- New: S34, S35, 1.3, 1.4, B12, B13, Q12, Q13, Q14. Extended with the tester's evidence: S7, S10, S15, S21, B1, B2, B3, B5, B11, Q10.
- Counts: 11 done, 64 open. New order at the top: 1.3, S34, then B1 with B2.
- Not adopted: the tester's remark that `HEAD /leads/` returns 405. It is true but nothing uses `HEAD`.

**State at end of pass**
- No code changed in this pass. 55 tests pass. Nothing committed.

---

## 2026-11-27, session 1, sixth pass: S5 (scheduler interval) and S6 (SQL echo off)

**Asked:** "okay go". Next two items in the checklist order.

**What changed**
- `app/core/config.py`: three settings.
  - `SYNC_INTERVAL_MINUTES: int = Field(default=60, ge=5)`.
  - `SCHEDULER_ENABLED: bool = True`.
  - `DB_ECHO: bool = False`.
- `app/main.py`: new function `build_scheduler()`. It adds the sync job only when `SCHEDULER_ENABLED` is true, with the interval from settings, `id='github_sync'`, `max_instances=1` and `coalesce=True`. The lifespan now calls it. The hard-coded `minutes=0.5` and its "change later" comment are gone.
- `app/db/session.py`: `echo=settings.DB_ECHO` instead of `echo=True`.
- `tests/conftest.py`: pins the three new settings before the app is imported.
- `tests/test_security.py`: 4 new tests (7 cases) and a `defaults` fixture that builds `Settings` with no environment values and no `.env`, to check what ships.
- `README.md`: new "Configuration" table; the start-up text now says 60 minutes.

**Decisions and trade-offs**
- *Default 60 minutes.* It is the value the original code comment asked for. GitHub's unauthenticated search limit is about 10 requests a minute, so 60 minutes is far inside it and leaves room for the sync button.
- *A floor of 5 minutes, checked at start-up.* The bug was a test value that shipped. A floor makes that mistake impossible to repeat: `0`, `0.5`, `4` and negative values stop the app with a validation error. Cost: nobody can poll faster than every 5 minutes without changing code; for a personal tool that is the point.
- *First run is one interval after start-up.* APScheduler's interval trigger waits one full interval first. Running at start-up was considered and rejected: with `uvicorn --reload` every saved file restarts the server, which would call GitHub on every save. The dashboard button covers "fetch now".
- *`max_instances=1` and `coalesce=True`.* A slow GitHub answer can no longer overlap the next run, and runs missed while the machine slept collapse into one instead of firing in a burst.
- *`SCHEDULER_ENABLED`.* Lets the API run without any background calls (development, a second worker). It also makes the start-up path testable.
- *`build_scheduler()` as a plain function.* The job settings can be checked without starting an event loop or waiting for time to pass: build, read the job, compare.
- *`DB_ECHO` as a setting, not just `False`.* Echo is useful when debugging a query, so it stays one environment variable away, but is off by default.

**Tests added**

| Test | Cases | Protects |
|---|---|---|
| `test_sync_job_runs_hourly_without_overlap` | 1 | shipped defaults give a 60-minute job with `max_instances=1`, `coalesce=True` |
| `test_sync_interval_has_a_floor` | 4 | `0`, `0.5`, `4`, `-60` are refused |
| `test_scheduler_can_be_switched_off` | 1 | no job is added; the app starts and stops cleanly through the real lifespan |
| `test_sql_echo_is_off` | 1 | default is off and the engine is built with echo off |

- `test_scheduler_can_be_switched_off` is the first test that runs the real lifespan (`with TestClient(app)`). It is safe because no job exists to fire.

**Checks run**
- Full suite: `55 passed, 1 warning` (the known B7 warning).
- Mutation checks, each restored and the suite re-run green:

| Defence switched off | Result |
|---|---|
| interval hard-coded back to 0.5 | 1 test failed |
| `max_instances=3` | 1 failed |
| `coalesce=False` | 1 failed |
| `SCHEDULER_ENABLED` ignored | 1 failed |
| floor removed | 3 failed (`0.5` is still refused, because it is not a whole number) |
| default changed to 1 minute, floor kept | 2 errors: pydantic-settings validates defaults, so `Settings()` itself refuses to build |
| engine built with `echo=True` | 1 failed |
| `DB_ECHO` default `True` | 1 failed |

**Found on the way**
- pydantic-settings validates default values (plain Pydantic models do not). A default below the floor cannot ship; the app would not start.
- `max_instances=1` works per process. Two server workers mean two schedulers and double fetches. Added as Q11.
- Starting the server is now quiet (no GitHub call for 60 minutes, no SQL echo), so a real-browser check of the dashboard on port 5500 no longer costs GitHub quota. Still not done here: no browser was used in this session.

**State at end of pass**
- 55 tests pass. Changed in this pass: `app/core/config.py`, `app/main.py`, `app/db/session.py`, `README.md`, tests, docs. Nothing committed. Next in order: S8, then tier 2 starting with S7.

---

## 2026-11-27, session 1, fifth pass: S2 (no internal error text) and S3 (keyword validation)

**Asked:** "okay go". Next two items in the checklist order.

**What changed**
- `app/services/github.py`
  - New exceptions `ProviderError` and `RateLimitError(ProviderError)`.
  - Status handling: 429, or 403 with `x-ratelimit-remaining: 0` or a `retry-after` header, raises `RateLimitError`; any other non-200 raises `ProviderError`.
  - New `KEYWORD_PATTERN = ^[A-Za-z0-9.][A-Za-z0-9 +.#-]{0,49}$`. `fetch_leads` checks the keyword with `re.fullmatch` before anything else and raises `ValueError`.
- `app/api/leads.py`
  - `keyword` is now `Query("fastapi", pattern=KEYWORD_PATTERN)`: a bad keyword gets 422 before any code runs.
  - `RateLimitError` gives `429 "GitHub rate limit reached. Try again later."`; every other exception gives `502 "Could not fetch leads from GitHub."`. The real error goes to the server log (`logger.exception`).
- `tests/conftest.py`: the fake GitHub now keeps its headers in a `CIMultiDict`, like the real `aiohttp` response, so header names are case-insensitive in tests too.
- `tests/test_security.py`: 5 new tests (24 cases).

**Decisions and trade-offs**
- *502, not 500.* The failure is in a service behind the API, not in the API. 502 says that, and the dashboard can tell "GitHub is down" from "LeadSense is broken". 429 is passed on so a client knows that waiting helps.
- *Catch every exception in the route, not only `ProviderError`.* Network errors from `aiohttp` are not wrapped yet (that is S4). Catching everything guarantees a fixed sentence today. Cost: a programming error inside the provider would also show as 502; the traceback is in the log.
- *When is 403 a rate limit?* GitHub uses 403 both for "forbidden" and for rate limits. Only a 403 with `x-ratelimit-remaining: 0` or `retry-after` is treated as a rate limit, so a real permission problem is not reported as "try again later".
- *Allow-list for the keyword, not escaping.* The keyword sits inside a quoted phrase: `"{keyword}" state:open type:issue`. Escaping quotes depends on GitHub's parser. Allowing only letters, digits, space and `+ . # -` leaves nothing to escape: no quote to end the phrase and no colon to form a qualifier. Cost: keywords with other characters (for example `node/express` or non-English words) are refused; the pattern is one line to widen.
- *First character must be a letter, digit or dot.* That refuses blank keywords without a lookahead. Lookaheads are not available: FastAPI passes `pattern` to Pydantic, whose regex engine (Rust) has no lookaround.
- *Check in two places.* The route check gives a clean 422. The provider check protects every other caller, today the scheduled job and later a keyword list from settings (B10). Both use the same constant, so they cannot drift.
- *`re.fullmatch`, not `re.match`.* In Python `$` also matches just before a trailing newline, so `re.match` would accept `"fastapi\n"`. `fullmatch` does not.
- *Where the pattern lives.* In `app/services/github.py`, because it describes what is safe for GitHub's search syntax. Another provider may need a different rule.

**Tests added**

| Test | Cases | Protects |
|---|---|---|
| `test_sync_hides_internal_errors` | 1 | body is the fixed 502 sentence; the real text is in the log only |
| `test_sync_maps_github_failures_to_fixed_answers` | 5 | 500 and plain 403 give 502; 429 and rate-limit 403 give 429 |
| `test_sync_refuses_unsafe_keywords` | 6 | quote + qualifier, `label:bug`, 51 chars, empty, blanks, newline: 422 and GitHub not called |
| `test_provider_refuses_unsafe_keywords` | 6 | same inputs raise `ValueError` in the provider, no call made |
| `test_sync_accepts_plain_keywords` | 6 | `fastapi`, `c++`, `c#`, `.net`, `aws lambda`, 50 chars pass and reach GitHub unchanged |

**Checks run**
- Full suite: `48 passed, 1 warning` (the known B7 warning).
- Mutation checks, each restored and the suite re-run green:

| Defence switched off | Tests that failed |
|---|---|
| route returns the exception text | 3 |
| route ignores `RateLimitError` | 3 |
| provider never raises `RateLimitError` | 3 |
| route pattern removed | 6 (got 502 from the provider check instead of 422) |
| provider check removed | 6 |
| pattern loosened to "any 1 to 50 characters" | 6 |

**Notes**
- The "route pattern removed" run shows the two layers working: with the route check gone, the provider check still stopped every bad keyword before GitHub was called.
- The scheduled job still prints the provider's error text with `print`. That is the server console, not a client, so it is outside S2; it is listed under B10 and S20.
- The dashboard shows one generic "Sync failed" message for every failure. It works with the new status codes; showing the API's sentence is Q10.

**State at end of pass**
- 48 tests pass. Changed in this pass: `app/services/github.py`, `app/api/leads.py`, tests, docs. Nothing committed. Next in order: S5, then S6.

---

## 2026-11-27, session 1, fourth pass: S1 (CORS allow-list) and S14 (Origin check on writes)

**Asked:** "okay go". The next two items in the checklist order were S1 and S14; S14 is written as "do right after S1". First change to app code.

**What changed**
- `app/core/config.py`: new setting `CORS_ORIGINS`.
  - Default: `http://127.0.0.1:5500`, `http://localhost:5500` (where the dashboard is served) and `http://127.0.0.1:8000`, `http://localhost:8000` (the API's own address, needed once S10 serves the dashboard from the API).
  - In the environment or `.env` it is a comma-separated list. `Annotated[list[str], NoDecode]` stops pydantic-settings from demanding JSON for a list.
  - A validator trims, lower-cases and removes a trailing slash, then refuses anything that is not an exact `http(s)://host[:port]`: `*`, `null`, wildcards in the host, paths, other schemes, user names. A bad value stops the app at start-up with a clear message.
- `app/main.py`:
  - `CORSMiddleware` now uses the list, `allow_credentials=False`, methods `GET` and `POST`, headers `Accept` and `Content-Type`.
  - New middleware `reject_foreign_origin_writes`: for any method other than `GET`, `HEAD`, `OPTIONS`, a request that carries an `Origin` header not on the list gets `403 {"detail": "Origin not allowed"}` before any route code runs.
- `tests/conftest.py`: pins `CORS_ORIGINS=http://127.0.0.1:5500` before the app is imported.
- `tests/test_security.py`: new file, 8 tests (15 cases).
- `README.md`: new dashboard instructions.

**Decisions and trade-offs**
- *Allow-list instead of a pattern.* Starlette also offers `allow_origin_regex`. A plain list is easier to read and cannot be too wide by accident.
- *No credentials.* The API has no cookies or login, so `allow_credentials` was never needed. With it on, Starlette echoes the caller's origin, which is what made `*` dangerous.
- *`file://` no longer works.* A page opened from disk has the origin `null`. Allowing `null` would also allow every sandboxed frame on every website, so it is refused. Cost: the dashboard must now be served on port 5500 (one command, in the README) until S10 serves it from the API. This is a visible change for the owner.
- *Requests without an `Origin` header pass the write check.* Browsers always send `Origin` on cross-site writes; curl, scripts and the scheduled job do not send it. Blocking them would break normal use and add nothing against browsers. Non-browser callers are the job of S12 (API key).
- *No comparison with the `Host` header.* "Origin equals Host" looks like a neat way to accept same-origin requests, but in a DNS-rebinding attack both are the attacker's name and would match. Only the fixed list is trusted.
- *Order of middleware.* The write check is added after CORS, so it is the outer layer and rejects first. Preflight (`OPTIONS`) is left to `CORSMiddleware`, which answers 400 for an unknown origin.
- *Settings are read once at import.* Changing `CORS_ORIGINS` needs a restart. Accepted; it is simple and matches how the engine is built.

**Tests added**

| Test | Cases | Protects |
|---|---|---|
| `test_allowed_origin_can_read` | 1 | listed origin gets the CORS header, and no credentials header |
| `test_unknown_origin_gets_no_cors_headers` | 1 | other sites cannot read answers |
| `test_preflight_allows_only_listed_origins_and_methods` | 1 | preflight: 200 and `GET, POST` for a listed origin, 400 for others |
| `test_cors_setting_refuses_loose_origins` | 6 | `*`, `null`, wildcard host, path, `ftp`, user name |
| `test_cors_setting_reads_a_comma_list` | 1 | parsing, normalising, local-only defaults |
| `test_foreign_origin_cannot_trigger_sync` | 2 | evil origin and `null` get 403, GitHub is never called |
| `test_foreign_origin_cannot_create_a_lead` | 1 | 403 and nothing stored |
| `test_dashboard_and_scripts_can_still_write` | 2 | listed origin and no origin still work |

**Checks run**
- Full suite: `24 passed, 1 warning` (the warning is the known B7 one).
- Mutation checks, each restored afterwards and the suite re-run green:

| Defence switched off | Tests that failed |
|---|---|
| `allow_origins=["*"]` | 3 (allowed read, unknown origin, preflight) |
| `allow_credentials=True` | 1 |
| `allow_methods=["*"]` | 1 |
| validator's exact-origin test | 3 (`null`, path, `ftp`) |
| validator's `*` and `@` test | 2 (wildcard host, user name) |
| write check middleware | 3 |

- `.env` form, tried in a scratch folder under `.venv/tmp`: `CORS_ORIGINS=http://127.0.0.1:3000, http://localhost:3000/` loads as two clean origins; `CORS_ORIGINS=*` stops the import with "CORS_ORIGINS needs exact origins like http://127.0.0.1:5500, got '*'".

**Debugging note**
- The first mutation of the validator (`if False and not exact or ...`) made only 3 of the 6 cases fail. Reason: `and` binds tighter than `or`, so the `*` and `@` checks were still active. A second mutation removed those two checks and the other cases failed. Lesson: check that a mutation really switched off what was meant.

**What is still open after this**
- A hostile page can still send a plain `GET`; it cannot read the answer. With DNS rebinding it could read (S10).
- Anything that is not a browser (no `Origin` header) can still read and write (S12, on hold).
- Not checked in a real browser: the dashboard served on port 5500 against a running API. Starting the server also starts the 30-second GitHub job (S5), so this was left for the owner or for after S5.

**State at end of pass**
- 24 tests pass. Changed: `app/core/config.py`, `app/main.py`, `README.md`, tests, docs. Nothing committed. Next in order: S2, then S3.

---

## 2026-11-27, session 1, third pass: test harness (items 1.1 and 1.2)

**Asked:** "move on". The next item in the checklist order was the test harness, so that is all that was done. App code is unchanged.

**New files**
- `requirements-dev.txt`: `-r requirements.txt`, `pytest==9.2.0`, `httpx2==2.16.2`.
- `pytest.ini`: `testpaths = tests`, `pythonpath = .`, `cache_dir = .venv/tmp/pytest_cache`.
- `tests/conftest.py`: the harness.
- `tests/test_smoke.py`: 9 tests.
- `README.md`: a short "Running the tests" section.

**How the harness works, and why**
- *Order of lines in `conftest.py`.* `TMPDIR`, `PROJECT_NAME` and `Database_URL` are set before `app` is imported, because `Settings()` and the engine are created at import time. `tempfile.tempdir = None` makes Python re-read `TMPDIR`, so `tmp_path` also lands in `.venv/tmp`.
- *`no_network` (autouse).* Wraps `socket.socket.connect` and `socket.getaddrinfo`. Anything that is not loopback raises `RuntimeError`.
  - Why `getaddrinfo` too: an unmocked `aiohttp` call first does a DNS lookup, which is itself a network call, before it ever connects.
  - Why loopback stays open: on Windows, asyncio builds its internal wake-up socket pair by connecting to `127.0.0.1`. The `requirements.txt` (UTF-16, `colorama`) shows the project was started on Windows, so blocking everything would break every test there. Trade-off: a test could talk to a server on the same machine without being stopped. Accepted, since the rule is about external services.
- *`session_factory`.* A new in-memory SQLite engine per test with `StaticPool`, so every session shares the one connection that holds the tables. It also replaces `app.services.automation.session`, so the scheduled job writes to the same test database as the API.
- *`client`.* Overrides `get_db` and builds `TestClient(app)` without a `with` block. The lifespan never runs, so the scheduler never starts and no job fires during tests.
- *`fake_github(items, status, headers, error)`.* Replaces `aiohttp.ClientSession` as seen from `app/services/github.py`. One small class plays the session and the response, and records `session_kwargs` and `calls`, which later items (S3, S4) need for their assertions.
- *`issue(number, title, login)`.* Builds one GitHub search item. It is a fixture rather than an import, so test files need no path tricks.
- *Style.* Plain sync tests; coroutines run with `asyncio.run`. No async plugin, so there is one less dependency and no event-loop settings to get wrong.

**The 9 tests**

| Test | Protects |
|---|---|
| `test_root_is_alive` | the app imports and answers |
| `test_leads_start_empty` | the test database is wired into the API |
| `test_create_lead_is_stored_and_listed` | create and list round trip |
| `test_each_test_gets_its_own_database` | no data leaks from one test to the next |
| `test_fetch_leads_maps_github_items` | field mapping and the exact search string sent to GitHub |
| `test_fetch_leads_raises_on_github_error` | a non-200 answer is an error |
| `test_scheduled_job_saves_new_leads_once` | the job writes to the test database, scores (`fastapi` = 4) and skips known URLs |
| `test_network_is_blocked` | the guard itself |
| `test_temp_files_stay_inside_the_repo` | the stay-inside-the-repo rule |

**Checks run**
- Full suite: `9 passed, 1 warning in 0.03s`.
- Mutation check 1: made both guards return instead of raise. `test_network_is_blocked` failed ("DID NOT RAISE"). Restored; the file is byte-identical to before.
- Mutation check 2: a throwaway test that called `GitHubProvider().fetch_leads` with no fake. It failed with `RuntimeError: DNS lookup is blocked in tests: 'api.github.com'`, so a forgotten mock cannot reach GitHub. Test file deleted.
- `pip install --dry-run -r requirements-dev.txt`: every line already satisfied, so pip reads the UTF-16 `requirements.txt` through the `-r` include.
- `git status`: only the docs, `pytest.ini`, `requirements-dev.txt` and `tests/` are new; no database file was created.

**Found on the way**
- The one warning is real: `LeadResponse` uses the old class-based `Config` (Pydantic deprecation). Left as it is; it belongs to B7.
- `Settings` rejects unknown keys in `.env`. Tried in a scratch folder under `.venv/tmp`: a `.env` with `GITHUB_TOKEN=x` makes `import app.core.config` fail with "Extra inputs are not permitted". So a stray key in a real `.env` would stop both the app and the tests. Environment variables set in `conftest.py` override `.env` values for known keys, but cannot hide unknown ones. Added to B11.
- Not tested yet on purpose: the known bugs (sync crash, timestamps, duplicate URL). Each gets its test with its own fix item.

**State at end of pass**
- 9 tests pass. App code unchanged. Nothing committed. Next in order: S1, then S14.

---

## 2026-11-27, session 1, second pass: full checklist, security first, and decision D4

**Asked:** fill the checklist with everything that might be needed, security as top priority; take the first option from the last report (D4, the earlier uncommitted work); keep the docs current. Code still unchanged.

**D4: where is the earlier work?**
- Looked everywhere inside this repository:
  - `git branch -a`: only `main` and `origin/main`, both at `9819002`.
  - `git stash list`: empty.
  - `git worktree list`: five Ink worktrees under `.ink/worktrees.noindex/`, all detached at `9819002`, all with a clean status and only the base files.
  - `git ls-remote origin`: GitHub has only `main` at `9819002`.
  - `git for-each-ref`: the only other refs are Ink's own snapshots of this session.
- Result: the earlier harness, security batch and bug fixes are not reachable from here. They can only be in another folder on this machine.
- Decision: redo the work here, one checklist item at a time. Reason: the owner's rule forbids reading outside the repo root, and the folder's path is not known from inside it. Trade-off: some work is repeated, but every step is tested and written down in this checkout, and the designs that worked before are already recorded in the checklist items.
- This stays reversible until the first fix lands: if the owner names the folder and allows reading it, or pushes the work from there, it can be brought over instead.

**Second offline probe (`.venv/tmp/probe2.py`, same set-up as the first)**

| Check | Result | Checklist |
|---|---|---|
| `POST /leads/` with a JSON body sent as `text/plain` | 422 | good: cross-site create needs a preflight (S14) |
| 2 MB title plus 5,000 tags | 200, stored | S7, S16 |
| Extra fields `id: 77`, `comfort_score: 99` | ignored | good |
| Empty title, `http://localhost/x` as URL | 200 | S7 |
| `javascript:alert(1)` as URL | 422 | good |
| 3,000-char URL | 422 (Pydantic's own limit is 2,083, the column is 255) | S7 |
| `/docs`, `/redoc`, `/openapi.json` | 200 | S17 |
| `Host: evil.example` | 200 | S10 |
| Response headers on `/` | only `content-type`, `content-length`, `vary` | S10 |

**Secret scan of git history**
- `git log -p` over all 11 commits, searched for `api_key`, `secret`, `token`, `password`, `ghp_`, `github_pat_`, private-key headers.
- Only hits: the commit title "strengthen local secret ignores" and comments in `alembic.ini` about `%(here)s` tokens. No secrets. Recorded under S19.
- Side note learned here: `git log --all` also walks Ink's snapshot refs (`refs/ink-snapshots/...`), which contain the working tree including the new docs. For history scans, scan `main` only, or expect those hits.

**Checklist rewrite**
- From 29 open items to 62: 33 security, 2 harness, 11 bugs, 10 quality, 6 features. IDs S1 to S13 and B1 to B11 kept their meaning; new items are S14 to S33, Q1 to Q10, 3.4 to 3.6.
- Security phase moved to the top, with a recommended order in six groups. First group = things a web page can reach today or that leak data: S1, S14, S2, S3, S5, S6, S8.
- New security items and why they were added:
  - S14 Origin check on writes: CORS does not stop a browser from sending a simple `POST /leads/sync`; it only hides the answer.
  - S15 GitHub answer treated as untrusted input.
  - S16 body size limit, S17 docs endpoints and bind address, S18 global error handler, S19 `.env.example` and secret rules, S20 logging without leaks, S25 database file location and permissions.
  - S21 and S22 dependency trimming, audit and hash pinning; S23 CSP and local fonts; S24 link scheme check in the dashboard.
  - S29 to S32 process: CI, threat model, regression suite, secret scan.
  - S26 to S28 and S33 are gates tied to future features (Discord, new providers, desktop wrapper, edit/delete endpoints), so the security work is planned before the feature, not after.
- Trade-off in the ordering: the harness (1.1, 1.2) is not a security item, but almost every security item needs it to be testable. It is listed second in the file and named as the prerequisite at the top of the security phase.
- Each item keeps the five parts (why, files, steps, tests, done when) so it can be picked up without this journal.

**Threat model**
- First version written in `PROJECT_WALKTHROUGH_AND_LESSONS.md` section 5. It is the reasoning behind the order above. Owner review is item S30.

**State at end of pass**
- Code unchanged, 0 tests, nothing committed. Changed files: the three docs only.

---

## 2026-11-27, session 1 in this checkout: setup and read-only audit

**Asked:** create `.venv` with pytest and the dependencies, inspect the repo, tests and docs, report what can be worked on next. No code edits.

**Starting state**
- Branch `main` at `9819002` ("chore: strengthen local secret ignores"), clean working tree, 11 commits.
- Tracked files: `app/` (10 small Python files, about 240 lines), `alembic/` (2 migrations), `frontend/index.html` (363 lines), `README.md`, `requirements.txt`, `alembic.ini`, `temp.py`, `.gitignore`.
- No `tests/` folder, no pytest config, none of the three living docs.

**Setup (done)**
```bash
mkdir -p .venv/tmp
export TMPDIR="$PWD/.venv/tmp" PIP_CONFIG_FILE=/dev/null PIP_DISABLE_PIP_VERSION_CHECK=1 PIP_NO_CACHE_DIR=1
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt pytest httpx2
```
- Python 3.15.2 (Homebrew). Install took about 40 seconds; several packages (seen in the log: `MarkupSafe`, `pydantic_core`) have no 3.15 wheels and compile from source.
- Installed: 70 pinned packages from `requirements.txt`, plus `pytest 9.2.0` and `httpx2 2.16.2`.
- `pytest` result: `collected 0 items`, "no tests ran".

**Decisions and trade-offs in the setup**
- `TMPDIR=.venv/tmp`: the rule is to create nothing outside the repo. `.venv/` is already in `.gitignore`, so the temp folder needs no new ignore line.
- `pip` with `--no-cache-dir` and `PIP_CONFIG_FILE=/dev/null` instead of `uv`: pip's cache and user config, and uv's cache, live in the home folder. Cost: no cache, so every reinstall downloads and recompiles. Accepted to keep the rule.
- `httpx2` was added because FastAPI's `TestClient` needs it; with plain `httpx` Starlette prints a deprecation warning. It is not in a requirements file yet, because that would be a file change outside the docs (checklist 1.1).
- `pytest -p no:cacheprovider` and `PYTHONDONTWRITEBYTECODE=1` were used so the first run left no `.pytest_cache` or `__pycache__` behind. `git status` stayed clean apart from the three new docs.

**How the audit was done**
1. Read every tracked file.
2. Wrote a throwaway probe at `.venv/tmp/probe.py` (ignored by git, not part of the project). It sets `Database_URL=sqlite+aiosqlite://`, blocks `socket.socket.connect`, creates the tables in an in-memory database, overrides `get_db`, and uses `TestClient(app)` without a `with` block so the scheduler never starts. GitHub is replaced with `unittest.mock.AsyncMock`.
3. First probe run failed with `ModuleNotFoundError: No module named 'app'`: the script sits in `.venv/tmp`, so the repo root was not on `sys.path`. Fixed by running with `PYTHONPATH=$PWD`. The real tests will not have this problem, because pytest's rootdir handling plus a `tests/` folder (or `pythonpath = .` in `pytest.ini`) puts the root on the path.

**Probe results (all offline)**

| Check | Result | Meaning |
|---|---|---|
| `POST /leads/` with `["python"]` | 200, `comfort_score: 0` | manual leads are never scored |
| Same body again | 500 | duplicate URL is an unhandled `IntegrityError` |
| Second lead 1.1 s later | same `created_at` as the first | timestamp default is evaluated once at import; value has no time zone |
| `POST /leads/sync`, fake GitHub returns 1 new issue | 500 | `Lead(score=...)`: the column is `comfort_score` |
| `POST /leads/sync`, provider raises `Exception("secret internal detail")` | 500, body contains the text | internal errors leak to the client |
| `calculate_score(["python","fastapi","django"])` | 12 | score is a sum, not 0 to 5 |
| CORS preflight from `https://evil.example` | origin echoed back, `allow-credentials: true` | any website can call the API |
| `GET /health` | `database: not_connected` | hard-coded |
| Console output | every SQL statement printed | `echo=True` |

**Findings from reading only (not run)**
- Scheduler interval is `minutes=0.5` with a comment to change it to 60.
- GitHub client: no timeout, no `User-Agent`, no rate-limit handling, crashes on `user: null`.
- `keyword` is unvalidated and is placed inside the GitHub search string.
- The sync loop exists twice (route and job); the route copy has the `score=` bug, the job copy is correct. This is why the background sync works while the button fails.
- `temp.py` is a Hacker News scratch script that makes network calls when run.
- `requirements.txt` is UTF-16 LE with CRLF and lists many packages the app never imports.
- Dashboard: escapes all values before `innerHTML` (good), links use `rel="noopener noreferrer"` (good), loads Tailwind from a CDN script and Google Fonts.
- Alembic: `env.py` takes the URL from settings; two migrations (`fresh_init`, `add_author`). Not run in this session.
- Git ignore already covers `.venv/`, `.env*`, databases and key files.

**Important context: earlier work is not in this checkout**
- Notes kept from a previous session on this repository say that a test harness (about 53 tests), a security batch and ten bug fixes were completed in a different checkout and were never committed.
- This folder is the clean base commit and contains none of that. The other folder was not read: the rule forbids reading outside this repo root.
- So the checklist here starts again from the audit. It reuses the designs that the earlier notes recorded as working (network-blocking fixture, in-memory `StaticPool` engine, `TestClient` without lifespan, shared `save_new_leads`, `Cooldown` with an injected clock). Whether to bring the old work over or redo it here is owner decision D4 (settled in the second pass, see the entry above).

**Owner decisions carried over**
- D1: score is a true 0 to 5 average, unknown tech = 0.
- D2: API key on write endpoints is wanted, but not yet.
- D3: dashboard CSS approach is still open.

**State at end of session**
- Code unchanged. New files: `TODO_CHECKLIST.md`, `PROJECT_JOURNAL.md`, `PROJECT_WALKTHROUGH_AND_LESSONS.md`. Nothing committed.
- Tests: 0.
