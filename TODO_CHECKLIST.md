# LeadSense TODO checklist

Last updated: 2026-11-28 (session 9 in checkout `leadsense-v2-alt`, fifth pass: the owner named the tasks, "b: s4c, f: q37", and asked for the docs to be kept up to date. S4c done by the backend agent: optional setting `GITHUB_TOKEN`, a `SecretStr` that is checked at start-up and sent as `Authorization: Bearer` only when set; a refused value is shown nowhere. Q37 done by the frontend agent: `withTimeLimit()` ends a load after 10 s and a sync after 20 s, body read included, on the failure paths that exist. New open item S4g (a wrong token is not told apart from any other failure). 344 tests pass, uncommitted. Fourth pass: the owner named the tasks, "backend S4f, frontend Q36", and asked for a preferences file in the repo. S4f done by the backend agent: an answer from GitHub that cannot be parsed, or is not an object with a list of `items`, gets the fixed error "GitHub answer is malformed". Q36 done by the frontend agent: loads are numbered, the screen never goes back to an older request, a failure older than the screen says nothing, and the error row waits for the last load out. New file `PREFERENCES.md` with every rule of the owner. 313 tests pass, uncommitted. Third pass: the next tasks named before they are assigned, a new standing habit. Second pass: the owner asked for two agents, one for the backend and one for the frontend, one task each, never more than two, the same two reused, long tasks split first; and said the no-online-model-details rule and the never-change-history rule again. S4d was split before the work (new item S4f), then done by the backend agent: GitHub's answer is refused above 1 MB, unread if it declares more, counted while it is read otherwise, and only an answer that calls itself JSON is read. Q26b done by the frontend agent: the refresh icon shows work exactly while a load is out, by a count; the button is never disabled. New open items Q36 (two loads out at once: the last answer to land wins) and Q37 (the page's requests have no time limit). 288 tests pass, uncommitted. Before that, first pass at commit `d30c48c`, which holds all of session 8: setup and read-only survey; `.venv` rebuilt, 259 tests pass, the code matches these docs, no code change, counts unchanged; one sub-point added to Q10. Before that, session 8, sixth pass: the owner said "continue". The same two agents, one item each. Backend: S4b done (the GitHub request sends exactly three headers of its own, with the API version pinned to `2022-11-28`, and follows no redirect); new item S4e (move to a newer API version before 2028-03-10). Frontend: Q35 done in three steps (an answer is stored only if every element is a lead the page can count, filter, sort and draw; `isLead`). Note on Q12. 259 tests pass, uncommitted on top of `d3f949a`. Fifth pass: an hourly check of the tests set up at the owner's request, see "Commands"; no item changed. Fourth pass: the owner said "continue and keep the docs updated. also fulfil any promises left"; no promise was open. S4 was too large for one step and was split into S4a to S4d first. The same two agents, one item each. Backend: S4a done (the GitHub request has its own limit of 10 seconds, and a timeout or network error leaves the client as a fixed `ProviderError`). Frontend: Q33 done in three steps (the table always shows the last good answer; the error row is only for a table that never had one); two versions were stopped by the agent because each showed something false in one case. Notes on Q35, Q10, S4c and S4d. 253 tests pass, uncommitted on top of `d3f949a`. Third pass: the owner said "continue and keep the docs updated" and had two rules kept as standing preferences (no AI model details or benchmarks from the internet; never change or contaminate the history), both now under "Standing rules". The same two agents, one item each. Backend: S16g done (run advice in the README: keep `127.0.0.1`, `--limit-concurrency 20`, a reverse proxy for anything reachable from another machine; one test checks that the README names only options uvicorn has; this is also the README half of S17). Frontend: Q34 done (an answer that is not a list is refused before it is stored). New open item Q35, notes on Q33 and S17. 242 tests pass, uncommitted on top of `d3f949a`. Second pass: the owner asked for two agents, `backend` and `frontend`, each with a role and one item at a time, never more than two, the same two reused. Backend: S16h done (the 403 for another site's write closes the connection). Frontend: Q30 done (the table footer says "Loading opportunities…" under the placeholders and "Could not load opportunities" under the error row; the page buttons are off in both). New open items Q33 and Q34, notes on Q10 and Q31. 240 tests pass, uncommitted on top of `d3f949a`. First pass: checkout `leadsense-v2`, whose origin is the new GitHub repository `LeadSense_v2`, commit `d3f949a`, which holds all of session 7: setup and read-only survey, 230 tests pass, ticks recounted (39 done, 80 open), no item ticked, one sub-point added to Q14. Every "uncommitted" in the session 7 notes is committed in `d3f949a`. Before that, session 7, seventh pass: the same two agents, one item each. Backend: S16f done (any answer that starts while a request body is unread closes the connection; a request without a body keeps it); the foreign-origin 403 split off as S16h. Frontend: Q27c done (no Tailwind `transition` utility left; links, buttons and fields take their timing from the motion tokens). 230 tests pass, uncommitted on top of `4f036ca`. Sixth pass: the same two agents, one item each. Backend: S16e done (a request body must arrive in full within `BODY_TIMEOUT_SECONDS`, 30, or the request ends with 408); new item S16g. Frontend: Q27b done (buttons press, stat cards lift under a hovering pointer, the unused row transition removed). 208 tests pass, uncommitted on top of `4f036ca`. Fifth pass: the same two agents, one item each. Backend: S16d done (the 413 now tells the server to close the connection; what uvicorn does without it was first established by driving its two HTTP classes without a socket); new item S16f. Frontend: Q27 split into Q27a to Q27c; Q27a done (one visible keyboard focus ring for every control); new item Q32. New standing rule from the owner: never fetch AI model details or benchmarks of any kind from online sources. 193 tests pass, uncommitted on top of `4f036ca`. Fourth pass: the same two agents, one item each. Backend: S16b done (the bytes that really arrive are counted, so a chunked or mis-declared body meets the same 64 KB limit; new module `app/core/body_limit.py`); new item S16e. Frontend: Q26 done (the sync button shows a tick after a sync that worked); the refresh button's loading state split off as Q26b. 184 tests pass, uncommitted on top of `4f036ca`. Third pass: the same two agents, one item each. Backend: S16 split into S16a to S16d; S16a done (a request that declares a body above `MAX_BODY_BYTES`, 64 KB, gets 413 before the body is read). Frontend: Q25 done (the stat numbers count up). 168 tests pass, uncommitted on top of `4f036ca`. Second pass: two agents, one item each, as the owner asked. Backend: S37b done (a lone surrogate anywhere in a lead gets 422; test only, no app code). Frontend: Q24 done (placeholder rows while the first load runs); follow-ups Q30 and Q31 added, one note on Q23, one on Q15, one on S36b. 142 tests pass, uncommitted on top of `4f036ca`. First pass: session 7 in checkout `leadsense-edit`, commit `4f036ca`, which holds all of session 6: setup and read-only survey, 133 tests pass, ticks recounted (27 done, 79 open), no item changed. Every "uncommitted" in the session 6 notes is committed in `4f036ca`. Before that, session 6, fourth pass: the same two agents, one item each. Backend: S37 looked into; its cause turned out to be the echoed input that S36 had already removed, so no app code changed: regression tests only, S37 ticked for cases 1 and 2, case 3 split off as S37b (one test). Frontend: Q23 done (lead rows appear in a short stagger on load, refresh, sync and page change, never while typing or sorting). 133 tests pass, uncommitted. Third pass: the same two agents again, one item each. Backend: S36 done (a 422 answer holds only `type`, `loc` and `msg`; this also fixed case 2 of S37); follow-up S36b added. Frontend: the owner asked for smooth animations; researched, split into Q22 to Q29, and Q22 done (motion tokens, reduced-motion rule, sections fade up on load). 124 tests pass, uncommitted. One rule was broken on the way: a backend probe sent one real request to GitHub, see the journal. Second pass: two agents, one item each, as the owner asked. Backend: S7e done (a lead URL must use `https`); its host question split off as S7f, which waits for decision D8. Frontend: S24 done (the dashboard links only to `http` and `https` URLs); follow-up Q21 added. 110 tests pass, uncommitted. First pass, same day: session 6 in checkout `leadsense-try`, commit `8757fbe`, which adds only session 5's docs edits to `787fe01`: setup and read-only survey, 97 tests pass, ticks recounted (21 done, 73 open), no item changed. Before that, session 5 in checkout `leadsense-core`, commit `787fe01`, which holds all of session 4: setup and read-only survey, 97 tests pass, ticks recounted (21 done, 73 open), no item changed. Before that, session 4, fifth pass: "align the code with the researched practices" was split into the 12 researched items, order written under "Next in order"; first one done: S7d (unknown fields in a lead are refused), 97 tests pass, uncommitted. Fourth pass: MCP servers that need no sign-in checked (`context7` and `deepwiki` answer over plain HTTPS; Ink's own MCP connection fails for all three servers for now), official documentation looked up for 12 open items and written into them as **Docs 2026-11-28** lines, one recorded claim corrected (a hung fetch ends after aiohttp's default 300 s, it does not block the sync for good), sources table at the very end; no code change, 92 tests pass. Third pass: two MCP servers added (both wait for the owner's sign-in), two review agents (security, good practice) and two scanners (`bandit`, `pip-audit`) run; 20 findings re-checked and written into items, 9 new open items, 1 done: S38 `aiohttp` 3.14.4; 92 tests pass. Second pass: S7b split; S7b done (no user name or password in a lead URL), new item S7e (`https` only, host question), 92 tests pass, uncommitted on top of `a965c0a`. First pass, checkout `leadsense-base`, commit `a965c0a`: setup and read-only survey, no code change, 85 tests pass. Everything below that says "nothing committed yet" is committed in `a965c0a`.) Before that: 2026-11-27 (session 3, eighth pass: S7 split into S7a to S7d; S7a done (size limits on lead text and tags), 85 tests pass, nothing committed yet. Sixth pass: recommendations written into their items (tagged **Recommendation**), new items Q16 and Q17, new open decision D6, table at the very end; no code change, 73 tests pass. Fourth pass: S8 done, `temp.py` removed, 73 tests pass, security tier 1 complete, nothing committed yet. Second pass: B1 and B2 done, `app/services/leads.py` and `tests/test_sync.py` added, 72 tests pass, nothing committed yet. First pass, checkout `leadsense-lab` at commit `dcd1be6`: `.venv` rebuilt, 62 tests pass, docs checked against the code and found to match, no code change. The work of session 2 described below as "nothing committed" is committed in `dcd1be6`. Before that, session 2, sixth pass: completeness check of the second tester's findings, nine more sub-points written into their items, no new item, no code change. Fifth pass, checkout `leadsense-next` at commit `016a7c1`: second independent test run, 12 findings re-run and recorded, new item S37, sub-points on S10, S11, S35, S36, B4; no code change, 62 tests pass, nothing committed. Fourth pass: S34 and B7 done, new item S36. Second pass: 1.3 done. First pass: `.venv` rebuilt, docs checked against the code and found to match, B11 got one sub-point. Before that, session 1, seventh pass: independent test run, findings merged in; S1, S14, S2, S3, S5, S6 done).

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
- Never fetch AI model details or benchmarks of any kind from online sources (set 2026-11-28; said again in session 8 as a standing preference). This holds for every session and every agent.
- Never change the history or contaminate it (set 2026-11-28, session 8). Read as: no rewriting of Git history (no amend, rebase, reset, force-push), no commit, stash or branch change unless the owner asks, nothing unrelated mixed into a change, and the journal is only added to: old entries stay as written.
- Agents (set 2026-11-28, session 8): never more than two, `backend` and `frontend`, the same two reused; each has a role and one item at a time; an item that is too long is split into smaller items here first.
- Session 9 (2026-11-28, checkout `leadsense-v2-alt`): the owner gave the three rules above again in one message. The two agents of this conversation are `backend` (owns `app/**`, `tests/conftest.py`, `tests/test_security.py`, `tests/test_smoke.py`, `tests/test_sync.py`) and `frontend` (owns `frontend/index.html`, `tests/test_dashboard.py`). Every brief carries the rules: nothing outside the repo, no network, no Git write, no docs edits, one task, nothing left running.
- Announce first (set 2026-11-28, session 9): before the agents get anything, the owner is told which item each agent will get, in plain words; this holds for every round from now on. It is information, not a promise (the owner, same day): the named tasks are not owed and do not count as open promises.
- All of the owner's rules and preferences are collected in `PREFERENCES.md` at the repo root (asked for on 2026-11-28, session 9). A new rule goes there in the same turn it is given.
- Tests: concise, offline pytest. Mock all HTTP, GitHub API and network calls. No tokens, no logins.
- Stay inside the repo root. `TMPDIR` must point inside it (`.venv/tmp`).
- Keep `TODO_CHECKLIST.md`, `PROJECT_JOURNAL.md` and `PROJECT_WALKTHROUGH_AND_LESSONS.md` up to date with every task.

Commands
```bash
export TMPDIR="$PWD/.venv/tmp" PIP_CONFIG_FILE=/dev/null PIP_NO_CACHE_DIR=1
.venv/bin/python -m pytest          # 344 passed
```
No routine runs these. An hourly check was set up on 2026-11-28 at the owner's request and deleted the same day, also at the owner's request ("i dont want anything in the background"); the same check by hand is in section 8 of the walkthrough.
- Nothing in the background (owner's rule, said again 2026-11-28, session 8): no routine, monitor, server or background task is left after a turn.

Counts: 53 done, 77 open (34 security, 1 harness, 11 bugs, 25 quality, 6 features). One of the open security items, S12, is on hold.

Next in order: S7f (waits for D8) and S7c (waits for a choice between its two options), then S15 (the first item that waits for nobody; it holds several jobs and is to be split when it starts; S4 was split on 2026-11-28 into S4a to S4d, and S4d again into S4d and S4f, and S4a, S4b, S4c, S4d and S4f are done), S4g (small, new), and S4e before its date; S16c is optional and waits for the owner to want it. Next motion item: Q28 (Q29 waits for Q13); Q31 and Q32 are small follow-ups of finished dashboard items (Q26b is done; Q36 and Q37, found during it, are done too). S36 was done before S37 on 2026-11-28 because S37 asks for it first and the two items ahead wait for the owner. Security tiers 0 and 1 are complete; 1.3, S34, B7, B1, B2, S8, S7a, S7b, S7d, S7e, S36, S37, S37b, S16a, S16b, S16d, S16e, S16f, S16g, S16h, S4a, S4b, S38, S24, Q22, Q23, Q24, Q25, Q26, Q27a, Q27b, Q27c, Q30, Q33, Q34 and Q35 are done. S24 was taken out of tier order on 2026-11-28 because the owner asked for one frontend item next to one backend item, and it was the smallest security item on the page that needs no decision. Items marked **Review 2026-11-28** come from the two review agents and the scanners of that day; a table at the very end maps every finding to its item. The new items sit in the tier lists below (S39 to S42 in tier 2, S43 in tier 3, B14 in the bugs phase, Q18 to Q20 in the quality phase).

Alignment with the researched practices (asked by the owner on 2026-11-28, "align the code base with those best practices and research results"): the 12 items that carry a **Docs 2026-11-28** line, one per turn, security first and in tier order: S7d (done), S16 (size limit before parsing; split on 2026-11-28: S16a, S16b, S16d, S16e, S16f, S16g and S16h done; S16c open, optional), S4 (client timeout and headers), S42 (`hide_parameters`), S40 (control characters), S10 (host check), S17 (docs pages off), then B14 (late runs), B11 (`extra="ignore"` and the rename), Q18 (logging setup), Q19 (shutdown), Q20 (Alembic batch mode). S16, S4, S10 and B11 are larger than one step and are to be split when they start. This list does not replace "Next in order": S7e and S7c have no research line and wait for a choice.

Recommended change of order (2026-11-27, recorded at the owner's request; the owner picks each item): after S7 and S37 do B5, Q6 and B10 so the score can rank leads, then Q5 (lead status), and pull S21 forward; defer S22, S25 and the lock-file part of Q11. Details are in each item and in the table at the very end.

---

## Phase S: security (top priority)

The test harness that these items need (1.1 and 1.2 in the next phase) is in place.

Recommended order
0. Found by the independent test, critical: S34 (done).
1. Reachable today from any web page, or leaking data: S1, S14, S2, S3, S5, S6, S8 (all done).
2. Hardening of the API and the GitHub client: S7a (done), S7b (done), S7d (done), S7e, S7c, S37, S16a (done), S16b (done), S16d (done), S16e (done), S16f (done), S16h (done), S16g (done), S16c, S4a (done), S4b (done), S4d (done), S4f (done), S4c (done), S4g, S4e, S15, S41, S42, S40, S39, S9, S10, S11, S17, S18, S36, S19, S20, S25.
3. Supply chain and dashboard: S38 (done), S21, S43, S22, S13, S23, S24, S35.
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

- [x] S8 Remove `temp.py` (**read**; done 2026-11-27: file deleted, `test_repo_root_holds_no_python_scripts` in `tests/test_security.py`)
  - Why: a scratch script at the repo root that calls the Hacker News API as soon as it is run or imported. Not part of the app, and a trap for any tool that imports every module.
  - Files: delete `temp.py`.
  - Tests: a test asserts that no tracked top-level `.py` file exists outside `app/`, `alembic/`, `tests/`.
  - Done when: file gone, test passes. Needs no harness.
  - Result: the test was written first and failed with `['temp.py'] == []`; after `rm temp.py` the suite passes (73). The test looks at the folder (`ROOT.glob("*.py")`), not at Git's list, so it also catches a new scratch script before anyone commits it, and it needs no `git` call. Checked first that nothing imports or mentions `temp.py` (only the docs did). The deletion is in the working tree only; `git checkout -- temp.py` brings the file back until the change is committed, and the Git history keeps it after that.

### Tier 2: hardening the API and the GitHub client

- [x] S7a (was S7) `LeadCreate` accepts unbounded and empty input (**confirmed**: a 2 MB title with 5,000 tags was stored; an empty title and `http://localhost/x` were accepted; size limits done 2026-11-27: text fields 1 to 255 characters after trimming, at most 20 tags of 1 to 50 characters, GitHub text cut to fit; 4 tests (12 cases); 9 mutation checks. The other rules of the old S7 are S7b, S7c and S7d below)
  - Why: one request can store megabytes, and the columns are `String(255)` (SQLite does not enforce it, another database would fail). Already good: unknown fields such as `id` and `comfort_score` are ignored, and `javascript:` URLs are rejected.
  - Files: `app/schemas/lead.py`.
  - Also seen by the **tester**: an 8 MB title was stored and `GET /leads/` then returned 8.4 MB; a 10,000-character author and 50,000 tags were accepted; URLs with a user name and password inside (`https://user:secret@e.com/4`) were stored; a lone surrogate in a JSON title (`"\ud800"`) gives 500 (`UnicodeEncodeError`).
  - Steps: `Field(min_length=1, max_length=255)` on `title` and `source`, `author` max 255, URL max 255 (see S34), no user name or password in URLs, `https` only for manual input, `tech_stack` max 20 items of 1 to 50 chars, strip surrounding whitespace, refuse text that cannot be encoded as UTF-8, `extra="forbid"`.
  - **Second tester** (confirmed): a 300-character title and a 5,000-character `source` were stored in `String(255)` columns; a 2 MB title with 50,000 tags was stored (the tester used 5 MB and 200,000). `POST /leads/` with `"source": "GitHub"` and `"url": "https://github.com@evil.example/a"` was accepted: the host is `evil.example`, `github.com` is only the user name, and the row then looks like a GitHub lead on the dashboard. Added step: a manual lead must not be able to claim a provider's name; set `source` to `manual` in the route (or refuse the names in use by providers). Add one test for it.
  - Tests: over-long title, empty title, 21 tags, a 300-char URL, a URL with credentials, a lone surrogate and an unknown field each give 422.
  - Done when: tests pass.
  - Split 2026-11-27 (session 3) into four items, because the rules are independent and the owner wants one small step per turn: **S7a** size limits (this item, done), **S7b** URL rules (split again on 2026-11-28: S7b credentials, done; **S7e** `https` only and the host question), **S7c** provider names, **S7d** unknown fields. The lone surrogate is kept in S37 only. Where another item says "S7", read the part that fits.
  - Result of S7a:
    - `app/schemas/lead.py`: constants `TEXT_MAX_LENGTH = 255` (the size of the `title`, `source` and `author` columns), `TAG_MAX_LENGTH = 50`, `TAGS_MAX_COUNT = 20`; types `Text` and `Tag` (`StringConstraints`, 1 to the limit); `LeadCreate` has `str_strip_whitespace=True`, `title: Text`, `source: Text`, `author` at most 255, `tech_stack: list[Tag]` with at most 20 entries. Lengths are counted after the outer spaces are removed, and in characters (255 `é` pass).
    - `app/services/github.py`: `clip(value)` cuts a GitHub title or login to 255 characters before validation. Outside text that is too long is shortened, not refused, so the lead is kept. Values that are not text go to validation unchanged and the item is skipped as before.
    - Tests in `tests/test_security.py` (4 tests, 12 cases): nine empty or oversized values each give 422 and store nothing; values exactly at the limit are stored, without outer spaces; the constant equals the column sizes; a 300-character GitHub title and login are stored cut to 255. Written first: 11 cases red on their own assertions.
    - Mutation checks, each seen red and restored (`.venv/tmp/mut/run_s7a.py`): no upper limit on title and source (2 cases fail), empty allowed (3), no stripping (2), no limit on author (1), no limit on tag count (1), no upper limit on a tag (1), empty tag allowed (1), constant differs from the column (5), provider does not cut (1).
    - Probe after the change: a 2 MB title with 5,000 tags gives 422 and 0 rows (before: stored). The 422 answer itself is 2.0 MB, because it repeats the input: that is S36, and S16 caps the request. An empty or blank `author` is stored as `''`, not as "no author" (noted on B11).

- [x] S7b A lead URL may not carry a user name or password (split from S7; **tester** and **second tester**, **confirmed**; done 2026-11-28: validator `url_has_no_credentials` on `LeadCreate`, 422 with error type `url_has_credentials`, for every caller; 3 tests (7 cases) in `tests/test_security.py`; 6 mutation checks; the `https` rule was split off as S7e)
  - Why: `https://user:secret@e.com/4` was stored with the password in it and shown on the dashboard. `https://github.com@evil.example/a` was accepted: the host is `evil.example`, `github.com` is only the user name, so the link looks like GitHub and is not.
  - Files: `app/schemas/lead.py` (validator placed before `url_fits_the_column`), `tests/test_security.py`.
  - Split 2026-11-28 (session 4): the old S7b held two rules. This item keeps the credentials rule. The `https`-only rule and the question about `localhost` and private hosts are now **S7e**, because they need a decision (model or route, which hosts) that the credentials rule does not.
  - Result:
    - `LeadCreate.url_has_no_credentials` refuses a URL whose parsed `username` or `password` is not `None`. It lives in the model, so `POST /leads/` answers 422 and the GitHub provider skips such an item (its existing `except ValidationError`, count logged, no values).
    - The error is a `PydanticCustomError` with a fixed sentence and no context values, so the message itself never repeats the user name or password. The standard `input` field of the 422 answer still repeats the whole URL to the sender (S36).
    - Tests (written first, 4 cases red): three credential URLs (`user:secret@`, `github.com@evil.example`, `:secret@`) each give 422 with exactly `url_has_credentials` and store nothing; three URLs with `@` outside the host part (path, query, empty user part) are stored; the job stores issues 1 and 3 and skips issue 2 whose URL has credentials, and the log holds the count but not the password.
    - Mutation checks, each seen red and restored (`.venv/tmp/mut/run_s7b.py`): no check (4 cases fail), password only (1), user name only (1), truthiness and `and` instead of `is not None` and `or` (2), provider does not skip (2), generic error type (3).
    - Probe after the change: `https://user:@e.com/`, `https://%20@e.com/`, `HTTPS://U:P@E.COM/` and `https://a:b@c:d@e.com/` are refused. `https://:@e.com/` and `https://@e.com/x` are accepted and stored without the empty user part (`https://e.com/`). `https://e.com\@evil.example/` is accepted and stored as `https://e.com/@evil.example/`: the parser reads `\` as `/`, so the host is `e.com` and the stored text says so plainly.
  - Done when: tests pass and the mutation checks fail as expected. Both true, 92 tests pass.

- [x] S7e A lead URL must use `https` (split from S7b on 2026-11-28; **tester**, **confirmed**: `http://localhost/x` was accepted and stored; done 2026-11-28, session 6, by the backend agent: validator `url_uses_https` in `LeadCreate`, error type `url_not_https`; 3 tests (10 cases) in `tests/test_security.py`; 7 mutation checks; 110 tests pass. The host question is now S7f)
  - Why: a manual lead can make the dashboard show a link to a plain-`http` page or to the owner's own machine (`http://localhost/x`, `http://192.168.1.1/admin`). The server never fetches these URLs, they are only links, so the risk is a misleading or unsafe link on the dashboard, not a request made by the server.
  - Files: `app/schemas/lead.py` (a validator next to `url_has_no_credentials`), or `app/api/leads.py` if the rule is for `POST /leads/` only; `tests/test_security.py`.
  - Decide when started (two questions, each small):
    1. Where the `https` rule lives. In `LeadCreate` it covers every caller with one line; GitHub's `html_url` is always `https`, so no synced lead is lost. In the route it leaves a future provider free to use `http`. Proposal: `LeadCreate`, because no provider needs `http` today and one place is harder to forget.
    2. Whether `localhost`, IP-literal hosts and private ranges are refused. Refusing closes "link to my own router"; the cost is that a lead on an intranet tracker cannot be stored. If refused: error type `url_host_not_public`, checked on the parsed host (`ipaddress` for literals, the names `localhost` and `*.localhost`), no DNS lookup (tests stay offline, and a lookup would be a request the server makes on a caller's word).
  - Steps: add the `https` check (error type `url_not_https`); add the host check only if question 2 is answered with yes.
  - Tests: `http://example.com/x` gives 422 with `url_not_https` and stores nothing; a plain `https` URL passes; a synced GitHub lead is still stored. If hosts are refused: `https://localhost/x`, `https://127.0.0.1/x`, `https://[::1]/x`, `https://192.168.1.1/x` each give 422; `https://example.com/x` passes.
  - Done when: tests pass and the mutation checks fail as expected.
  - Result:
    - Question 1 was settled with the item's own proposal: the rule is in `LeadCreate`, so it covers the manual route and every provider with one validator. `app/api/leads.py` did not change. Question 2 (hosts) was not built; it is S7f.
    - `url_uses_https` compares `url.scheme` with `"https"` (Pydantic has already lower-cased it, so `HTTPS://Example.com/x` passes and is stored as `https://example.com/x`). The message is a fixed sentence with no context values, so our part of the 422 repeats nothing the caller sent.
    - Order: the new validator comes first, then `url_has_no_credentials`, then `url_fits_the_column`. The checks follow the URL from left to right (scheme, user part, whole length). A caller who sends `http://user:pw@host/` or an over-long `http` URL gets one error, `url_not_https`; two test cases pin this.
    - Tests, written first (7 of 10 cases red; the 3 "still accepted" cases were green, as they should be): `test_url_without_https_is_refused_and_not_stored` (6 cases: 422, exactly one error with the fixed type, place and sentence, nothing stored), `test_https_url_is_still_stored` (3 cases, one with `http://` inside the query string), `test_job_skips_items_without_https` (a GitHub item with an `http` link is skipped and counted in the log; its neighbours are stored).
    - Mutation checks (`.venv/tmp/mut/run_s7e.py`, run on a throwaway copy so the frontend agent never saw a mutated tree): validator off (7 fail), wrong scheme `!= "http"` (29), prefix test `"https".startswith(scheme)` (7), substring test `"http://" in str(url)` (1: only the query-string case catches it), validator placed last (2), input repeated in the message (6), provider does not skip (3).
    - No existing test had to change: the only `http://` strings in the tests are CORS origins.
    - Trade-off, accepted: a lead on a plain-`http` site (an old forum, an intranet tracker without a certificate) cannot be stored. FastAPI's 422 still repeats the caller's URL in its own `input` field (S36).

- [ ] S7f Decide whether a lead URL may point at `localhost`, an IP address or a private network (split from S7e on 2026-11-28; **tester**, **confirmed**: after S7e `https://localhost/x` and `https://192.168.1.1/admin` are still accepted; waits for owner decision D8)
  - Why: a manual lead can make the dashboard show a link to the owner's own machine or router. The server never fetches these URLs, they are only links, so the risk is a misleading link on the dashboard, not a request made by the server.
  - Files: `app/schemas/lead.py` (a validator after `url_uses_https`), `tests/test_security.py`.
  - Steps (only if D8 is answered with "refuse"): error type `url_host_not_public`, fixed sentence, no context values. Check the parsed host: `ipaddress.ip_address` for literals (refuse every literal, or only loopback, private, link-local and unspecified ones: part of D8), the names `localhost` and `*.localhost`. No DNS lookup: tests stay offline, and a lookup would be a request the server makes on a caller's word.
  - Tests: `https://localhost/x`, `https://127.0.0.1/x`, `https://[::1]/x`, `https://192.168.1.1/x`, `https://app.localhost/x` each give 422 and store nothing; `https://example.com/x` passes; a synced GitHub lead is still stored.
  - Done when: D8 is answered; if "refuse", tests pass and the mutation checks fail as expected; if "allow", this item is closed with a line in the threat model (walkthrough section 5).

- [ ] S7c A manual lead cannot claim a provider's name (split from S7; **second tester**, **confirmed**)
  - Why: `POST /leads/` with `"source": "GitHub"` is accepted, so a hand-made row looks like one fetched from GitHub on the dashboard (the source badge is the only sign of where a lead came from).
  - Files: `app/api/leads.py`, `app/schemas/lead.py`, `frontend/index.html` only if the badge text changes.
  - Steps: choose one when started: (a) the route sets `source` to `manual` and ignores what was sent, or (b) the route refuses names used by providers (`GitHub`, compared without case and spaces) with 422. (a) is simpler and cannot be bypassed with look-alike spellings; (b) keeps free-text sources.
  - Tests: a manual lead sent with `source: "GitHub"` (and `"github "`) is not stored as a GitHub lead; a synced lead still has `source == "GitHub"`.
  - Done when: tests pass.

- [x] S7d Unknown fields in a lead are refused (split from S7; done 2026-11-28, session 4: `extra="forbid"` in `LeadCreate.model_config`; 422 with error type `extra_forbidden`; 2 tests (5 cases) in `tests/test_security.py`; 3 mutation checks; 97 tests pass)
  - Why: unknown fields such as `id` and `comfort_score` were ignored, which was safe, but a caller got 200 and never learned that part of the request was dropped. Refusing them makes mistakes visible and keeps a later new column from being settable by accident.
  - Files: `app/schemas/lead.py`, `tests/test_security.py`.
  - **Docs 2026-11-28** (OWASP Input Validation Cheat Sheet, "Validate Structured Data"): for JSON, state explicitly whether additional properties are allowed; listing a field does not refuse unknown ones. Also "bind only intended input fields" (mass assignment). `extra="forbid"` is that statement.
  - Result:
    - One option on the input model. `LeadResponse` is untouched (it reads rows, it does not take input).
    - Tests, written first (4 cases red): `comfort_score`, `id`, `created_at` and a misspelt `titel` each give 422 with exactly one error, type `extra_forbidden` at `["body", <field>]`, and nothing is stored; a lead with every known field (`author`, `tech_stack`) is still stored.
    - Mutation checks, each seen red and restored (`.venv/tmp/mut/run_s7d.py`): option removed, `extra="ignore"`, `extra="allow"` (4 cases fail each).
    - Probe after the change: two unknown fields give two errors, one per field; `Title` (wrong case) is refused as unknown; a `__proto__` key is refused; a GitHub item with keys the app does not read (`labels`, anything else) is still stored, because the provider builds `LeadCreate` by keyword from the four values it picks; the OpenAPI schema of `LeadCreate` now says `additionalProperties: false`, so the rule is visible to anyone who reads the API description.
    - Trade-off, accepted: a client that sent extra keys got 200 before and gets 422 now. The dashboard does not create leads, so nothing known breaks. The 422 repeats the refused value in `input` (S36).
  - Done when: tests pass. True, 97 tests pass, also under `-X dev -W error`.

- [x] S37 Some JSON bodies crash the server instead of getting a 4xx (**second tester**, **confirmed** 2026-11-27; cases 1 and 2 closed 2026-11-28, session 6: both were caused by the 422 answer repeating the input, which S36 removed; no new app code; 3 tests (6 cases) for case 1 in `tests/test_security.py`, case 2 has its test under S36; case 3 moved to S37b)
  - Why: three kinds of body on `POST /leads/` raise an unhandled error, so the caller gets a bare 500 and the server log gets a traceback. Each needs only a few bytes to a few kilobytes, so the body size limit (S16) does not stop them.
    1. Deep nesting: `{"title": [[[...]]], ...}` with 5,000 opening and 5,000 closing brackets (10 KB) raises `RecursionError` in the JSON parser. 500 levels is fine (422). Unclosed brackets are fine (422).
    2. `NaN` or `Infinity`: `{"title": NaN, ...}` or `"tech_stack": [Infinity]` is refused by validation, but building the 422 answer then raises `ValueError: Out of range float values are not JSON compliant`, because the answer repeats the input (see S36).
    3. Lone surrogate: `"title": "\ud800"` raises `UnicodeEncodeError` (first listed under S7; since the split of S7 on 2026-11-27 it lives here only).
  - Files: `app/main.py` (handlers), `app/schemas/lead.py` (surrogate check, with S7).
  - Steps: handle `RecursionError` raised while reading the body and answer 400 with a fixed sentence; S36 (drop `input` from 422 answers) removes case 2, so do S36 first or together; case 3 is the UTF-8 check in S7.
  - Tests: each of the three bodies gets a 4xx with a fixed body, nothing is stored, and `GET /leads/` still answers 200 afterwards.
  - Done when: tests pass and the mutation check (remove the handler) fails as expected.
  - **Session 6, 2026-11-28**: case 2 (`NaN`, `Infinity`) is fixed by S36 and pinned by a test case there. Left here: case 1 (deep nesting, `RecursionError`) and case 3 (lone surrogate, `UnicodeEncodeError`).
  - Result (backend agent, 2026-11-28):
    - The item's description of case 1 was wrong about the cause. The JSON parser never failed at 5,000 levels. FastAPI's default 422 answer repeated the input, and `jsonable_encoder` (`fastapi/encoders.py`) ran into Python's recursion limit of 1,000 while writing the nested lists back. Measured on a copy without the S36 handler: 500 levels 422, 1,000 and 5,000 levels `RecursionError`. With the S36 handler nothing is written back, so every depth up to about 130,000 levels gets the normal 422.
    - Above that (about 131,200 levels, a 262 KB body, on this machine's 16 MB thread stack) `json.loads` itself raises `RecursionError`. FastAPI already catches every error of the parse step and answers 400 `{"detail": "There was an error parsing the body"}`, with nothing logged at WARNING or above. The depth where 422 turns into 400 depends on the stack size; both are small, fixed 4xx answers.
    - Design: none of the three that were on the table. A `RecursionError` handler would turn a real recursion bug in our own code into "bad request"; catching at the parse step repeats what FastAPI does; a bracket-depth check before parsing means a body-reading middleware for a fault that no longer exists, and belongs to S16 if it is still wanted (sub-point there).
    - Tests (not red before, because the defence was already in place; they are regression tests): `test_deeply_nested_body_is_refused_not_a_crash` (50 levels in `title`; 2,000 levels in `title`, in `tech_stack` and in an unknown key: exact 422 body, nothing stored, `GET /leads/` 200), `test_body_too_deep_for_the_json_parser_gets_a_fixed_400` (1,000,000 levels), `test_deep_body_is_not_parsed_where_no_body_is_expected` (`POST /leads/sync` and `GET /leads/` never read the body).
    - Changed here after the agent's run: the deep cases use 2,000 levels, not 5,000. Twice the depth that caused the crash is enough to prove the point, and it stays far below what the parser can take on a 1 MB thread stack (Windows), so the test does not depend on the machine.
    - Mutation checks (`.venv/tmp/mut/run_s37.py` on a copy, and once more in place at 2,000 levels): S36 handler removed (4 cases fail, `RecursionError`), handler repeats the input (4 fail). Note: the handler-removed run takes up to 90 s, because every failure prints a traceback thousands of frames deep; use `--tb=no`.
    - Case 3 (lone surrogate) is fixed by S36 as well, by the agent's probe: 422 with type `string_unicode` and the text "Invalid value" in `title`, `author`, a tag, `url` and an unknown key name; nothing stored. Before S36 it was `UnicodeEncodeError` while the 422 was written (`starlette/responses.py`). No test pins it yet: S37b.
    - Also seen: raw invalid UTF-8 bytes in a body get FastAPI's 400.

- [x] S37b Regression test: a lone surrogate in a lead gets 422, not 500 (split from S37 on 2026-11-28; done the same day, session 7, by the backend agent: one test with 5 cases in `tests/test_security.py`, no app code; mutation check on a copy; 142 tests pass)
  - Why: `"title": "\ud800"` gave a 500 until S36 (the default 422 could not be encoded). It is fixed as a side effect; without a test, a later change to the 422 handler can bring it back unnoticed.
  - Files: `tests/test_security.py` only.
  - Steps: one parametrised test: the surrogate in `title`, `author`, a tag, `url` and an unknown key name. Send the body as raw bytes (`content=b'{"title": "\\ud800", ...}'`), because the test client cannot encode such a string itself.
  - Tests: each case 422, errors hold only `type`, `loc`, `msg`, type `string_unicode` where a value is refused, nothing stored, `GET /leads/` 200.
  - Done when: the test passes and fails with the S36 handler removed.
  - Result:
    - Test `test_lone_surrogate_is_refused_not_a_crash` with the helper `lone_surrogate(**fields)`, which builds the body as bytes holding the six characters `\ud800` (the test client cannot write a lone surrogate itself).
    - Five cases, each reproduced before it was asserted. Every one answers 422 with exactly one error, type `string_unicode`, message `Invalid value` (the type is not in `PLAIN_ERROR_TYPES`, so it gets the fixed sentence), and `GET /leads/` afterwards is 200 with `[]`. `loc` per case: `title` → `["body", "title"]`; `author` → `["body", "author"]`; second tag → `["body", "tech_stack", 1]`; inside an otherwise valid `https` URL → `["body", "url"]`; as the name of an unknown key → `["body"]`.
    - The unknown-key case was the doubtful one (S36b: key names come back in `loc`, and a surrogate in the answer cannot be written as UTF-8). It holds: a key that is not valid text is refused for the whole body before the unknown-field rule runs, so its name never reaches `loc`.
    - Mutation check, on a copy under `.venv/tmp/mut/s37b/` so the other agent's suite runs were not disturbed: with the `@app.exception_handler(RequestValidationError)` line removed, all 5 cases fail with `UnicodeEncodeError: 'utf-8' codec can't encode character '\ud800'` raised in `starlette/responses.py` (a 500 for a real client). Re-run by the main session: 5 failed.
    - Probed, not in the test: `\udc00` (the other half), `a\ud800b` in `title` and `\ud800` in `source` are refused the same way; a complete pair (`\ud83d\ude00`, one emoji) is accepted and stored, as it should be.
    - This is a regression test: it was green the first time it ran. Its proof is the mutation check.

- [x] S16a (was S16) Request body size limit: a declared size above the limit gets 413 (**confirmed**: a 2 MB body was accepted; split on 2026-11-28, session 7, into S16a to S16d; S16a done the same day by the backend agent: setting `MAX_BODY_BYTES`, middleware `refuse_oversized_bodies`; 8 tests (23 cases) in `tests/test_security.py`; 11 mutation checks; 168 tests pass)
  - Why: uvicorn and FastAPI set no limit, so a client can send a body of any size and the server reads all of it into memory before validation.
  - Files: `app/main.py` (middleware), `app/core/config.py`.
  - Steps: reject when `Content-Length` is above `MAX_BODY_BYTES` (default 65,536) with 413; reject bodies without a valid `Content-Length` on POST.
  - Tests: 70 KB body gives 413; normal body passes.
  - Done when: tests pass.
  - Seen 2026-11-27 after S7a: the field limits refuse a 2 MB title only after the whole body was read and parsed, and the answer is as large as the request (S36). The body limit is still needed to stop the request early.
  - **Docs 2026-11-28** (OWASP Input Validation Cheat Sheet, "Parse Safely, Then Validate"): apply the size limit before the body is buffered or parsed, and limit nesting depth; a schema check after parsing cannot protect a parser that has already run out of memory. This is why S16 comes before the field rules can count as complete, and it covers S37's deep-nesting case.
  - **Session 6, 2026-11-28** (from S37): if a fixed limit on nesting depth is wanted, it belongs here, since this item already has to read the body before parsing: count bracket depth in the raw bytes and refuse above, for example, 64. Today nothing crashes without it: up to about 130,000 levels give 422, deeper bodies give FastAPI's 400. The gain would be less work per request and an answer that does not depend on the stack size.
  - Split (session 7, 2026-11-28): the item held four separate jobs. S16a: refuse a size the client itself declares (done, below). S16b: count the bytes that really arrive, for bodies without a usable `Content-Length`. S16c: the optional nesting depth limit of the line above. S16d: close the connection after a 413.
  - Result of S16a:
    - Setting: `MAX_BODY_BYTES` in `app/core/config.py`, default 65,536, floor 32,768 (`Field(ge=...)`). Why that floor: the fullest lead the field rules allow is about 22 KB in its longest JSON spelling (every character written as two `\uXXXX`), so no mistyped value can make the API refuse a valid lead. A test builds that lead and posts it at the floor.
    - Middleware: `refuse_oversized_bodies` in `app/main.py`. A `Content-Length` that is a plain number above the limit is answered with 413 and the fixed body `{"detail": "Request body too large"}`, on every method and path (also `POST /leads/sync` and `GET /leads/`, which used to accept 2 MB and ignore it, and unknown paths).
    - The body is not read: a test calls the app directly with only a declared length and records whether the app asks for the body. Above the limit it never asks; at the limit it does.
    - Position: innermost of the three layers (it is added first, and the layer added last runs first). So a too-large write from a foreign origin still gets its 403, and the dashboard's browser can read the 413 because the CORS layer adds its headers on the way out. Neither outer layer reads the body, so nothing is lost by running them first. Both other positions were tried as mutations and fail a test.
    - The comparison is done on text, not with `int()`: leading zeros are dropped, then length and digits are compared. A 5,000-digit length is therefore judged (413); `int()` on it would raise, because Python refuses to convert text of more than 4,300 digits.
    - Not judged here, on purpose (S16b): no `Content-Length`, or one that is not a plain number (`abc`, `-1`, `+65537`, an empty value, `65537, 65537`). They pass this check and never cause a 500.
    - Existing tests that changed, each because its body was above 64 KB: the echo test's title went from `"SENT" * 25_000` (100 KB) to `* 15_000` (60 KB), its point (a small answer that repeats nothing) unchanged; `test_body_too_deep_for_the_json_parser_gets_a_fixed_400` raises the limit for itself, with a comment, because at the default the 2 MB body gets 413 and the 32,000 levels that fit in 64 KB are parsed and get 422, so the parser's 400 cannot be reached any more; `test_deep_body_is_not_parsed_where_no_body_is_expected` is now `test_body_is_not_parsed_where_no_body_is_expected` and sends the small broken body `{oops`, its 2 MB case having become the new 413 test. The limit was not raised in `tests/conftest.py`: the suite runs with the real default.
    - New tests, written first: `test_oversized_body_is_refused_on_every_route` (4 routes), `test_body_limit_is_exact` (65,536 passes, 65,537 does not), `test_oversized_body_is_never_read`, `test_oversized_body_keeps_the_origin_rules`, `test_declared_length_is_judged_only_when_it_is_a_plain_number` (8 values), `test_body_limit_defaults_to_64_kb`, `test_body_limit_has_a_floor` (5 values), `test_body_limit_floor_still_fits_the_fullest_lead`. The floor rows and the "is read at the limit" control row were green from the start; the rest were red.
    - Mutation checks, each on its own copy under `.venv/tmp/mut/s16a/`: check removed (9 cases fail); `>` turned into `>=` (3); check after the body read (only the never-read test); comparison through `int()`; leading zeros kept; limit read once at import; both other middleware positions; floor removed; floor lowered; default changed. All 11 caught.
    - Also changed: `tests/conftest.py` pins `MAX_BODY_BYTES=65536`; the Configuration table in `README.md` has a row for it.
    - Limit of this step, stated plainly: it trusts the number the client declares. A client that declares nothing, or sends a chunked body, is not limited yet. That is S16b, and until it is done S16 as a whole is not.
    - **Moved by S16b (same day)**: the function `refuse_oversized_bodies` no longer exists. Its header check lives unchanged in `BodyLimitMiddleware` (`app/core/body_limit.py`), in the same innermost position, so that there is one size rule and not two. Every S16a test passes as written.

- [x] S16b Count the bytes that really arrive: a body without a usable `Content-Length` (split from S16 on 2026-11-28; behaviour **confirmed** by the backend agent in the test client, server behaviour **read**; done the same day, session 7, by the backend agent: `BodyLimitMiddleware` in the new `app/core/body_limit.py`; 4 tests (13 cases) in `tests/test_security.py`; 13 mutation checks; 184 tests pass)
  - Why: S16a judges only a declared size. A chunked body has no `Content-Length`, so it passes unjudged and the route reads all of it. The same holds for a length that is not a plain number, where a server lets one through.
  - Seen 2026-11-28: in the test client, `Content-Length` of `abc`, `-1`, `+65537`, empty, or `65537, 65537` passes the S16a check and the request is answered 200. Parsing headers in-process (no server started) showed that both of uvicorn's HTTP parsers, `httptools` and `h11`, refuse most malformed lengths themselves; `h11` accepts `Content-Length` together with `Transfer-Encoding: chunked`.
  - Files: `app/main.py`, `tests/test_security.py`.
  - Steps: wrap the ASGI `receive` call and add up the `body` bytes of each `http.request` message; once the sum passes `MAX_BODY_BYTES`, stop reading and answer 413 with the same fixed sentence. This needs a plain ASGI middleware (a class with `__call__(scope, receive, send)`): the `@app.middleware("http")` form used so far cannot reliably stop a body in mid-stream. Keep S16a's header check as the cheap first test, in the same place, so there is one size rule and not two. Decide where the new layer sits relative to the origin check and CORS, and keep S16a's answers: foreign origin 403, allowed origin can read the 413.
  - Tests: call the app directly, as `test_oversized_body_is_never_read` does: a body sent in several `more_body` pieces with no `Content-Length` gets 413 once the limit is passed, and no further piece is asked for; a chunked body under the limit works; a declared small length with a larger real body gets 413; a normal request is untouched.
  - Done when: tests pass and the mutation checks (no counting; counting but no stop) fail as expected.
  - If it grows: the case "the 413 comes after the route has started to answer" can be split off.
  - Result:
    - New module `app/core/body_limit.py`: class `BodyLimitMiddleware` (a plain ASGI layer: it is called with `scope`, `receive`, `send`) and the exception `BodyTooLarge`. `app/main.py` adds it with one `add_middleware` line, first, so it is still the innermost layer.
    - One rule: S16a's header check moved into the class unchanged, and its old function was removed. One fixed sentence, one setting read for each request, one place. A declared length above the limit is still refused without asking for the body at all.
    - Counting: the layer hands the app a `receive` of its own that adds up the bytes of each piece. When the sum passes `MAX_BODY_BYTES` it raises `BodyTooLarge` into whoever is reading, so no further piece is asked for. In the tests a 128 KB body in 16 KB pieces is stopped at piece 5 of 8.
    - No declared length is believed as a reason to accept: `Content-Length: 10` in front of 128 KB, `abc`, `-1` and no header at all are all counted and get 413. Exactly 65,536 bytes in pieces is accepted.
    - How the stop becomes a 413: FastAPI reads the body inside a catch-all that turns any unknown error into its own 400 "There was an error parsing the body". The layer therefore also wraps `send`: once the limit has been passed, whatever answer the app makes is dropped, and the layer sends the 413 itself. A mutation that lets the app's 400 through fails a test.
    - Origin rules kept: a foreign origin's oversized chunked write gets 403 and not one piece is asked for; an allowed origin's 413 carries the CORS header.
    - Routes that read no body (`POST /leads/sync`, `GET /leads/`): an oversized undeclared body is simply never asked for, and the answer is the normal 200. Accepted: nothing is buffered by the app. What the server does with the unread bytes is S16d.
    - Too late for a 413: if a route had already begun its answer when the limit is passed, the reading still stops, no second answer is appended, and the error goes on to the server (which ends the connection) unless the route catches it. No route here answers before reading; two cases pin the behaviour with a small stand-in app.
    - Tests, written first: `test_body_is_counted_as_it_arrives` (8 cases), `test_undeclared_body_is_left_unread_where_none_is_expected` (2), `test_counted_body_keeps_the_origin_rules`, `test_limit_passed_after_the_answer_began_cannot_become_a_413` (2). Helper `call_app(body_pieces, headers, method, path, target)` calls the app the way a server does, one piece per `receive`, and reports status, headers, how many pieces were asked for and any error. 8 cases were red first; the accept rows and the unread-route rows are controls that were green from the start. No existing test changed.
    - Mutation checks, each on its own copy under `.venv/tmp/mut/s16b/`, all 13 caught: no counting; counting without stopping; `>=` on the count; limit read at import; `>=` on the declared check; declared check removed; a plain declared length believed; the app's 400 not dropped; no 413 after the stop; late error swallowed; 413 sent while already answering; both other middleware positions.
    - Not covered: nothing was run on a real server (every check is a direct ASGI call; Q15). A body that arrives very slowly has no time limit (new item S16e). The unread remainder after a refusal (S16d). The depth limit (S16c).

- [ ] S16c Optional: a fixed limit on JSON nesting depth (split from S16 on 2026-11-28; only if the owner wants it)
  - Why: see the "Session 6" line on S16a. Nothing crashes without it. With the 64 KB limit a body can hold at most about 32,000 levels, which is parsed and answered 422. The gain would be less work per refused request and an answer that does not depend on the stack size.
  - Files: `app/main.py`, `tests/test_security.py`.
  - Steps: after S16b (which already holds the raw bytes as they arrive): count bracket depth outside strings in the raw body and refuse above a fixed depth, for example 64, with a fixed 400 or 422. Mind brackets inside strings and escaped quotes.
  - Tests: depth 64 passes the check, 65 is refused; brackets inside a string do not count; nothing stored.
  - Done when: tests pass. Not started until the owner says it is wanted.

- [x] S16d After a 413 the server still receives the rest of the body (split from S16 on 2026-11-28; **read** in uvicorn's source by the backend agent, then **confirmed** by driving uvicorn's HTTP classes without a socket; done the same day, session 7, by the backend agent: `Connection: close` on the 413; 1 test (5 cases) in `tests/test_security.py`; 4 mutation checks; 193 tests pass)
  - Why: the app does not read an oversized body, but uvicorn then drains and discards what the client goes on sending, so the bytes still cross the network and occupy the connection. They are not kept in memory. A `Connection: close` header on the 413 tells the server to close instead.
  - Files: `app/core/body_limit.py` (where the 413 is sent since S16b), `tests/test_security.py`.
  - Steps: first confirm the behaviour, offline: read the installed `uvicorn` code for what it does when a response is complete before the request body (both parsers), and write down file and line. Then add `Connection: close` to the 413 answer if that is what stops the drain. No real server is started for this in the suite.
  - Tests: the 413 answer carries `Connection: close`; other answers do not.
  - Done when: the finding is written in the journal with file and line, and the test passes. Whether a real client is cut off is a point for Q15 (needs a running server).
  - **Session 7, 2026-11-28** (from S16b, **read** by the backend agent, not run): the same applies to routes that never read the body. An oversized body sent to `GET /leads/` is answered 200 and never asked for by the app; uvicorn keeps about 64 KB of it in its own buffer and then drains the rest. Decide here whether such a request should be closed too.
  - Result:
    - Facts first, from the installed uvicorn 0.54 (`.venv/lib/python3.15/site-packages/uvicorn/protocols/http/`). "Run" means the protocol class was driven in-process with a stand-in for the network connection: no socket, no server, no network. Probe kept at `.venv/tmp/s16d/test_probe_s16d.py`.
      - Without the header, `httptools_impl.py`: when the answer is complete the server resumes reading (`on_response_complete`, line 337) and takes in and discards the rest of the body (`on_body`, line 314). Run: after the 413, 655,360 of 655,360 further bytes were taken in, connection still open.
      - Without the header, `h11_impl.py`: the same (`handle_events`, line 263; reading resumes at line 329). Run.
      - Worse than expected, both: each arriving piece cancels the idle (keep-alive) timer (`httptools_impl.py` line 171, `h11_impl.py` line 173), and the timer is set again only when an answer completes (lines 345 and 326). Run: after the refused body the connection has no idle timer at all. So a refused upload could be continued for as long as the client liked.
      - With `Connection: close`, `httptools_impl.py`: sending the header switches keep-alive off (lines 510 to 511), and the connection is closed when the answer is complete (lines 559 to 560). Run: 0 further bytes taken in.
      - With `Connection: close`, `h11_impl.py`: closed at lines 517 to 519. Run. That the `h11` library itself marks the connection as must-close (`h11/_connection.py` lines 305 to 308) is read only.
      - Lines 510 to 511, 559 to 560 and 517 to 519 were read again by the main session and say what is claimed.
    - Change: one argument. The single 413 in `app/core/body_limit.py` is built with `headers={"Connection": "close"}`. Because S16b left exactly one place that makes this answer, both ways of getting there (declared too large, counted too large) are covered by the one line.
    - Test: `test_only_the_413_closes_the_connection`, 5 cases: the declared 413 and the counted 413 carry `Connection: close`; a 200, a 422 and the foreign-origin 403 do not. The two 413 cases were red first.
    - Mutation checks on copies under `.venv/tmp/mut/s16d/`, all caught: header removed (2 cases fail); only when declared (1); only when counted (1); `keep-alive` in its place (2).
    - Not covered here: answers other than the 413 that are sent while a body is still unread (new item S16f). Only a real server can show whether the client receives the 413 before the connection is reset, what happens to bytes already queued, and how a proxy in front behaves (Q15).
    - **Moved by S16f (same day)**: the 413 no longer sets the header itself. The layer's `send` wrapper adds `Connection: close` to any answer that starts while the body is unread, and the 413 and the 408 go through it. `test_only_the_413_closes_the_connection` passes as written.

- [x] S16e A body that arrives very slowly has no time limit (split from S16 on 2026-11-28, noted by the backend agent; **confirmed** by driving uvicorn's HTTP classes without a socket; done the same day, session 7, by the backend agent: setting `BODY_TIMEOUT_SECONDS`, one deadline for the whole body in `BodyLimitMiddleware`, fixed 408; 6 tests (11 cases) in `tests/test_security.py`; 14 mutation checks; 208 tests pass)
  - Why: the size limit counts bytes, not time. A client that sends one byte a minute stays under 64 KB for weeks and holds a connection (and, on `POST /leads/`, a waiting request) the whole time. A handful of such clients can use up the server's connections.
  - Files: `README.md` (how to run), perhaps `app/core/body_limit.py`; `tests/test_security.py`.
  - Steps: first find out, offline, what the installed uvicorn offers (`.venv/bin/uvicorn --help`: keep-alive timeout, connection limit; whether any of it covers a slow request body) and write it down. Then choose: a time limit around the body read in `BodyLimitMiddleware` (a deadline for the whole body, answered 408), or a run-command recommendation, or both. Belongs with the bind-address advice of S17 and the server flags noted on S10.
  - Tests: if a deadline is added: with a stub clock or a `receive` that never returns, the request ends with 408 after the deadline and nothing is stored; a normal request is untouched.
  - Done when: the finding is in the journal and the chosen step is done. Small tool on one machine: low priority; it matters once the API is reachable by others.
  - Result:
    - Facts first, from the installed uvicorn 0.54 ("run" = protocol classes driven with a stand-in connection, no socket):
      - uvicorn has one timer only, the keep-alive timer. It is set only after an answer is complete (`httptools_impl.py` line 345, `h11_impl.py` line 326) and cancelled by any arriving bytes (lines 171 and 173). Run: with nothing sent, with half the headers sent, and with a stalled body, no timer is pending and the request simply waits.
      - `receive` waits without limit (`httptools_impl.py` line 574, `h11_impl.py` line 532). Read, and it matches the run.
      - `--limit-concurrency` (not set by default, `config.py` line 230) answers 503 once the cap is reached (`httptools_impl.py` lines 268 to 271, `h11_impl.py` lines 228 to 231) but ends no connection. Read.
      - `--timeout-keep-alive`, `--timeout-graceful-shutdown`, `--backlog`, `--limit-max-requests` and `--h11-max-incomplete-event-size` do not time a body. Read.
      - So nothing in the server covers a slow body, and the deadline was built.
    - Setting: `BODY_TIMEOUT_SECONDS` in `app/core/config.py`, default 30, floor 5. Thirty seconds lets a full 64 KB body through at 17 kbit/s (a poor mobile line); a lead of a few kilobytes needs a fraction of it. The floor leaves time for lost packets to be sent again. Pinned in `tests/conftest.py`; one row in the README configuration table.
    - Deadline: one for the whole body, set at the first read. Each read may wait only for what is left of it. A deadline per piece is exactly what one byte a minute defeats; the test with five pieces 12 s apart is ended at 30 s although no single wait is long.
    - Answer: 408 with the fixed body `{"detail": "Request body took too long"}` and `Connection: close`, made in the same single place as the 413. `BodyTooLarge` and the new `BodyTooSlow` share the base `BodyRefused`; the app's own answer after either stop is dropped as before.
    - The waiting read is cancelled and no task is left behind (asserted). Once the last piece has been read the deadline is over: a later wait on `receive` is a wait for the client to hang up and is not timed.
    - Clock: the deadline uses the event loop's time. In tests `call_app(..., waits=[...])` runs the request on a loop whose clock jumps to the next timer, so a 30 s deadline is tested in milliseconds and no test sleeps. `waits` holds the seconds before each piece (`None` = never). No existing test changed.
    - Tests: `test_body_that_takes_too_long_is_ended` (stalls after the first piece; never sends anything; 12 s per piece), `test_body_deadline_is_read_for_each_request`, `test_slow_body_inside_the_deadline_is_read_to_its_end`, `test_body_deadline_ends_with_the_body`, `test_body_deadline_defaults_to_30_seconds`, `test_body_deadline_has_a_floor`. 5 cases were red first; the others are controls and floor rows.
    - Mutation checks on copies under `.venv/tmp/mut/s16e/`: all 14 caught, none hung. Among them: no deadline; a new deadline per piece; header, sentence or status changed; setting read at import.
    - With the real protocol classes and a 0.2 s deadline (probe, no socket): the 408 was written and the connection closed.
    - What the deadline does not cover: a route that never reads the body (S16f); time before the first read, that is headers that arrive slowly or a connection that says nothing (new item S16g); a client that reads the answer slowly. Only a real server can show whether a real client receives the 408 and how a proxy's own timeouts interact (Q15).

- [x] S16f Other answers sent before the body was read leave the connection open to the rest of it (split from S16d on 2026-11-28; **confirmed** for `GET /leads/` by the backend agent without a socket, **read** for the others; done the same day, session 7, by the backend agent: one rule in the `send` wrapper of `BodyLimitMiddleware`; 3 tests (19 cases) in `tests/test_security.py`; 12 mutation checks; 230 tests pass. The foreign-origin 403 was split off as S16h)
  - Why: S16d closes the connection after a 413. The same server behaviour applies to every answer that is sent while request body is still arriving: the rest is taken in and discarded, and the connection has no idle timer meanwhile. Seen: a chunked oversized body to `GET /leads/` gets its normal 200, then all of the rest is taken in on an open connection. By reading, the same holds for `POST /leads/sync` (which reads no body) and for the foreign-origin 403 (sent before the body is looked at).
  - Files: `app/core/body_limit.py`, `app/main.py` (the 403 is sent by `reject_foreign_origin_writes`, outside the body-limit layer), `tests/test_security.py`.
  - Steps: in `BodyLimitMiddleware`, when an answer starts and the request body has not been read to its end, add `Connection: close` to that answer. "Not read to its end" needs care: a request with no body at all (an ordinary GET) must not be closed, or every page load would open a new connection; look at what the first `receive` would return, or at `Content-Length` and `Transfer-Encoding`, and decide. The 403 comes from a layer outside this one: either move the rule to the outermost position for this purpose, or add the header there as well; say which and why.
  - Tests: with `call_app`: a body-carrying request to a route that reads nothing gets `Connection: close`; a GET without a body does not; a `POST /leads/` whose body was read in full does not; the foreign-origin 403 with a body does.
  - Done when: tests pass and the mutation checks (rule removed; rule applied to body-less requests) fail as expected.
  - If it grows: the 403 part can be split off.
  - **Session 7, 2026-11-28** (from S16e): the layer now makes two refusals, 413 and 408, both with `Connection: close`, in one place. Whatever this item adds should go through that same place.
  - Result:
    - Where: `send_closing_if_unread` in `app/core/body_limit.py`. When an answer starts and the body has not been read to its end, the answer's `Connection` header is set to `close` (an existing one is replaced, not doubled). The 413 and the 408 are sent through the same function and no longer set the header themselves: one place decides about closing.
    - The rule, row by row:

      | Request | Connection | Why this is safe |
      |---|---|---|
      | Neither `Content-Length` nor `Transfer-Encoding` | kept | HTTP gives such a request no body |
      | `Content-Length` of plain zero (`0`, `00`) | kept | nothing can follow |
      | Body read to its last piece | kept | nothing is left to arrive |
      | `Transfer-Encoding` present, alone or with a length, unread | closed | the length is unknown; the server follows `chunked` |
      | Positive `Content-Length`, unread, however small | closed | the layer cannot know that it has arrived |
      | Length that is empty or not a number, unread | closed | unsure, so close |
      | A read was started but not finished, whatever the headers | closed | covers the 413, the 408 and a body read in part |

    - What stays as it was: the dashboard's own requests. A plain `GET /leads/` and the body-less `POST /leads/sync` have neither header (or a length of zero) and keep their connection, so page loads and syncs do not reconnect.
    - The price, accepted: an honest client that sends a small body to a route that ignores it now reconnects each time. The rule could not tell that case from a large body that is still on its way, and closing too often costs one reconnect while closing too rarely leaves the drain open.
    - Tests: `test_answer_closes_the_connection_only_while_a_body_is_unread` (15 rows: the table, `GET /leads/`, `POST /leads/sync`, the fully read 200 and 422, both 413s), `test_slow_body_refusal_closes_the_connection_once`, `test_answer_after_part_of_the_body_closes_with_one_header` (3 cases). 8 cases were red first; the rest are controls. No existing test changed; the `call_app` result gained `.connection`, the list of `Connection` values, so "exactly one" can be asserted.
    - Mutation checks on copies under `.venv/tmp/mut/s16f/`: all 12 caught, among them: rule removed; rule applied to body-less requests; rule not applied to a body read in part; header doubled.
    - Confirmed without a socket, both protocol classes (run): `GET /leads/` with a chunked body, and with a declared 32,768-byte body, gets 200 with the header, the connection is closed, and 0 further bytes are taken in (before this change the chunked case took in all 655,360). `GET /leads/` with no body: no header, connection open, keep-alive timer set.
    - Not covered: answers made by layers outside this one, that is the foreign-origin 403 (new item S16h) and CORS preflight answers (a preflight has no body). What a real client sees when the connection closes is still unshown (Q15).

- [x] S16g Nothing ends a connection that is slow before the body: slow headers, or a connection that sends nothing (split from S16e on 2026-11-28; **confirmed** by the backend agent without a socket; done 2026-11-28 in session 8 by the backend agent: three points of run advice in the README, one test; the item's own claim about `--limit-concurrency` corrected)
  - Why: the body deadline of S16e starts at the first read. Before that the app has not been called at all, so nothing in the app can time it, and uvicorn has no timer for it either: a client that opens connections and sends half a header line, or nothing, holds each one open without limit.
  - Seen: with uvicorn's protocol classes driven directly, no timer is pending while headers are incomplete or the connection is silent.
  - Files: `README.md` (how to run), `tests/` only if a check of the README text is wanted.
  - Steps: this is the server's and the proxy's job, not the app's. Write the run advice into the README: `--limit-concurrency N` so that a flood of held connections gets 503 instead of using everything up (it ends none of them); a reverse proxy in front for anything reachable from outside one machine, since proxies time headers. Keep it together with the bind-address advice of S17 (listen on `127.0.0.1`), which already removes most of the exposure for a tool used on one machine.
  - Tests: none needed for advice; if S17 adds a test that the README names `127.0.0.1`, extend it.
  - Done when: the README section exists. Low priority while the API listens on one machine only.
  - Result (session 8, 2026-11-28):
    - README, section "3. Run the API Engine", six lines under the kept `uvicorn app.main:app --reload` block: uvicorn listens on `127.0.0.1` by default; do not pass `--host 0.0.0.0` (no login); add `--limit-concurrency 20`; put a reverse proxy in front of anything reachable from another machine. No file under `app/` changed.
    - Correction to the steps above, from the installed source (`uvicorn/protocols/http/httptools_impl.py` line 268, `h11_impl.py` line 228, the same test in both): the limit is checked only when a request's headers are complete; it compares the number of open connections (the asking one included) and of running request tasks with the limit, using `>=`; a request over it gets 503 with `Connection: close` and the app is not called. So the option refuses requests, not connections. A connection that is silent or stuck in its headers is never refused and never closed, and it counts against everyone else: while held connections fill the limit, the owner's dashboard gets 503 too. The README says exactly that. What the option does give: a flood cannot pile work onto the app.
    - Why 20: an idle keep-alive connection counts for 5 seconds (the `--timeout-keep-alive` default), so a small number could lock out the one real user; 20 is far above what one dashboard opens.
    - Trade-off, for the owner to know: with the limit, 20 held connections make the dashboard answer 503 until they go; without it the dashboard keeps working until memory or file handles run out. On `127.0.0.1` only local programs can hold connections, so the limit is cheap insurance there; the real answer for a reachable API is the proxy.
    - Probe without a socket (`.venv/tmp/mut/s16g/tests/test_probe_limit.py`, in the copy only; limit 3, both HTTP classes): with 2 connections open a request gets 200, with 3 it gets 503 and is closed; the held connections (one silent, one with half a header line) were not closed, not answered and had no timer.
    - Test: `test_readme_run_advice_names_only_real_uvicorn_options` in `tests/test_security.py`: every `--option` named in the run section or on a `uvicorn` command line of the README must be an option of the installed uvicorn (its click command, `from uvicorn.main import main`; `import uvicorn.main` gives a different object); the section must name `--reload`, `--host`, `--limit-concurrency`, `127.0.0.1` and "reverse proxy"; `0.0.0.0` must be mentioned in the section and must not stand on any command line.
    - Mutations on a copy under `.venv/tmp/mut/s16g/` (the misspelling repeated by the main session): advice removed; `--limit-concurency`; an invented `--timeout-header 10` on the command; `--host 0.0.0.0` on the command; "reverse proxy" changed to "proxy". The test failed each time.
    - Not confirmable offline, and worded accordingly: that a given proxy times slow headers and silent connections. The README asks for "a proxy with time limits for both" and names no product and no numbers.
    - Seen and left alone: uvicorn 0.54 ships a third HTTP class, `zttp`, whose chooser between HTTP/1.1 and HTTP/2 does time a silent new connection. The `zttp` package is not installed and is not the default, so the README does not mention it.
    - Suite: 242 passed.

- [x] S16h The foreign-origin 403 leaves the connection open to the rest of the body (split from S16f on 2026-11-28; **read**, by the backend agent; done 2026-11-28 in session 8 by the backend agent: the 403 carries `Connection: close`; 2 new tests (8 cases), one changed row; mutation and no-socket check seen)
  - Why: `reject_foreign_origin_writes` sits outside the body-limit layer and answers 403 before that layer is reached, so the closing rule of S16f never sees this answer. A page on another site can therefore still make the browser upload a large or endless body to the API: the 403 goes out, and the server takes in the rest with no idle timer.
  - Files: `app/main.py` (`reject_foreign_origin_writes`), `tests/test_security.py`.
  - Steps: add `headers={"Connection": "close"}` to the 403's `JSONResponse`. It then closes for every refused foreign write, with or without a body; that is fine, a refused origin gains nothing from a kept connection. Do not move the layers.
  - Tests: with `call_app`: a foreign-origin write gets 403 with exactly one `Connection: close` and no piece asked for; an allowed origin's ordinary request keeps its connection. Extend `test_only_the_413_closes_the_connection`, whose 403 row now expects the header, and say so.
  - Done when: tests pass and a mutation (header removed) fails. Confirm with the no-socket method that no further bytes are taken in.
  - Result (session 8, 2026-11-28):
    - Code: `reject_foreign_origin_writes` in `app/main.py` returns the 403 with `headers={"Connection": "close"}` and a comment that says why (this answer never reaches the body-limit layer). The order of the layers is unchanged: the origin check stays outermost, so a refused site's body is never asked for.
    - Tests in `tests/test_security.py`: `test_refused_foreign_write_closes_the_connection_and_reads_nothing` (5 cases: chunked 128 KB body, declared 100 bytes, declared oversize, POST without a body, DELETE without a body; each 403, no piece asked for, exactly one `close`, nothing stored) and `test_allowed_origin_and_safe_methods_keep_their_connection` (3 cases: allowed POST with a body, allowed GET, foreign GET; each 200 and no `Connection` header). The sync route is kept out of both on purpose, so that no mutation can let a test reach GitHub.
    - Changed pin, said openly: the 403 row of `test_only_the_413_closes_the_connection` now expects the header, and the test is renamed `test_only_the_413_and_the_foreign_403_close_the_connection`, because the old name had become false. Older entries in these docs still use the old name; they are history and stay as written. The new name still leaves out the 408, which closes too (pinned by the S16e tests); that was so before this item.
    - Trade-off accepted: a refused foreign write closes even when it has no body. A refused origin gains nothing from a kept connection, and one rule without a condition is harder to get wrong than a copy of the has-a-body rule in a second place.
    - Mutation (header removed, on a copy under `.venv/tmp/mut/s16h/`, re-run by the main session): 6 failed, the changed row and the 5 refused-write cases; the 3 keep-alive cases stay green, as they should.
    - No-socket check (probe `.venv/tmp/mut/s16h/tests/test_probe_403.py`, in the copy only): uvicorn 0.54's `HttpToolsProtocol` and `H11Protocol` driven with a stand-in transport, a foreign POST followed by 160 pieces of 64 KB, chunked and with a declared length. Without the header both answer 403, keep the transport open and take in all of about 10.5 MB (discarded), and the keep-alive timer set at the answer is cancelled by the first further piece. With the header both close the transport when the answer completes, take in nothing more and set no timer. The probe assumes that a closed real transport delivers no more data; a real client against a real server is still a point for Q15.
    - Suite: 240 passed.

- [x] S4a (was S4) GitHub client has no timeout of its own, and network errors are not wrapped (**read**; done 2026-11-28 in session 8 by the backend agent: `TIMEOUT_SECONDS = 10`, fixed `ProviderError`; 4 tests (9 cases); 5 mutations seen; split on 2026-11-28, session 8, into S4a to S4d because the original item held four separate jobs; the lines below are the original item and its notes, and S4a takes only the timeout and the error wrapping from them)
  - Scope of S4a: `aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=10))` in `app/services/github.py`; a timeout and any `aiohttp.ClientError` become `ProviderError` with a fixed message (no URL, no text from outside). Tests: the fake session records the timeout; a timeout and a connection error raise `ProviderError`, the route answers its fixed 502 and the job ends quietly; the outside error's text is in no message. Done when: tests pass and mutations (no timeout; no wrapping) fail. Headers, token and size cap are S4b, S4c and S4d below.
  - Result (session 8, 2026-11-28):
    - Code in `app/services/github.py` (77 lines now): constants `TIMEOUT_SECONDS = 10` and `REQUEST_FAILED = "GitHub request failed"`; the session is opened with `timeout=aiohttp.ClientTimeout(total=TIMEOUT_SECONDS)`; the whole request sits in one `try`, and `except (aiohttp.ClientError, asyncio.TimeoutError) as error: raise ProviderError(REQUEST_FAILED) from error`. The existing block only moved four spaces to the right (`git diff -w` shows just the new lines). `app/api/leads.py`, `app/services/automation.py` and `tests/conftest.py` are unchanged.
    - Found on the way: aiohttp's total timeout raises a bare `asyncio.TimeoutError`, which is not an `aiohttp.ClientError`, so both are named. A mutation that drops the second name fails the two timeout cases.
    - Decisions: a constant, not a setting (one number nobody needs to tune; a setting would need a floor, a conftest pin and a README row); the message is fixed and holds nothing from outside, the original error is chained as the cause, so the route's `logger.exception` still writes it to the server log and the job's `print` shows only "Background Task Failed: GitHub request failed"; a total of 10 s covers connecting and reading the whole answer.
    - What the shorter limit buys beside the sync button: with `max_instances=1` a hung fetch used to hold the job's only run for up to 300 s (see B14); now for at most 10.
    - Tests in `tests/test_security.py` (fixture `broken_github`: a timeout, a connection error with a recognisable text, an error while reading the answer): `test_github_session_has_a_ten_second_limit`; `test_network_error_becomes_a_fixed_provider_error` (3 cases: exact type, exact message, the original as cause); `test_network_error_text_reaches_the_log_only` (3 cases: the route's fixed 502, the text in the log, the job returns and prints none of it); `test_github_refusals_are_not_wrapped_again` (2 cases: the 500 and the 429 come out with the types and messages they had; this was not pinned before). No existing expectation changed.
    - Mutations on a copy under `.venv/tmp/mut/s4a/` (the first two repeated by the main session): timeout argument removed (1 failed); wrapping removed (6); the original text put into the message (6); `asyncio.TimeoutError` not caught (2); cause dropped (6).
    - Left alone, written into S4d: errors that are not `ClientError` (a broken JSON body, a bad encoding, an empty body) are not wrapped. Written into S4c: the cause line in the server log holds the full search URL.
    - Suite: 253 passed.
  - Why: `aiohttp.ClientSession()` with defaults can hang for 5 minutes; GitHub asks for a `User-Agent`; 403/429 rate limits are reported as a generic failure.
  - Files: `app/services/github.py`, `app/core/config.py`.
  - Steps: `ClientTimeout(total=10)`, `Accept: application/vnd.github+json` and `User-Agent` headers, optional `GITHUB_TOKEN` as `SecretStr` sent as `Authorization: Bearer`, `X-GitHub-Api-Version` header, `allow_redirects=False`, TLS checks left on, wrap `aiohttp.ClientError` and timeouts in `ProviderError`. **Tester** confirmed the effective timeout today is aiohttp's default (`total=300`, `sock_connect=30`), so a stalled GitHub can hold the sync button for five minutes. (The 403/429 mapping to `RateLimitError` was done with S2.)
  - **Second tester**: confirmed that `ClientSession()` is called with no arguments and `get` only with `params`. By reading only: the size of GitHub's answer is not capped. Added step: refuse an answer whose `Content-Length` is above a fixed limit (for example 1 MB) and read at most that many bytes before parsing; one test with an oversized fake answer raising `ProviderError`.
  - Tests: the fake session records its kwargs (timeout, headers, no redirect); a timeout raises `ProviderError`; the token never appears in `repr(settings)` or in any raised message.
  - Done when: tests pass.
  - **Recommendation** (2026-11-27, session 3; the owner asked for it to be recorded): the optional `GITHUB_TOKEN` is worth having for the quota alone: search allows 10 requests a minute without a token and 30 with one. Use a fine-grained token with no repository permissions (public read needs none). Conditional requests are the new item Q16.
  - **Review 2026-11-28** (**confirmed**): the long timeout has a second cost. With `max_instances=1`, a fetch that hangs holds the only allowed instance, and scheduled runs that fall due meanwhile are skipped (see B14). Corrected in the fourth pass: not "until the server restarts". aiohttp's default total timeout of 300 s ends the fetch, as this item already said; the reviewer's probe used a job that never returns at all.
  - **Docs 2026-11-28** (aiohttp client quickstart, "Timeouts"): the default is a total of 300 s with a 30 s socket-connect limit; override it per session with `aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=...))`. The title's "no timeout" means "no timeout of its own".

- [x] S4b GitHub requests carry no headers of their own and follow redirects (split from S4 on 2026-11-28, session 8; **read**; done the same day by the backend agent: constant `HEADERS`, `allow_redirects=False`; 2 tests (4 cases); 6 mutations seen)
  - Why: GitHub asks every client for a `User-Agent` and recommends `Accept: application/vnd.github+json` and an `X-GitHub-Api-Version`; aiohttp follows redirects by default, so an answer could come from an address the code never named.
  - Files: `app/services/github.py`, `tests/`.
  - Steps: fixed headers on the session (`User-Agent` naming the project, `Accept`, `X-GitHub-Api-Version`; the version text is to be taken from GitHub's documentation by the main session before the brief, since agents have no network); `allow_redirects=False` on the `get`; a 3xx answer is a `ProviderError`. TLS checks stay at aiohttp's default (on).
  - Tests: the fake session records headers and `allow_redirects`; a 302 from the fake raises `ProviderError`.
  - Done when: tests pass and mutations (a header removed; redirects allowed) fail. After S4a.
  - Result (session 8, 2026-11-28):
    - Read by the main session before the brief, since agents have no network (docs.github.com, "API Versions", 2026-11-28): the header is `X-GitHub-Api-Version`; supported versions are `2026-03-10` (no end date yet) and `2022-11-28` (until 2028-03-10); a request without the header gets `2022-11-28`; an unsupported version is answered `410 Gone`; once a version's support ends, requests without the header fall to the next oldest supported version.
    - Decision: pin `2022-11-28`. It is what the code has been getting without asking, so naming it changes no answer; nobody here has read the breaking changes of `2026-03-10`. The pin turns a silent change of the default in 2028 into a date written next to the constant. Moving on is S4e.
    - Code in `app/services/github.py` (86 lines now): constant `HEADERS` with exactly `Accept: application/vnd.github+json`, `User-Agent: LeadSense`, `X-GitHub-Api-Version: 2022-11-28`, given to the session; `allow_redirects=False` on the `get`. No `ssl` or `verify` argument anywhere, so TLS checks stay on.
    - Seen: a 3xx and a 410 both fall into the existing "status is not 200" branch and leave as a plain `ProviderError` ("Failed to fetch leads from GitHub: 302"); the 410 was tried once in the copy and is not pinned by a test (on S4e). Read in the installed aiohttp (`client_reqrep.py`, `update_auto_headers`): its own `User-Agent` and `Accept: */*` are added only when the header is absent, so ours replace them; it still adds `Accept-Encoding` and `Host`.
    - Tests in `tests/test_security.py`: `test_github_request_names_itself_and_follows_no_redirect` (the whole headers dict is compared, so an extra header fails too; `allow_redirects is False`; the argument names of the session and of the `get` are pinned exactly, which is what fails on `ssl=False`, a proxy or a connector) and `test_redirect_is_refused` (301, 302, 307: plain `ProviderError`, fixed 502 through the route, one request per try, nothing stored). No existing expectation changed. S4c will have to change the headers pin, openly.
    - Mutations on a copy under `.venv/tmp/mut/s4b/` (the fourth repeated by the main session): `User-Agent` removed; version text changed; an extra header; `allow_redirects=False` removed; `ssl=False` on the `get` (1 failed each, the request test); the status check loosened to `>= 400` (3 failed, the redirect cases).
    - Limits, said plainly: the fake cannot follow a redirect, so "redirects allowed" is caught only by the argument check. A 3xx with `Retry-After` is a plain `ProviderError`; only 403 and 429 map to the rate limit.
    - Suite: 259 passed.

- [x] S4c Optional `GITHUB_TOKEN` (split from S4 on 2026-11-28, session 8; **read**; the token itself is the owner's and is never needed for the tests; done 2026-11-28 in session 9 by the backend agent: `GITHUB_TOKEN` as a checked `SecretStr` in `app/core/config.py`, `Authorization: Bearer` added per call in `app/services/github.py`, pinned empty in `tests/conftest.py`, one README row; 7 new tests (27 cases) and one pin widened; 17 mutations seen; 344 tests pass; never tried with a real token)
  - Why: search allows 10 requests a minute without a token and 30 with one (see the recommendation on S4a).
  - Files: `app/core/config.py`, `app/services/github.py`, `tests/conftest.py`, `README.md` (config table).
  - Steps: setting `GITHUB_TOKEN` as `SecretStr`, default none; when set, sent as `Authorization: Bearer`; pinned to empty at the top of `tests/conftest.py`; a README row that says to use a fine-grained token with no repository permissions.
  - Tests: no token gives no `Authorization` header; a fake token is sent; the token is absent from `repr(settings)`, from every raised message and from the log.
  - Done when: tests pass and a mutation (token as plain `str`) fails. After S4b.
  - **Session 8, 2026-11-28** (from S4a): since S4a the original aiohttp error is logged as the cause of the fixed `ProviderError`, and its text holds the full search URL with the keyword. That is harmless today. With a token, add a test that no part of a logged error holds the token: it travels in a header, not in the URL, and that must stay so.
  - Result (session 9, 2026-11-28):
    - Decided by the main session before the brief: empty means no token; the value is checked when the settings are built, not at the first request (ASCII letters, digits, `_` and `-`, whitespace around it stripped, an upper length), because it goes into a header and because a value pasted with quotes or with `Bearer ` in front should fail at start-up and not as a 401 an hour later; the constant `HEADERS` never holds the token, the header is built for each call; the refusal must not repeat the value. No real token was used or looked for: every test uses a made-up text.
    - Code. `app/core/config.py`: `TOKEN_PATTERN = r"[A-Za-z0-9_-]{0,255}"`, `hide_token(value)` (wraps a string in `SecretStr`), `plain_token(secret)` (strips, `re.fullmatch`, a fixed error sentence), and the field `GITHUB_TOKEN: Annotated[SecretStr, AfterValidator(plain_token), BeforeValidator(hide_token)] = SecretStr("")`. `app/services/github.py`: `token = settings.GITHUB_TOKEN.get_secret_value()` at each call, `headers = {**HEADERS, "Authorization": f"Bearer {token}"} if token else HEADERS`. `tests/conftest.py`: `os.environ["GITHUB_TOKEN"] = ""` with the other pins; the agent checked that this beats a value in a `.env` file. `README.md`: one row in the configuration table.
    - What the agent found in pydantic 2.13.5, and the one departure from the brief: a refused value is repeated by pydantic's error in the form the failing check received it (`input_value='...'` in `str` and `repr`, `input` in `.errors()` and `.json()`), with a field validator in "before" mode and in "after" mode alike. The clean form is two validators in a fixed order: the outer one, `hide_token`, runs first and wraps the text, so `plain_token` receives a `SecretStr` and the error shows `input_value=SecretStr('**********')` in all four. Swapped, the value is shown. A comment at the field says so and a test pins the order.
    - Tests (`tests/test_security.py`): `test_no_token_is_set_by_default_or_in_the_tests`, `test_plain_token_is_taken_without_the_whitespace_around_it` (4), `test_token_is_shown_nowhere_in_the_settings` (`repr`, `str`, `model_dump`), `test_token_that_is_not_plain_is_refused_and_not_repeated` (7: a line break, a space, quotes, `Bearer x`, non-ASCII, too long and more), `test_token_goes_to_github_only_and_follows_no_redirect`, `test_response_error_shows_the_token_in_its_repr_only`, `test_token_is_in_no_error_answer_log_or_printed_line` (12 ways a sync can fail, each with a token set: not in the raised message, the 502 or 429, the log or the job's line). The S4b pin was widened openly: `test_github_request_names_itself_and_follows_no_redirect` now runs twice, with the exact headers for no token and for a token, and asserts that `HEADERS` never holds `Authorization`.
    - The case asked about in the brief: an `aiohttp.ClientResponseError` carries the request's headers in `request_info`, and its `repr` shows the `Authorization` line. The logged traceback uses `str`, which does not, and the log stays clean; pinned by its own test. aiohttp itself refuses a header value with a control character (`ValueError`, without the value in its text), a second line behind the start-up check.
    - Mutations on a copy in `.venv/tmp/mut/s4c/` (script `.venv/tmp/mut/s4c_run.py`, baseline 344 passed), failed tests: token as plain `str` 13; header sent when empty 1; token in `HEADERS` at import 13; token added to `HEADERS` at the call 1; no validation 9; no stripping 2; no upper length 1; non-ASCII allowed 1; `re.match` for `fullmatch` 7; validators swapped 7; the check alone in "after" mode 7; alone in "before" mode 7 and 5 errors; no pin in `conftest.py` with a token in the environment 1; no `Bearer` 13; request headers in the error text 6; the cause's `repr` in the error text 7; redirects followed 3. The main session repeated three on a clean copy: validators swapped 7 failed, header sent when empty 1, plain `str` 26 (a cruder edit).
    - Left alone: a wrong or expired token (new item S4g). Not checked by anyone: a real request with a real token, and the README's "30 requests a minute and not 10", which comes from the S4a recommendation and could not be checked offline (Q15).

- [ ] S4g A wrong token is not told apart from any other failure (new on 2026-11-28, session 9, from S4c; **read** by the backend agent)
  - Why: with a token that GitHub refuses (mistyped, expired, revoked) every sync answers the fixed 502, and the log and the job's line say only "Failed to fetch leads from GitHub: 401". Nothing says that the token is the cause, and the scheduled job repeats the same failing request every hour.
  - Files: `app/services/github.py`, perhaps `app/api/leads.py` and `app/services/automation.py`, `tests/test_security.py`.
  - Steps: a 401 while a token is set raises its own `ProviderError` subclass with a fixed sentence that names the setting (`GITHUB_TOKEN was refused by GitHub`), never the token; the route keeps its fixed 502 for the client and logs that sentence. Decide whether the job should stop sending the token after a refusal, or only say so.
  - Tests: a 401 with a token gives the new sentence in the log and the job's line and the token nowhere; a 401 without a token stays as it is.
  - Done when: tests pass and a mutation (no special case) fails. Small; after S4c.

- [x] S4d The size of GitHub's answer is not capped (split from S4 on 2026-11-28, session 8; **second tester**, by reading; done 2026-11-28 in session 9 by the backend agent: `read_answer()` with `MAX_ANSWER_BYTES = 1_000_000` in `app/services/github.py`, the content-type check kept by hand; the fake has a body and no `json()`; 7 tests (26 cases); 15 mutations seen; 288 tests pass)
  - Why: `response.json()` reads whatever arrives. Ten issues are a few hundred kilobytes at most; a broken or hostile answer could be any size.
  - Files: `app/services/github.py`, `tests/conftest.py` (the fake needs a body and a `Content-Length`).
  - Steps: refuse an answer whose `Content-Length` is above a fixed limit (1 MB), and read at most that many bytes before parsing; both give `ProviderError`.
  - Tests: an oversized declared answer and an oversized undeclared one raise `ProviderError`; a normal one passes.
  - Done when: tests pass and mutations fail. After S4a.
  - **Session 8, 2026-11-28** (read in the installed aiohttp 3.14.4 by the backend agent during S4a): what `response.json()` raises today. A wrong content type raises `ContentTypeError`, a `ClientError`, so S4a already turns it into the fixed `ProviderError`. A JSON content type with a broken body raises `json.JSONDecodeError`, a bad encoding `UnicodeDecodeError`, and an empty body makes `json()` return `None`, after which `data.get` raises `AttributeError`; a JSON answer that is not an object, or items of the wrong shape, raise `AttributeError`, `KeyError` or `TypeError` (the item part is S15). None of these is wrapped. They reach the route as its fixed 502 and the job's `print` with their own text, which holds a parse position or one byte, not the URL or the answer. Once this item reads the bytes itself and parses them, give all of them the same fixed `ProviderError`.
  - **Session 9, 2026-11-28, split before the work started** (owner's rule: an item that is too long is split first): this item is now the size cap only: a declared size above the limit is refused unread, and at most the limit is read, in a loop, before parsing. The answer is read as bytes and parsed with `json.loads`, so the content-type check that `response.json()` made must be kept by hand. Wrapping the parse errors named in the note above moved to the new item S4f.
  - Result (session 9, 2026-11-28):
    - Code, all in `app/services/github.py`. Constants `MAX_ANSWER_BYTES = 1_000_000`, `TOO_LARGE = "GitHub answer is too large"`, `READ_BYTES = 65_536`, `JSON_CONTENT_TYPE` (aiohttp's own pattern for `response.json()`), `NOT_JSON = "GitHub answer is not JSON"`. New `read_answer(response)`: a `Content-Length` above the limit is refused before any read; then `response.content.read(min(room, READ_BYTES))` in a loop, with room for the limit plus one byte, so the limit itself passes and one byte more is refused. In `fetch_leads` the content type is checked first (`re.match` on the lowercased header, `NOT_JSON` otherwise), then `json.loads(await read_answer(response))`. `response.json()` is no longer called. Both refusals are plain `ProviderError`s with no cause, so the route answers its fixed 502 and the job prints the fixed sentence.
    - The declared length is compared as text (leading zeros stripped, ASCII digits only, then length and text against the limit's), as in S16a: `response.content_length` in aiohttp is a bare `int(header)`, which raises above 4,300 digits. A declared length that is small, empty, signed, not a number or made of non-ASCII digits is not judged at all: it is never a reason to accept, the bytes are counted.
    - Read in the installed aiohttp 3.14.4 by the agent: the session's total timeout covers reading the body (its timer is cancelled only when the connection is released), so the 10 s of S4a hold for the loop; `StreamReader.read(n)` returns what is buffered, up to `n`, and only an empty result is the end; a refused answer leaves the body unread and aiohttp closes that connection instead of draining it.
    - Compressed answers: GitHub sends gzip, so the declared length is the size on the wire, not the size held. No gap was found: aiohttp decompresses at most 256 KiB per step and pauses the transport at 512 KiB buffered, as long as one read asks for no more than 256 KiB; that is why `READ_BYTES` is 64 KiB and why a test pins `largest_ask <= 2**18`. Probe `.venv/tmp/mut/s4d/gzip_check.py` feeds the real client protocol and parser by hand, no socket: 300 MB of spaces is 291,609 bytes on the wire and is refused after 65,836 wire bytes with about 0.77 MB held by aiohttp. Re-run by the main session.
    - The fake (`tests/conftest.py`): `FakeGitHub` lost `json()`; `fake_github(..., body=...)` takes bytes or an iterable of pieces (an exception among them is raised by the read); headers default to `Content-Type: application/json; charset=utf-8` and no `Content-Length`, a header given as `None` is left out. `content` is a new `FakeBody` per request: each read hands out at most half of the piece at hand and records `handed_out` and `largest_ask`. `broken_github` in `tests/test_security.py` now fails in the middle of the body instead of in `json()`.
    - Tests (`tests/test_security.py`, 7 functions, 26 cases): `test_answer_that_declares_too_much_is_refused_unread` (3; one with 5,000 digits), `test_answer_that_sends_too_much_is_refused_while_it_is_read` (9 declared values; exactly limit plus one byte read out of a 4 MB flood), `test_answer_limit_is_exact` (2), `test_answer_that_arrives_in_pieces_is_put_together` (a cut inside one UTF-8 character), `test_json_answer_is_read` (3), `test_answer_that_is_not_json_is_refused_unread` (5), `test_refused_answer_gets_the_fixed_502_and_nothing_is_stored` (3; route and job).
    - Mutations, on a copy in `.venv/tmp/mut/s4d/` (script `run.py`), each failing tests: no declared check 6, no counting 12, a single read 47, the limit itself refused 12, limit plus one accepted 11, declared `>=` 3, no content-type check 7, declared length through `int()` 2, `re.search` for `re.match` 2, no `.lower()` 2, a small declared length believed 5, the whole limit asked for in one read 10, no `isascii` 2, no `lstrip` 2, back to `response.json()` 51. Each number includes one test that fails in that copy anyway (`test_repo_root_holds_no_python_scripts`, because `run.py` lies in the copy's root). The main session repeated two on its own copy without that file (no declared check: 5 failed; no counting: 11 failed).
    - Departures from the brief, both accepted: the fake takes length and content type through `headers` instead of own arguments; a non-JSON answer gets its own sentence instead of `REQUEST_FAILED`, since nothing failed in the request.
    - Left alone: `application/jsonp` passes the content-type rule, because aiohttp's rule is a prefix match (harmless: the body must still parse as JSON); the text comparison of a declared length now exists twice (here and in `app/core/body_limit.py`), two short copies with different limits.

- [x] S4f A broken answer from GitHub gets the fixed error (split from S4d on 2026-11-28, session 9; **read** by the backend agent in session 8, see the note on S4d; done 2026-11-28 in session 9 by the backend agent: `parse_answer()` and `MALFORMED = "GitHub answer is malformed"` in `app/services/github.py`; 3 new tests (18 cases) and 4 more rows on an existing one; 14 mutations seen; 313 tests pass)
  - Why: after S4d the answer is parsed by the client itself. A body that is not JSON raises `json.JSONDecodeError`, a bad encoding `UnicodeDecodeError`, and a JSON answer that is `null`, a list or a number makes `data.get` raise `AttributeError`. None is a `ProviderError`: the route still answers its fixed 502, but the job prints the error's own text, and a caller that catches `ProviderError` misses them.
  - Files: `app/services/github.py`, `tests/test_security.py`.
  - Steps: wrap the parse in `except ValueError` (both decode errors are `ValueError`s) and refuse an answer that is not a JSON object, both with the fixed `ProviderError`, cause chained. The shape of the single items stays with S15.
  - Tests: a body that is not JSON, one that is not UTF-8, an empty one, and `null`, `[]`, `3` as answers each raise `ProviderError` with the fixed text; a normal answer passes.
  - Done when: tests pass and mutations (no `except`, no object check) fail. After S4d.
  - **Session 9, 2026-11-28** (from S4d, the backend agent): two things changed with S4d and belong here. An empty body now raises `json.JSONDecodeError` (before: `AttributeError`, because aiohttp's `json()` returned `None`). And `json.loads` on bytes accepts UTF-8, UTF-16 and UTF-32 by itself and ignores the `charset` the answer declares, where aiohttp decoded with the declared one; GitHub sends UTF-8, so decide here whether anything but UTF-8 is refused.
  - Result (session 9, 2026-11-28):
    - Decided by the main session before the brief: one fixed sentence; the parse error chained as the cause; the whole answer must be an object whose `items` is a list (an object without `items`, which gave no leads before, is refused now: GitHub's search answer always has the key, and an error object with status 200 should not look like "no issues"); an empty list is a good answer; no rule about encodings, since `json.loads` on bytes takes UTF-8 with or without a byte order mark, UTF-16 and UTF-32, and whatever it yields goes through the same checks. The agent was asked what deep nesting raises here.
    - Code: `parse_answer(body)` in `app/services/github.py`. `json.loads(body)` inside `except (ValueError, RecursionError)`, re-raised as `ProviderError(MALFORMED)` with the cause; then `isinstance(data, dict)` and `isinstance(data.get("items"), list)`, else the same sentence without a cause. `fetch_leads` calls `parse_answer(await read_answer(response))`. The loop over the items is untouched (S15).
    - What `json.loads` raises on up to 1 MB, found by the agent in Python 3.15.2: `JSONDecodeError` (not JSON, cut off, empty) and `UnicodeDecodeError` (bytes in no Unicode encoding), both `ValueError`s; a plain `ValueError` for an integer of more than 4,300 digits, which the brief had not named; and `RecursionError` ("Stack overflow ... while decoding a JSON array") for deep nesting. That last one depends on the stack, not on a fixed depth: about 130,000 levels parse on this machine's 16 MB main thread, 2,000 already overflow a 256 KiB thread; neither crashes the process. `MemoryError` is not caught, on purpose: nothing sensible follows it.
    - Nothing of the answer leaves: a `JSONDecodeError` keeps the whole document in `.doc` and a `UnicodeDecodeError` the bytes in `.object`, but the logged traceback prints only the message (a position, one byte, a digit count). Pinned by a marker text inside four broken bodies that must be absent from the 502, the log and the job's printed line; the agent also swept about 3,000 corrupted bodies and found none in a traceback.
    - Tests (`tests/test_security.py`): `test_answer_that_cannot_be_parsed_gets_the_fixed_error` (6 cases, each with the type of its cause), `test_answer_of_another_shape_gets_the_fixed_error` (9: `null`, `[]`, `7`, a string, `{}`, and `items` as `null`, object, string, number), `test_good_answer_still_passes` (3: a full search answer, no issues, a byte order mark); `test_refused_answer_gets_the_fixed_502_and_nothing_is_stored` got 4 rows (cut off, not UTF-8, number too long, no `items`) and the marker assertion.
    - Departure from the brief, accepted: the deep-nesting case uses 1,000,000 `[`, the most the size limit allows, not 2,000. On a normal stack 2,000 levels parse without error, so they could not show that `RecursionError` is caught; a million overflow every usual stack, and the S37 test already relies on that.
    - Mutations on a copy in `.venv/tmp/mut/s4f/` (script `.venv/tmp/mut/s4f_run.py`), failures beyond the copy's baseline: no `except` 9, no `RecursionError` 1, only `JSONDecodeError` caught 4, no object check 4, no list check 4, a missing `items` accepted 2, no shape check 10, `from None` 6, no `from` 6, the parser's text in the sentence 9, the answer in the sentence 9, the answer in the shape refusal 10, parse errors under `NOT_JSON` 9, an empty `items` refused 16. The copy was taken while the frontend agent was in the middle of its edit, so its baseline had 6 dashboard failures. The main session repeated three on a clean copy: no `RecursionError` 1 failed, no shape check 10, `from None` 6.
    - Left alone, for S15: `json.loads` accepts `NaN`, duplicate keys and lone-surrogate escapes, and these reach the items; the default in `data.get("items", [])` can no longer be used.

- [ ] S4e Move the GitHub client to a newer API version before 2028-03-10 (new on 2026-11-28, session 8, from S4b; **read** in GitHub's documentation)
  - Why: S4b pins `X-GitHub-Api-Version: 2022-11-28`, which GitHub supports until 2028-03-10. After that date a request naming it gets `410 Gone`, which the client turns into the fixed 502 with nothing that says why.
  - Files: `app/services/github.py` (`HEADERS`), `tests/test_security.py` (the headers pin), perhaps `tests/conftest.py` (`issue(...)`) if the shape of a search item changes.
  - Steps: the main session reads the breaking changes of `2026-03-10` (or the newest version then) for the search-issues answer; change the constant and its comment; adjust the fake's item if a field the code reads moved. Add a test that a 410 from the fake is a `ProviderError`, and consider a log line that names the version when a 410 comes.
  - Tests: the headers pin with the new text; a 410 case.
  - Done when: tests pass. Not urgent: more than a year away; needs a network lookup by the main session and, ideally, one real request by the owner (Q15).

- [ ] S15 Treat GitHub's answer as untrusted input (**tester**, **confirmed**)
  - Why: issue titles and logins are written by strangers. Confirmed: one good item plus one bad item saves 0 rows (`user: null`, a missing title, `items: null` and a list instead of an object all fail the whole batch); a 5,000-item answer and a 2 MB title were stored in full; `http://evil.example/phish?x=1` was stored as a "GitHub" lead. A single odd issue blocks all syncing until it leaves the first 10 results.
  - Files: `app/services/github.py`.
  - Steps: require `html_url` to start with `https://github.com/`; cut `title` to 255 chars; `user` may be `null` (author `Unknown`); skip a bad item and log a count; refuse a non-JSON content type; accept at most `per_page` items.
  - Already in place since S34 (2026-11-27): the loop in `fetch_leads` skips an item that raises `ValidationError` and logs a count. Extend that same loop here (`KeyError`, `TypeError`, `AttributeError` for missing or `null` fields); do not add a second one.
  - **Second tester** (confirmed, after S34): `user: null` (`AttributeError`), a missing `title` (`KeyError`) and an item that is not an object, such as a plain string (`TypeError`), each still drop the whole batch: the job saves 0 of 3 and the route answers 502. `http://evil.example/phish` as `html_url` was stored with source `GitHub`. Add the non-object item to the test batch.
  - Tests: a batch with one good item, one `user: null`, one non-GitHub URL and one missing title stores exactly the valid ones.
  - Done when: tests pass.
  - **Review 2026-11-28**: the `html_url` host rule was split off as S41.
  - **Session 9, 2026-11-28** (from S4f, the backend agent): since S4f the answer is known to be an object whose `items` is a list before the loop starts, so the `[]` default in `data.get("items", [])` is dead and can go when the loop is touched here. `json.loads` lets through `NaN` and `Infinity`, duplicate keys (the last wins) and lone-surrogate escapes in strings; all three arrive at the items, so add one of each to this item's test batch. "Refuse a non-JSON content type" in the steps above is done (S4d).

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
  - **Recommendation** (2026-11-27, session 3; the owner asked for it to be recorded): make `/dashboard/` on the API's own port the documented way to open the page. Same origin means the browser needs no CORS for the dashboard, and `CORS_ORIGINS` can shrink to the API's own origins as a safety net. Port 5500 then stays only as a development option.
  - **Review 2026-11-28** (**confirmed**): the automatic slash redirect repeats the `Host` header: `GET /leads` and `POST /leads` with `Host: evil.example` answer `307` with `Location: http://evil.example/leads/`. Only the sender is redirected, so low. The host check of this item closes it; add the case to its tests.
  - **Docs 2026-11-28** (FastAPI "Advanced Middleware"; OWASP Input Validation Cheat Sheet, "Host and Forwarded Headers"): `TrustedHostMiddleware(allowed_hosts=[...])` answers 400 for any other `Host`; do not use `"*"`. OWASP: accept only the host names the application serves and build absolute URLs from configuration, never from the request. Note `www_redirect` defaults to `True`; pass `False`, a localhost tool has no `www` name.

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
  - **Recommendation** (2026-11-27, session 3; the owner asked for it to be recorded): together with S10 this gives most of what the API key (S12) would give for a tool used on one machine: listen on `127.0.0.1` only, refuse unknown `Host` values, refuse foreign origins on writes (done, S14). S12 can stay on hold until the API must be reachable from another machine.
  - **Review 2026-11-28** (**confirmed**): `/docs` loads `cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js` and `/redoc` loads `redoc@2` and Google Fonts, with a floating major version and no integrity value, on an origin that the write check trusts. A changed CDN file would run with full access to the API. One more reason for `docs_url=None, redoc_url=None` unless a setting switches them on.
  - **Session 8, 2026-11-28** (from S16g): the README half of this item is done. The run section now says that uvicorn listens on `127.0.0.1` by default and warns against `--host 0.0.0.0`, and `test_readme_run_advice_names_only_real_uvicorn_options` fails if `0.0.0.0` ever stands on a command line there. Still open here: the setting that switches the three docs paths off, and its tests.
  - **Docs 2026-11-28** (FastAPI reference and "Metadata and Docs URLs"): `FastAPI(docs_url=None, redoc_url=None)` switches the two pages off; `openapi_url=None` switches off the schema and both pages with it. Step for this item: a setting `API_DOCS_ENABLED` (default off) that sets all three.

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
  - **Review 2026-11-28** (**confirmed**): configuration errors print secret values. A `.env` with `GITHUB_TOKEN=ghp_SECRETVALUE123` stops the app with `Extra inputs are not permitted [... input_value='ghp_SECRETVALUE123']` (the unknown-key case of B11, now with a secret in the message). A database URL with a `%` in its password is shown whole in Alembic's `ValueError: invalid interpolation syntax in 'postgresql+asyncpg://lead:S3cr%40tPw@...'` (B13). `repr(settings)` shows the database password. Steps to add here: `SecretStr` for every secret setting, `extra="ignore"` (B11), escape `%` before `set_main_option` (B13); test that the secret is absent from the error text and from `repr(settings)`.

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
  - **Recommendation** (2026-11-27, session 3; the owner asked for it to be recorded): defer the permissions part (it matters on a shared machine). The fixed location is still useful because it removes the "which folder was the server started from" trap noted in B11.
  - **Review 2026-11-28** (**confirmed**): the database file is created with mode `0o644` (readable by every account on the machine), and both `.env` and the default database path are relative, so the same code started from another folder reads another `.env` and opens another database without a word.

- [x] S36 Validation errors send the caller's input back (**confirmed** 2026-11-27, session 2; done 2026-11-28, session 6, by the backend agent: `hide_input_in_validation_errors` in `app/main.py`; 2 tests (8 cases) in `tests/test_security.py`; 6 mutation checks; 124 tests pass)
  - Why: FastAPI's default 422 answer has the keys `type`, `loc`, `msg`, `input` and `ctx`. `input` repeats what the caller sent (for the long-URL test, all 424 characters), and for a bad `keyword` both `msg` and `ctx.pattern` show the server's pattern. Low risk today (the caller only sees their own data), but it grows responses, and it would copy secrets into any client log once a request carries one (the API key of S12).
  - Files: `app/main.py` (one `RequestValidationError` handler); joins S18 (global error handler).
  - Steps: answer 422 with a list of `{type, loc, msg}` only; drop `input` and `ctx`; for a pattern mismatch use a fixed `msg` that does not quote the pattern.
  - **Second tester** (confirmed): a 1 MB invalid URL comes back in a 422 answer of 1,000,142 bytes, so the answer is as large as the request. `NaN` in the input makes building the 422 fail with a 500 (S37, case 2).
  - Tests: a 422 from `POST /leads/` and one from `POST /leads/sync?keyword=...` have exactly the keys `type`, `loc`, `msg`; the sent value and the pattern are absent from the body.
  - Done when: tests pass and the mutation check (remove the handler) fails as expected.
  - Seen 2026-11-27 after S7a: a 2 MB title is now refused with 422, and the 422 answer is 2,020,340 bytes, because it repeats the title. The limit stops the storing, not the echo. Removing `input` from the answer fixes the size as well.
  - Seen 2026-11-28 after S7b: a URL refused for carrying a password is repeated in full, password included, in the `input` field of the 422 answer. It goes only to the sender, who already knows it, but it can end up in a client's or proxy's log. Dropping `input` from the answer covers this too; add `https://user:secret@example.com/` to this item's tests ("secret" not in the answer).
  - Result:
    - One handler for `RequestValidationError`. Every error in the answer has exactly `type`, `loc` and `msg`; `input`, `ctx` and `url` are gone. Status 422 and `loc` are unchanged, so a client can still tell which field was wrong and why.
    - Messages go through an allow-list, `PLAIN_ERROR_TYPES` (15 types this app can produce today, each probed: the text is a fixed sentence or holds only our own limits). Every other type gets the fixed text "Invalid value"; that includes the keyword pattern mismatch, whose built-in text quotes the server's pattern. The stricter option was chosen over "pass everything, special-case the pattern": a new field or a validator that raises `ValueError` would bring a type whose text can quote the input, and it would leak again without anyone touching this handler.
    - Tests, written first: `test_validation_error_names_the_fault_and_repeats_nothing` (7 cases: a 100,000-character title, a URL with a password, an unparsable URL, 21 tags, broken JSON, a bad sync keyword, `NaN`; each asserts the exact body, that the sent text, "secret" and the pattern are absent, and that the answer is under 200 bytes) and `test_unlisted_error_types_get_a_fixed_message`.
    - Mutation checks on a copy (`.venv/tmp/mut/run_s36.py`): handler removed (13 fail), keeps `input` (14), keeps `ctx` (6), pattern message passed through (1), every message passed through (2), one listed type dropped (6).
    - For free: `NaN` and `Infinity` in a body gave 500 before (the default answer could not be written as JSON because it repeated them); now 422. That was case 2 of S37; one test case pins it.
    - One existing test changed: `test_url_without_https_is_refused_and_not_stored` compared the errors after filtering `input` out; it now compares the whole list.
    - Trade-off, accepted: a client that read `input` or `ctx` from a 422 no longer gets them (the dashboard reads neither), and a new error type shows "Invalid value" until someone adds it to the list. That is the safe direction to fail in.
    - Left open: unknown key names still come back in `loc` (S36b).

- [ ] S36b A 422 answer can still be large: unknown key names come back in `loc` (split from S36 on 2026-11-28; **confirmed** by the backend agent's probe)
  - Why: with `extra="forbid"` every unknown key gets its own error, and its name is in `loc`. A body with one 100,000-character key gives an answer of about 100 KB; 5,000 unknown keys give 444 KB. The caller only gets their own text back, so this is about answer size (and what lands in a proxy's log), not about a leak. S16 (body size limit) bounds it from the other side.
  - Files: `app/main.py` (`hide_input_in_validation_errors`), `tests/test_security.py`.
  - Steps: cut string parts of `loc` to a fixed length (for example 64 characters) and return at most a fixed number of errors (for example 20), with nothing else changed.
  - Tests: both bodies above give an answer under a few kilobytes; a short misspelt key such as `titel` is still named in full; a body with 3 errors still lists all 3.
  - Done when: tests pass and the mutation checks (no cut, no cap) fail as expected.
  - **Session 7, 2026-11-28** (from S37b): an unknown key whose name holds a lone surrogate is not named in `loc`; the whole body is refused as `string_unicode` at `["body"]`. So that key cannot break the answer today. When `loc` parts are cut here, cut by characters and add a case whose cut falls between the two halves of an emoji: a careless cut could create a lone surrogate in the answer, which is the S37b crash again.

- [ ] S41 A lead fetched from GitHub must link to `https://github.com/` (**Review 2026-11-28**, **confirmed**; split from S15)
  - Why: the provider stores whatever `html_url` the answer holds. A faked item with `html_url: "https://evil.example/phish"` was stored through `POST /leads/sync` with `source: "GitHub"`, so the dashboard shows a GitHub badge on a link to another site. Needs a wrong or hostile answer (a proxy, a redirect once S4 follows them, a bug at GitHub), so the risk is low, and the check is two lines.
  - Files: `app/services/github.py` (in the item loop, before `LeadCreate`), `tests/test_security.py`.
  - Steps: parse `html_url` once; skip the item (count it with the other skipped ones) unless the scheme is `https` and the host is exactly `github.com`. Keep the rule in the provider, not in `LeadCreate`: it is a fact about this source, a manual lead may link anywhere.
  - Tests: items with `https://evil.example/x`, `http://github.com/x`, `https://github.com.evil.example/x` and `https://github.com@evil.example/x` are skipped and the good neighbour is stored; the log holds the count only.
  - Done when: tests pass and the mutation checks (no host check, `endswith("github.com")`) fail as expected.

- [ ] S42 Database errors raised in the routes carry lead values (**Review 2026-11-28**, **confirmed**)
  - Why: SQLAlchemy puts the statement's parameters into the error text. A duplicate `POST /leads/` raised `IntegrityError ... [parameters: ('SECRET-TITLE\nline2', 'https://example.com/dup', ...)]`, which uvicorn writes to the server log with the traceback. The job already logs only the error type (B2); the routes do not, and any future error path would repeat the leak. `engine.sync_engine.hide_parameters` is `False`.
  - Files: `app/db/session.py` (`create_async_engine(..., hide_parameters=True)`), `tests/conftest.py` if the test engine is built separately (it is: keep both from one options dict, as with `SESSION_OPTIONS`), `tests/test_security.py`.
  - Steps: add the option to the real engine and to the fixture's engine through one shared `ENGINE_OPTIONS`; note the cost in the walkthrough (a failing statement is harder to debug; `DB_ECHO=true` still shows values on purpose).
  - Tests: force an `IntegrityError` (two rows, same URL, straight through a session) and assert the title is not in `str(error)`; the shared-options test from 1.3 is extended to the engine.
  - Done when: tests pass and the mutation check (option removed) fails as expected. B4 (the 500 itself) stays its own item.
  - **Docs 2026-11-28** (SQLAlchemy, `core/engines.rst`): `hide_parameters=True` on `create_engine` keeps parameters out of INFO logging and out of the text of statement errors. Checked on the installed 2.1.3 with an in-memory database: without it the error text holds `[parameters: ('SECRET-TITLE',)]`, with it `[SQL parameters hidden due to hide_parameters=True]`.

- [ ] S40 Invisible and control characters in lead text (**Review 2026-11-28**, **confirmed**)
  - Why: `title`, `source`, `author` and tags accept any character. Stored and returned unchanged: `"\u202eevil\u202c"` (right-to-left override: the dashboard shows the text reversed, the classic `txt.exe` trick), `"\u200b"` alone (a title that looks empty and passes the "not empty" rule of S7a), `"a\x00b\x1b[2J\r\nINJECT"` (NUL, a terminal escape and a new line: these reach any log or terminal that prints a title), `"\u3164"` (Hangul filler, looks blank). The same comes in through a GitHub issue title. Display spoofing and log forging, no code execution: the dashboard escapes HTML.
  - Files: `app/schemas/lead.py` (one validator shared by the text fields and tags), `app/services/github.py` (strip, do not refuse, as with `clip`), `frontend/index.html` (optional: `<bdi>` around titles and authors).
  - Steps: refuse characters of Unicode categories `Cc` and `Cf` (`unicodedata.category`) for manual input with error type `text_has_control_characters`; remove them from GitHub text before validation, so a lead is kept. Decide when started whether `\u3164` and other blank-looking letters (category `Lo`) are worth a list; proposal: no, keep the rule to the two categories.
  - Tests: each value above gives 422 on `POST /leads/` and stores nothing; a title with an emoji and accents passes; a GitHub title with `\u202e` is stored without it.
  - Done when: tests pass and the mutation checks fail as expected. Note the overlap with S37 (lone surrogates) and S20 (log lines).
  - **Docs 2026-11-28** (OWASP Input Validation Cheat Sheet, "Validating Free-form Unicode Text" and "Common Pitfalls"): allow broad Unicode text with a length limit, and do not "clean" input: removing characters can change the meaning. That speaks against the step above that strips control characters from GitHub text. Alternative in line with the cheat sheet: skip such an item, like any other item that fails validation (one bad item costs one item). Decide when started; the refusal for manual input is unaffected.

- [ ] S39 The default CORS allow-list trusts ports that other local projects use (**Review 2026-11-28**, **read**; needs owner decision D7)
  - Why: the defaults in `app/core/config.py` are `127.0.0.1` and `localhost` on ports 5500 and 8000. The origin check on writes (S14) trusts the same list. Port 5500 is the default of the VS Code "Live Server" extension, so any other project the owner previews there, including a cloned repository's HTML, is an allowed origin and may read and write leads. The two 8000 entries allow pages served by the API itself, and the API serves no page except `/docs` (S17). This is the one realistic browser route left to the API; rated medium by the reviewer, the highest of that review.
  - Files: `app/core/config.py`, `README.md` (the dashboard command and the configuration table), `tests/test_security.py` (`defaults` fixture).
  - Steps (after D7): keep exactly one default origin for the dashboard on a port that tools do not pick by default, or none once S10 serves the page from the API (same origin needs no CORS entry). Drop the 8000 entries unless S10 keeps them.
  - Tests: the shipped default list equals the decided value; an origin on port 5500 gets 403 on a write when the default no longer holds it.
  - Done when: tests pass and the README command matches the default.

### Tier 3: supply chain and dashboard

- [x] S38 `aiohttp` 3.14.3 has published security advisories (**Review 2026-11-28**, found by `pip-audit`; done 2026-11-28: pin moved to 3.14.4, `.venv` updated, 92 tests pass, a second audit run reports no advisory for `aiohttp`)
  - Why: `aiohttp` is the one package that talks to the network for the app. `pip-audit` on the frozen `.venv` (78 packages) reported 17 advisories for 3.14.3 (PYSEC-2026-4365 to 4371, 4389, 4391 to 4395, 4397 to 4400), all fixed in 3.14.4. Most concern the `aiohttp` server, which the app does not use. Four touch the client: three about cookies (the app sends none and talks to one host) and one about a response made of many concatenated compressed streams, each decompressed in full (PYSEC-2026-4399, a memory risk from a hostile answer). Real risk here is low; the fix is a patch release.
  - Files: `requirements.txt` (one line; the file is still UTF-16 with CRLF, changed at byte level so nothing else moved: `iconv ... | diff` shows the one line).
  - Checks: `pip install -r requirements-dev.txt` replaced only `aiohttp`; `pip check` reports no broken requirement; full suite 92 passed, also under `-X dev -W error`; second `pip-audit` run: `aiohttp` clean.
  - No new test, on purpose: "no known advisory" cannot be tested offline, and a test that pins the version number would only repeat the pin. The check is the audit command, kept in section 8 of the walkthrough.
  - Left open: `certifi`, `dnspython` and `opentelemetry-api` still have advisories (see S21).

- [ ] S21 Trim and audit dependencies (**read**)
  - Why: `requirements.txt` pins 70 packages; the app imports about 8 of them directly. `sentry-sdk`, `opentelemetry-*`, `fastapi-cloud-cli`, `agent-detector` and others are never used. Every extra package is extra code that runs with the app's rights. The file is also UTF-16 with CRLF, which many tools cannot read or diff.
  - Files: `requirements.txt` (UTF-8, direct dependencies), new `requirements.lock` (full pinned set).
  - Steps: list direct imports, rebuild the venv from the short list, freeze to the lock file, run `pip-audit` once (needs network, so only on the owner's say-so). Look up the unusual pins by hand (`agent-detector`, `detect-installer`, `httpx2`) and confirm each is the intended package (**tester** could not verify them offline).
  - Tests: a test reads `requirements.txt` as UTF-8 and checks every direct import of `app/` is listed.
  - Done when: a fresh venv from the new files passes the suite.
  - **Recommendation** (2026-11-27, session 3; the owner asked for it to be recorded): pull forward. A short UTF-8 list of direct dependencies installs faster (on Python 3.15 five of the 70 packages compile from source, which is why setup takes minutes) and leaves less to audit. Needs network for the rebuild, so only on the owner's say-so.
  - **Review 2026-11-28**: `pip-audit` was run on the frozen `.venv` (78 packages; the owner asked for security tooling). `aiohttp` is fixed (S38). Still reported: `certifi` 2026.7.22 (PYSEC-2026-4320, a root certificate with compromised intermediates, fixed in 2026.10.18), `dnspython` 2.8.0 (2 advisories, fixed in 2.9.2), `opentelemetry-api` 1.45.0 (2 advisories, fixed in 1.45.2). The app imports none of the three (`certifi` comes with `httpx` and `sentry-sdk`, `dnspython` with `email-validator`, `opentelemetry-*` with `fastapi-cloud-cli`), so trimming the list removes two of them and the third is a one-line bump. `bandit` on `app/` and `alembic/` (426 lines): no finding. Commands are in section 8 of the walkthrough.

- [ ] S22 Hash-pinned installs (**read**)
  - Why: version pins alone do not protect against a replaced package file.
  - Files: `requirements.lock`, `README.md`.
  - Steps: generate hashes (`pip hash` or `pip-compile --generate-hashes`), install with `--require-hashes`.
  - Tests: none (install-time check).
  - Done when: install with `--require-hashes` succeeds. After S21.
  - **Recommendation** (2026-11-27, session 3; the owner asked for it to be recorded): defer. Low value for a tool on one laptop that is installed by its owner; revisit if it is ever deployed or installed by CI.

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

- [x] S24 Dashboard link scheme check (**read**; done 2026-11-28, session 6, by the frontend agent: `safeUrl()` in `frontend/index.html`; 3 tests in the new `tests/test_dashboard.py`; Node check with 37 values; 2 mutation checks; 110 tests pass)
  - Why: the page escapes values and uses `rel="noopener noreferrer"` (good), but puts `lead.url` into `href` as it is. The API rejects `javascript:` today; a row written to the database by another path would still be clickable.
  - Files: `frontend/index.html`.
  - Steps: a `safeUrl()` helper that returns `#` unless the value starts with `https://` or `http://`.
  - Tests: no JS test setup exists; check by running the script block in Node with stubs, and add a Python test that the HTML contains `safeUrl(`.
  - Done when: a `javascript:` URL renders as `#`.
  - Result:
    - A lead URL becomes an `href` in two places, both in the row template (the title link and the "View" button). Both read one `url` constant, now `escapeHtml(safeUrl(lead.url))`: validate first, then escape for the attribute.
    - `safeUrl(value)` returns the value only if it is a string that starts with `http://` or `https://` (any letter case) at position 0, otherwise `#`. A strict test on the raw text was chosen over `new URL(value).protocol`: a string that begins with `https://` cannot be turned into another scheme by a browser, while the parser needs a try/catch, accepts ` https://x` and `http:example.com`, and makes the answer depend on the parser's version.
    - Node check (`.venv/tmp/dash/run_s24.js`: the page's last script block run in `vm` with stub `document`, `window` and `fetch`; Node 26.13.1): 4 URLs kept, 33 refused, among them `javascript:alert(1)`, `JAVASCRIPT:`, a leading space, `java<tab>script:`, a leading newline, `data:`, `vbscript:`, `//evil.example/x`, `/relative`, `ftp://`, the empty string, `null`, `undefined`, `42`, arrays and objects. A full row rendered through `loadLeads()` with a `javascript:` URL has `href="#"` on both links (the page before the change had the script URL on both). A URL holding `&"<>'` comes out escaped. For `http(s)` and missing URLs the row HTML is byte for byte the old one, so the look did not change.
    - Tests (`tests/test_dashboard.py`, text checks on the page, all 3 red before the change): `test_safe_url_helper_is_defined`, `test_every_dynamic_href_goes_through_safe_url`, `test_lead_url_is_never_used_raw`.
    - Mutation checks, both restored: one link bypassing `safeUrl` (pytest 2 fail, Node fails); helper returns its input (Node fails; pytest stays green, see the limit below).
    - Limit, written down on purpose: the pytest file reads the page as text. It proves every link goes through `safeUrl`, not that `safeUrl` is right. The Node file that proves the second part is scratch (`.venv/tmp/`), so it is not run by the suite (sub-point on Q10).
    - Left open: a refused or missing URL gives `href="#"` with `target="_blank"`, so a click opens the dashboard again in a new tab (Q21).

- [ ] S35 `CORS_ORIGINS` follow-ups (**tester**, **confirmed**)
  - Why: the validator accepts values that can never match a browser's `Origin`: `http://a.example:99999`, `http://a.example:abc`, `http://.`, and `http://a.example:80` (browsers leave out the default port). A typo then gives a dashboard that cannot reach the API, with no error. The default list trusts port 5500, which is Live Server's default for any project on this machine, so any other page served there may write to the API. The Swagger page at `/docs` on a port other than 8000 gets 403 on writes.
  - Files: `app/core/config.py`, `README.md`.
  - Steps: check the port (number, 1 to 65535; drop `:80` for http and `:443` for https); allow only letters, digits, dots and hyphens in the host (the tester's `http://a.example\` was accepted), with at least one letter or digit; once S10 serves the dashboard from the API, remove port 5500 from the defaults; document that the API's own origin must be listed when the port is not 8000.
  - **Second tester** (confirmed): `http://a.example?` and `http://a.example\.evil.example` are accepted too. The host rule in the steps above (letters, digits, dots, hyphens only) refuses both; add them to the test values.
  - Tests: the four values above are refused or normalised; defaults hold only the API's own origins after S10.
  - Done when: tests pass.

- [ ] S43 `.gitignore` misses common secret, log and backup names (**Review 2026-11-28**, **confirmed** with `git check-ignore`)
  - Why: ignored today: `.env`, `.env.*`, `*.db`, `*.sqlite`, `*.pem`, `*.key`. Not ignored: `.envrc`, `prod.env`, `env.local`, `uvicorn.log`, `nohup.out`, `leadsense.db.bak`, `leads.sqlite-wal`, `backup.sql`, `id_rsa`, `cert.p12`, `.DS_Store`, `.vscode/`. A `git add -A` after a backup or a log redirect would stage lead data or a key. `.ink/` is missing too (B11).
  - Files: `.gitignore`, `tests/test_security.py`.
  - Steps: add `*.env`, `.envrc`, `*.log`, `nohup.out`, `*.bak`, `*.sql`, `*.sqlite*`, `*.db.*`, `id_rsa*`, `*.p12`, `*.pfx`, `.DS_Store`, `.vscode/`, `.ink/`. Check that no tracked file matches a new pattern (`git ls-files -ci --exclude-standard` prints nothing) and that `.env.example` is still not ignored.
  - Tests: one parametrised test runs `git check-ignore -q <name>` for each name above (a local Git command, no network); `.env.example` is not ignored.
  - Done when: tests pass. Can be done together with the `.ink/` sub-point of B11.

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
  - **Recommendation** (2026-11-27, session 3; the owner asked for it to be recorded): keep on hold; see S17 and S10 for the cheaper cover, and D6 for Q5.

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
  - **Session 6, 2026-11-28** (S36 probe): a probe script run outside pytest has no network guard at all; one such probe reached GitHub (see the journal). When this item is done, move the guard into a small module that a probe can import too, and say so in walkthrough section 7.

## Phase 2: bugs

- [x] B1 `/leads/sync` crashes on every new lead (**confirmed**: 500; **tester** rated it critical: the main feature is broken while 55 tests pass, because no test sends a new issue through this route; done 2026-11-27 together with B2: the route no longer builds rows, it returns `save_new_leads(db, fetched_leads)`; test `test_route_saves_a_new_issue_and_returns_it` in `tests/test_sync.py`)
  - Why: `app/api/leads.py` (line 54 as of commit `dcd1be6`) builds `Lead(..., score=calculated_score)`, but the column is `comfort_score`. SQLAlchemy raises `TypeError`. The "Force Sync Now" button only works when GitHub returns nothing new.
  - Files: `app/api/leads.py` (fixed for good by B2).
  - **Second tester** (confirmed, rated high): still true with 62 tests passing. Every test that calls the route gives the fake GitHub an empty list, so the failing line never runs. The scheduled job uses `comfort_score=` and works.
  - Tests: fake GitHub returns one issue; `POST /leads/sync` gives 200 and one lead with the expected `comfort_score`.
  - Done when: test passes.
  - Result: before the fix the new test failed with the `TypeError` from `score=`; after it the route answers 200 with one lead, `comfort_score` 4, and the same `id` as in `GET /leads/`.

- [x] B2 One shared "save new leads" function (done 2026-11-27: `app/services/leads.py` with `build_lead(lead_in, engine)` and `save_new_leads(db, fetched)`, used by the route and the job; 7 tests (10 cases) in `tests/test_sync.py`; 7 mutation checks)
  - Why: the route and the scheduled job each have their own copy of the fetch, de-duplicate, score, save loop. B1 exists because the two copies drifted apart.
  - Files: new `app/services/leads.py` (`build_lead`, `save_new_leads`), `app/api/leads.py`, `app/services/automation.py`.
  - Steps: move the loop into the service; also drop repeated URLs inside one batch (**tester**, **confirmed** with the real session settings: `[issue 1, issue 2, issue 2]` raises `IntegrityError` and saves 0 rows, and the error escapes the job uncaught); catch database errors in the job and log them; one `IN (...)` query instead of one query per lead.
  - **Second tester**: confirmed `[issue 1, issue 1, issue 2]` through the job: uncaught `IntegrityError`, 0 rows. Not tested by anyone yet: the job and a manual sync running at the same moment and both inserting the same URL. The shared function must treat a lost race like any duplicate (roll back, log, return what was saved); add one test where a second session commits the same URL between the lookup and the commit.
  - Tests: route and job both store the same lead once; a batch with a repeated URL stores one row. Since 1.3 the test session is as strict as the real one, so the repeated-URL test will be red before the fix and green after it.
  - Done when: tests pass and neither caller builds `Lead(...)` itself.
  - Result:
    - `save_new_leads` keeps the first copy of a URL repeated in one batch, asks the table once (`SELECT url ... WHERE url IN (...)`) which URLs it already has, adds the rest and commits once. It returns the rows it stored.
    - A lost race (another writer stores one of the URLs between the lookup and the commit) raises `IntegrityError`: the function rolls back, writes one warning with a count and returns `[]`. Trade-off: the whole batch of that run is dropped, not only the clashing row; the next sync stores what is still missing. Chosen because it needs no database-specific SQL (`INSERT OR IGNORE`) and no per-row commit.
    - The job wraps the save in `except SQLAlchemyError` and logs only the error's type name, because the error text holds the SQL statement and its values (lead titles, URLs). Its status lines still use `print` (B10).
    - No `db.refresh` after the commit: with `expire_on_commit=False` the rows already hold their `id` and defaults, so one query per row is saved. Side effect, seen with a probe: the sync answer gives `created_at` with `Z`, `GET /leads/` gives it without a zone (noted on B3).
    - Seen red before the fix: 9 of the 10 cases (the job already handled a plain repeat sync). Mutation checks, each seen red and restored: score not set (2 tests fail), last copy wins (2), no lookup of stored URLs (3), lost race not caught (1), no rollback after a lost race (1), job does not catch database errors (1), job logs the error text (1).
    - Left open on purpose: `POST /leads/` still builds its own unscored row (B6, now a one-line change with `build_lead`); a duplicate URL on `POST /leads/` still answers 500 (B4); a database error other than a lost race inside the route still answers a plain 500.

- [ ] B3 `created_at` is the same for every lead (**confirmed**)
  - Why: `default=datetime.now(timezone.utc)` is called once at import, so every row gets the server start time (two leads created 1.1 s apart had identical timestamps). The "newest first" order and the dashboard chart are wrong. The value also comes back without a time zone.
  - Files: `app/db/models.py`.
  - Also (**tester**, **confirmed**): on a running server 62 rows had one distinct `created_at`, and the dashboard's "Newest first" showed the oldest row first. Because the value has no time zone, the dashboard reads it as local time and shows the wrong day for part of every day (`2026-11-28T02:00:00` UTC is Nov 27 in Los Angeles, shown as Nov 28).
  - Seen 2026-11-27 after B2: the same row is written two ways. `POST /leads/sync` answers `"created_at": "2026-11-27T22:31:53.864936Z"` (the Python object, still aware), `GET /leads/` answers `"2026-11-27T22:31:53.864936"` (read back from SQLite, zone lost). The `TypeDecorator` in the steps below makes both end in `Z`; add an assertion that the two answers give the same text for one row.
  - Steps: `default=lambda: datetime.now(timezone.utc)`; a small `TypeDecorator` that stores UTC and returns aware datetimes. No migration needed (column type is unchanged). The dashboard's `formatDate` (`frontend/index.html`) then receives an offset and needs no change; check it.
  - Tests: two leads created with a patched clock get different times; the JSON value ends in `Z` or `+00:00`.
  - Done when: tests pass.
  - **Review 2026-11-28** (**confirmed**): the two shapes of `created_at` reach the browser. Create and list return `2026-11-28T10:35:58.345248` (no zone), sync returns the same with `Z`. JavaScript reads the zone-less form as local time: with `TZ=America/Los_Angeles` the date is 8 hours off and the dashboard shows the next day. Fix on the output side as well: `LeadResponse.created_at` always serialised as UTC with a zone.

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
  - **Recommendation** (2026-11-27, session 3; the owner asked for it to be recorded): move up, right after S7 and S37. B5, Q6 and B10 together are what make the score useful; each stays its own item.
  - **Frontend agent 2026-11-28** (read only): the dashboard's `scoreTone` colours a score with thresholds 7 and 4, which fit a 0 to 10 scale. When the score becomes 0 to 5, change the thresholds in `frontend/index.html` in the same step, or every lead below 4 looks weak.

- [ ] B6 Manual `POST /leads/` never scores the lead (**confirmed**: `comfort_score` 0 for `["python"]`)
  - Why: only the sync paths call the scorer.
  - Files: `app/api/leads.py` (uses `build_lead` from B2).
  - Since B2 (done 2026-11-27) this is one line: `db_lead = build_lead(lead_in, ProgressionEngine())` in `create_lead`, in place of the hand-built `Lead(...)`.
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
  - **Review 2026-11-28** (**confirmed** by probe): the shared `default=[]` is live, not theoretical. Two `Lead` objects built without `tech_stack` hold the same list object; after `a.tech_stack.append("oops")` the column default itself is `['oops']` and every later row gets it. No caller builds a `Lead` without `tech_stack` today, so nothing is stored wrong yet. `alembic check` is clean and upgrade/downgrade round-trips today (reviewer's run). See Q20 for batch mode.

- [ ] B9 `/health` always says `not_connected` (**confirmed**)
  - Why: the value is hard-coded, so the endpoint cannot detect a broken database. **Tester**: on a database where the migrations were never run, `/health` says healthy while `GET /leads/` gives 500 (`no such table: leads`). That is the most likely set-up mistake.
  - Files: `app/main.py`.
  - Steps: query the `leads` table through `get_db` (`SELECT 1 FROM leads LIMIT 1`; a bare `SELECT 1` would still pass on an unmigrated database); answer 200 `connected` or 503 with a fixed sentence.
  - Tests: healthy case; a session that raises gives 503; a database without the table gives 503.
  - Done when: tests pass.
  - **Review 2026-11-28** (**confirmed**): a missing schema is noticed only at first use. With no tables, `GET /leads/` answers 500, `POST /leads/sync` answers 500 after it has already called GitHub, and the job logs only `OperationalError`. Step to add: in the lifespan, check that the `leads` table exists and stop with a sentence that names `alembic upgrade head`.

- [ ] B10 Job uses `print`, keyword `fastapi` is hard-coded (**read**)
  - Since B2 (done 2026-11-27) the job has a module `logger`, used only for the new "could not save leads" error line. The three status lines and the "Background Task Failed: {e}" line still use `print`; that last one prints the provider's error text and should become a fixed sentence plus the type name.
  - Why: no log levels or timestamps, and only one keyword can ever be searched.
  - Files: `app/services/automation.py`, `app/core/config.py`.
  - Steps: `logging` (the job still prints the provider's error text to the console today); `SYNC_KEYWORDS` setting (list, each checked with `KEYWORD_PATTERN` at start-up); one failure does not stop the other keywords.
  - Tests: `caplog` sees the summary line; the job calls the fake GitHub once per keyword.
  - Done when: tests pass. Do with S20.
  - **Recommendation** (2026-11-27, session 3; the owner asked for it to be recorded): move up, after Q6. Several keywords (`SYNC_KEYWORDS`) multiply the requests per run, so keep the list short (for example at most 5) and check it against the interval floor from S5.
  - **Frontend agent 2026-11-28** (read only): the dashboard's sync button also sends the fixed keyword `fastapi`. When the keyword becomes a setting, the page must stop naming one.

- [ ] B11 Housekeeping (**read**)
  - Why: small traps for the next reader.
  - Files and steps: `Settings` forbids unknown keys in `.env` (pydantic-settings default), so a `.env` holding a key the code does not know stops the app and the tests at import; set `extra="ignore"`. (The class-based `Config` warning of `LeadResponse` went away with B7, done.) `app/main.py` imports `leads` twice (remove one); `Database_URL` has mixed case with `case_sensitive=True` (rename to `DATABASE_URL`, accept the old name as an alias); `alembic.ini` still holds the placeholder `driver://user:pass@localhost/dbname` (replace with a comment, the real URL comes from settings); README architecture tree says `core/` holds scorers (it is `services/scorer.py`); the tree also lacks `services/automation.py` and, since B2, `services/leads.py`.
  - More from the **tester**: `PROJECT_NAME` is never used; `POST /leads/` answers 200 where 201 is usual; lower-case names such as `scheduler_enabled=false` are silently ignored (`case_sensitive=True`); `.env` and the default database path depend on the folder the server is started from (see S25); `HEAD /leads/` answers 405 (low priority: nothing uses `HEAD` today).
  - Ignore file (found 2026-11-27, session 2): commit `016a7c1` removed the `.ink/` line from `.gitignore`. `.ink/worktrees.noindex/` is now hidden only by this clone's `.git/info/exclude`, so a fresh clone shows it as untracked and a careless `git add -A` could stage it. Step: put the `.ink/` line back in `.gitignore`. Check: `git check-ignore -v .ink/worktrees.noindex` names `.gitignore`.
  - **Second tester** (confirmed): `GITHUB_TOKEN=abc` in `.env` raises `ValidationError` at import ("Extra inputs are not permitted"); `DATABASE_URL` set in the environment is ignored without any message, and the app keeps using the default database.
  - Tests: settings read both `DATABASE_URL` and the old name.
  - Done when: tests pass and the README matches the tree.
  - Seen 2026-11-27 after S7a: an `author` sent as `""` or as spaces is stored as an empty string, not as "no author" (`null`). Small step: turn an empty `author` into `None` in `LeadCreate`; check how the dashboard shows both.
  - **Review 2026-11-28** (**read**): legacy leftovers for one tidy-up: `app/api/leads.py` imports `select` from `sqlalchemy.future` (a legacy module; use `sqlalchemy.select`), `SESSION_OPTIONS` passes `autocommit=False` (the only value 2.x accepts), `app/services/automation.py` names the session factory `session`. `.gitignore` gaps have their own item, S43.
  - **Docs 2026-11-28** (pydantic-settings, index page): `SettingsConfigDict(env_file='.env', extra='ignore')` is the documented way to let a `.env` hold keys the code does not know. On case: with `case_sensitive=True` an environment name must match the field exactly; on Windows the setting has no effect for environment variables (they are upper-cased by the system) but still applies to `.env` files. So the odd-cased `Database_URL` cannot be set from the Windows environment at all while `case_sensitive=True`; one more reason for the rename in this item.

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

- [ ] B14 A scheduled sync that starts late is dropped (**Review 2026-11-28**, **confirmed**)
  - Why: APScheduler's default `misfire_grace_time` is 1 second and the job does not set its own (`build_scheduler()` shows `{'misfire_grace_time': 1, 'coalesce': True, 'max_instances': 1}`). A run that is more than a second late is skipped ("Run time of job ... was missed by 0:00:30") and the next one is a full interval away. On a laptop that sleeps, most runs are late, so the background sync mostly does not happen. The comment on `coalesce` in `app/main.py` promises that missed runs collapse into one; without a grace time they are dropped before that rule applies. Reproduced by the reviewer with a run time 30 seconds in the past: 0 job calls.
  - Files: `app/main.py` (`build_scheduler`), `tests/test_security.py` or `tests/test_smoke.py` (next to the S5 scheduler test).
  - Steps: pass `misfire_grace_time=settings.SYNC_INTERVAL_MINUTES * 60` in `add_job` (a run may be up to one interval late; later than that, the next run is due anyway). Correct the `coalesce` comment.
  - Tests: the job's grace time equals the interval in seconds (read it from a started scheduler or from the job's state, the pending job has no such attribute); if cheap, one test with a hand-moved clock that an overdue run fires once.
  - Done when: tests pass and the mutation check (argument removed) fails.
  - Related (**Review 2026-11-28**, **confirmed**): a job that never returns holds the single allowed instance, and every later run is skipped ("maximum number of running instances reached"). Corrected in the fourth pass: a hung GitHub fetch is not such a job, aiohttp ends it after 300 s by default (checked in the installed 3.14.4: `ClientTimeout(total=300, sock_connect=30)`), so at the 60-minute interval no run is lost and at the 5-minute floor at most one. A wait with no timeout at all (for example a locked database, Q4) would block for good. The cure for the fetch is the short client timeout in S4; `asyncio.timeout` around the whole job body covers the rest.
  - **Docs 2026-11-28** (APScheduler 3.11.3, read from the installed package, because the online user guide found first describes version 4, where the API differs): `add_job(..., misfire_grace_time=undefined, coalesce=undefined, max_instances=undefined)` and the scheduler defaults are `misfire_grace_time` 1, `coalesce` True, `max_instances` 1. So the two options the code passes are the defaults, and the one that matters is the one it leaves out. In 3.x `misfire_grace_time=None` means "no limit"; a number of seconds is the bounded choice this item proposes.

## Phase 3: quality and operations

- [ ] Q1 Commit policy (owner decision D5)
  - Why: nothing from this work is committed. Earlier work on this project was lost to this checkout for that reason.
  - Steps: owner decides: one commit per finished checklist item on a branch, or keep everything uncommitted. No push without approval.
  - **Recommendation** (2026-11-27, session 3; the owner asked for it to be recorded): one commit per finished item, on `main` or a work branch, pushed only with the owner's approval. Reason: the harness, S1 to S6, 1.3, S34, B1, B2 and S8 were each redone by hand in more than one checkout because finished work was never committed. As of this pass B1, B2 and S8 are uncommitted in `leadsense-lab`.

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
  - **Recommendation** (2026-11-27, session 3; the owner asked for it to be recorded): do only the README sentence ("run one worker"); defer the lock file until several workers are really needed.

- [ ] Q4 SQLite settings for two writers
  - Why: the route and the scheduled job can write at the same time; SQLite then raises "database is locked".
  - Files: `app/db/session.py`.
  - Steps: on connect set `journal_mode=WAL` and `busy_timeout=5000`.
  - Tests: the pragmas are set on a file database inside `.venv/tmp`.

- [ ] Q5 Lead status and edit/delete endpoints (after S12, see S33)
  - Why: a lead cannot be marked as applied or ignored, or removed.
  - Files: `app/db/models.py`, new migration, `app/api/leads.py`, `frontend/index.html`.
  - Tests: status change, delete, 404 for unknown id, migration test still clean.
  - **Recommendation** (2026-11-27, session 3; the owner asked for it to be recorded): status values `new` (default), `saved`, `dismissed`, `applied`; the list hides `dismissed` unless asked. Without a status the list only grows and the same leads are read again; clean-up (3.6) and the Discord message (3.2) need it too. Whether it may start before S12 is decision D6. Split when started: (1) column and migration, (2) `PATCH /leads/{id}` for the status, (3) list filter, (4) dashboard buttons, (5) delete.

- [ ] Q6 Real tech-stack detection
  - Why: `tech_stack` is always `[keyword]`, so the score only repeats the owner's level for the search word. The "scoring engine" does nothing useful yet.
  - Files: `app/services/github.py`, new `app/services/tech.py`.
  - Steps: find known skill names in the issue title, labels and the first part of the body (bounded length, whole-word match).
  - **Second tester** (confirmed): every row saved by a sync has `comfort_score` 4, the owner's level for the keyword `fastapi`.
  - Tests: table of titles and expected stacks.
  - **Recommendation** (2026-11-27, session 3; the owner asked for it to be recorded): move up, after B5. Read the issue's `title`, `labels` (already in the search answer) and the first part of `body`. The repository's main language is not in the search answer; it costs one extra request per repository, so leave it out at first, and if added later, cache it per repository and keep it inside the S4 limits.

- [ ] Q7 Skills table out of the code
  - Why: skill levels are hard-coded in `scorer.py`; changing one needs a code edit.
  - Files: `app/services/scorer.py`, new `skills.json` or a setting.
  - Tests: scorer reads levels from the file; values outside 0 to 5 are refused.
  - **Recommendation** (2026-11-27, session 3; the owner asked for it to be recorded): do before Q17 (skill level history), which builds on it.

- [ ] Q8 Re-score stored rows after B5
  - Why: rows saved before B5 keep sum-based scores.
  - Files: new Alembic data migration or a one-off command.
  - Tests: seeded old rows get new scores between 0 and 5.

- [ ] Q9 Index and server-side order for `created_at`
  - Why: the list is ordered by `created_at` with no index; it also has no tiebreak, so equal times give an unstable order.
  - Files: `app/db/models.py`, new migration, `app/api/leads.py` (`order_by(created_at.desc(), id.desc())`).
  - Tests: stable order for equal timestamps; migration test clean.

- [ ] Q12 "Top stack" card breaks on some tag names (**tester**, **confirmed**)
  - **Session 8, 2026-11-28** (seen again by the frontend agent during Q35): a tag named `constructor` or `toString` makes the card read "function Object() { [native code] }11 leads", because the tags are counted in a plain object and those names exist on every object. Q35's check does not refuse such tags (they are text). A `Map`, or an object made with `Object.create(null)`, ends it.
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
  - **Frontend agent 2026-11-28** (read only): the "Engine active" dot uses Tailwind's `animate-pulse`, which runs forever and for everyone, against the motion rules above Q22. Decide it together with the badge: remove the pulse, or keep it only while a sync is running.
  - **Session 7, 2026-11-28** (from Q27a): the profile chip in the header ("AM", a name and a chevron) looks like a menu that opens. It is a plain `div` with no handler: it cannot be reached by keyboard and does nothing when clicked. Same decision as for the other decoration here: make it real (it needs S12 first, there is no account to show) or remove the chevron so it stops promising a menu. The sign-out button in the sidebar has no handler either.

- [ ] Q14 README matches the product (**tester**, by reading)
  - Why: the README says "brutalist, dark-themed" (the page is light), "platforms like GitHub" and a "predefined technical skill matrix" (one hard-coded keyword), "Duplicate Prevention" (B4), "out of 5" (B5); the architecture tree leaves out `app/api/`, `automation.py`, `scorer.py` and `tests/`. The search box is hidden on small screens.
  - Files: `README.md`.
  - Added 2026-11-28 (session 8, **read**): the setup section says `git clone https://github.com/ashu-s1ngh/LeadSense.git` and `cd LeadSense`, but this checkout's origin is `https://github.com/ashu-s1ngh/LeadSense_v2.git`. The owner says which address stays; then the two lines follow it.
  - Steps: rewrite the feature list to what works today; update the tree; move the rest to the roadmap.
  - Done when: every sentence in the README is true.

- [ ] Q10 Dashboard checks
  - Why: no JS tests; the sync button shows a generic message (**tester**: 429, 502, 500 and 403 all show "Sync failed. Check that the backend is running.", so a rate limit looks like a dead backend; and when the sync works but the reload fails, the toast still says "1 new opportunity added."); the API address is fixed unless `window.LEADSENSE_API_URL` is set.
  - Files: `frontend/index.html`.
  - Steps: show the API's `detail` sentence in the toast (the API now sends fixed, safe sentences for 429 and 502; the page still shows one generic message); do not show the "added" toast when the reload after a sync fails; same-origin API address once S10 mounts the page; show the search box on small screens (it is hidden below the `sm` width); keyboard and screen-reader pass.
  - **Review 2026-11-28**: the generic sync message was found again by the good-practice reviewer (read only). No change to the item.
  - **Frontend agent 2026-11-28**: (1) the S24 Node check lives in `.venv/tmp/dash/run_s24.js` and is not part of the suite; if a JS check is ever kept in the repo, a pytest test that runs it through `node` (skipped when `node` is missing) would close the gap that a broken `safeUrl` body goes unnoticed. (2) Read only: a lead whose `source` is not a string makes the row template throw (`.slice`), and a lead without a `title` shows "undefined" to the search filter.
  - **Session 8, 2026-11-28** (from Q33): with two loads out at once, when the refresh succeeds and the first load then fails, the rows stay (correct) but the toast "Could not connect to the LeadSense API." appears over rows that were just loaded. Belongs with the other toast points here: a load that fails after a newer one succeeded has nothing to report. The "added" toast and tick after a sync whose reload failed (session 7 note) were seen again during Q34 and Q33.
  - **Session 8, 2026-11-28**: every scratch check of the earlier sessions (`.venv/tmp/dash/run_q24.js` to `run_q26.js`, the uvicorn probes) was gone in the new checkout, because `.venv/` is not in Git; Q30's check and the S16h probe were written again from nothing. This is the cost that point (1) of the frontend agent's note above describes. Keeping the Node checks in the repo with one pytest test that runs them (skipped without `node`) is the owner's call.
  - **Session 9, 2026-11-28** (checkout `leadsense-v2-alt`): it happened again. The four Node checks of session 8 (`run_q30.js` 17, `run_q33.js` 50, `run_q34.js` 33, `run_q35.js` 121 checks) and its probes are not in this folder. The next dashboard item has to write its check from nothing, and the 221 behaviour checks behind Q30 and Q33 to Q35 cannot be run again; only their text tests in `tests/test_dashboard.py` can. The decision is still the owner's.
  - **Session 9, 2026-11-28** (from Q36, the frontend agent): (1) a failure toast can stay for its 3.2 s over rows that a later answer has just brought; a good answer could take a failure toast down. (2) When a render throws, `allLeads` and the stat cards already hold the new answer while the table does not: `allLeads = leads` and `renderStats()` come before the render and are not taken back (older than Q36; `isLead` is what keeps a render from throwing). (3) `everLoaded` and `shownLoad > 0` are the same fact kept twice; one could go. The session 8 note above (a toast over rows that were just loaded) is closed by Q36's second rule.
  - **Session 9, 2026-11-28** (from Q37, the frontend agent): (1) a sync that the page gave up on after 20 s is called "Sync failed. Check that the backend is running.", while the server may still finish it; the leads then appear with the next load. A sentence of its own for a request that ran out ("still working, refresh in a moment") belongs with the fix of the generic sync message in this item. (2) The sync button can stay busy for up to 30 s, the sync's 20 s plus its reload's 10 s. (3) The page's `SYNC_LIMIT_MS` (20 s) must stay above the server's `TIMEOUT_SECONDS` (10 s in `app/services/github.py`); nothing checks the two against each other, and a test that reads both files could.
  - **Session 7, 2026-11-28** (from Q26): (1) when the sync request works but the reload after it fails, the page shows the "added" toast and now also the tick on the sync button; the fix planned here (no "added" toast in that case) must cover the tick too: set `worked` only after the reload succeeded. (2) The toast stays for 3,200 ms, a number in the script; since Q26 a hold time has a token (`--motion-hold`) and a reader (`motionTime`), so the toast can get its own token the same way.

- [ ] Q21 A lead without a usable link is shown as text, not as a dead link (split from S24 on 2026-11-28)
  - Why: when `safeUrl` refuses a URL, or a lead has none, the row still has two `<a href="#" target="_blank">` elements. A click opens the dashboard a second time in a new tab, and nothing tells the owner that the link was refused.
  - Files: `frontend/index.html` (row template), `tests/test_dashboard.py`.
  - Steps: when `safeUrl(lead.url)` is `#`, render the title as a `<span>` with the same classes and leave out the "View" button (or show it greyed out, without `href`).
  - Tests: Node row check: a refused URL gives a row with no `<a>`; a good URL gives the same row as today. Pytest text check that the template has the branch.
  - Done when: a row with a `javascript:` URL has no clickable element.

Dashboard motion (asked by the owner on 2026-11-28: "smooth animations befitting a SaaS app"). Too large for one step, so it is eight items, Q22 to Q29, one per turn, in this order. Rules for every motion item (from the sources table at the end of this file): only `transform` and `opacity` are animated; 150 to 400 ms; ease-out for what enters, ease-in and a little shorter for what leaves; slides of about 8 to 12 px; movement is declared only inside `@media (prefers-reduced-motion: no-preference)`, so the static page is the default and nothing can stay hidden; no library, no CDN, no new inline `style` attribute (S23 plans a strict Content-Security-Policy); values come from the motion tokens of Q22.

- [x] Q22 Motion foundation and its first use: sections fade up on page load (done 2026-11-28, session 6, by the frontend agent: motion tokens, opt-in movement, class `rise-in`; 6 tests added to `tests/test_dashboard.py`; 6 mutation checks; 124 tests pass; not yet seen in a browser)
  - Why: the page has four unrelated bits of motion today (`.nav-item` and `.table-row` at .2 s, a toast with `transition: all .25s ease`, a linear spinner) and no rule for users who ask for reduced motion. Every later motion item needs one shared set of durations and curves, or the page will feel like eight different hands.
  - Files: `frontend/index.html` (`<style>` block and class names on the top-level blocks), `tests/test_dashboard.py`.
  - Steps: motion tokens as CSS custom properties on `:root` (durations and easing curves); the existing rules moved onto them, `transition: all` replaced by `opacity` and `transform`; reduced-motion policy applied to the toast, the row and the spinner; one `@keyframes` and one class so that the header, the cards, the table card and the sync banner fade in and rise about 10 px in a short stagger, once, on load.
  - Tests: text checks on the `<style>` block: tokens defined; no `transition: all`; every moving animation sits inside the `no-preference` block; no `0.01ms` rule; no new inline `style` attribute. The S24 Node check still passes.
  - Done when: tests pass, the mutation checks fail as expected, and with reduced motion or a failing script every block is visible.
  - Result:
    - Tokens on `:root`: `--motion-fast` 150 ms, `--motion-base` 250 ms, `--motion-slow` 400 ms (not used yet), `--motion-stagger` 40 ms, `--motion-loop` 1 s (spinner); curves `--motion-ease-enter` `cubic-bezier(0, 0, .2, 1)` (ease-out: fast start, soft stop), `--motion-ease-exit` `cubic-bezier(.4, 0, 1, 1)` (ease-in, for what leaves), `--motion-ease-standard` `cubic-bezier(.4, 0, .2, 1)` (the curve and the 150 ms of Tailwind's own `transition` class, so hand-written and Tailwind motion feel alike).
    - Existing rules: `.nav-item` and `.table-row` now name their properties (`color`, `background-color`) and use the tokens; the toast lost `transition: all` and its 20 px slide: it fades for everyone (leaves in 150 ms with the exit curve, enters in 250 ms with the enter curve) and slides 12 px only when motion is allowed.
    - Reduced motion: one block, `@media (prefers-reduced-motion: no-preference)`, holds every rule that moves something. Outside it the page is static and complete. The sync icon is the one judgement call: it rotates when motion is allowed and pulses its opacity otherwise, because an icon that stands still during a sync of several seconds looks stuck.
    - Entrance: class `rise-in` on nine blocks, steps `rise-1` to `rise-6` (header; heading and chart card; the four stat cards one by one; table section and sync banner together). One `@keyframes rise-in` with only a `from` state (opacity 0, 10 px lower), 250 ms, fill mode `backwards`, delay `calc(var(--motion-stagger) * var(--rise-step, 0))`. Last block done after 490 ms.
    - Why it cannot hide content or run twice: there is no end state to get stuck in (the animation only has a start; when it is over, or never runs, the element is simply itself); no script adds or removes the classes; the script only replaces content inside the blocks. No inline `style` attribute was needed: the step comes from a class that sets a custom property.
    - Tests added, red before and green after: `test_motion_tokens_are_defined_and_used`, `test_no_transition_all`, `test_movement_is_opt_in_for_reduced_motion`, `test_entrance_is_css_only_and_cannot_hide_content`; two pins that were green both times: `test_no_reduced_motion_duration_hack`, `test_no_inline_style_attributes` (none today). They parse the `<style>` block as text. They cannot see Tailwind's runtime CSS, motion made in JavaScript, at-rules other than `@media`, or how anything looks.
    - Mutation checks, each failed one test and was restored: `transition: all` back on the toast; entrance rule outside the media block; spin for everyone; `opacity: 0` on a rise class; fill mode `both`; a raw `.2s`.
    - The S24 Node check still passes; the row HTML and the script block are byte for byte unchanged.
    - Left alone on purpose: the seven Tailwind `transition` classes in the markup (not `all`; they also carry the focus ring and the disabled look): Q27.
    - Not checked: how it looks. See Q15.

- [x] Q23 Lead rows appear in a short stagger (done 2026-11-28, session 6, by the frontend agent: class `row-enter` set per render; 3 tests added to `tests/test_dashboard.py`; Node check of 19 renders; 6 mutation checks; 133 tests pass; not yet seen in a browser)
  - Why: the table swaps its whole body in one frame. A short top-to-bottom reveal reads as "new data arrived".
  - Files: `frontend/index.html` (`renderTable`, `<style>`), `tests/test_dashboard.py`.
  - Steps: rows fade in and rise a few px, delays by `:nth-child` for the 8 rows of a page (`ROWS_PER_PAGE = 8`), about 40 ms apart. Decide when it runs: on load, refresh, sync and page change, but not on every keystroke in the search box (a class on the table body that `applyFilters` does not set).
  - Tests: text checks (rule inside the `no-preference` block, delays by selector); Node row check: typing in the search box does not add the entrance class; row HTML otherwise unchanged.
  - Done when: tests pass. After Q22.
  - Result:
    - Mechanism: `renderTable(enter = false)` puts the class `row-enter` on each data row only when `enter` is true. `loadLeads` calls `applyFilters(true)` (first load, refresh, reload after a sync); previous and next call `renderTable(true)`; search, score filter and sort call `applyFilters()` without it. The class lives on rows that the next render throws away, and nothing lasting (the table body, a variable) holds it, so it cannot go stale.
    - A bug avoided on the way: the three filter listeners were registered as `addEventListener('input', applyFilters)`. With the new parameter the browser's Event object would have arrived as `enter` and counted as true, so every keystroke would have replayed the entrance. They are now `() => applyFilters()`; a mutation check (listener passes its Event) fails both pytest and Node.
    - CSS, inside the opt-in block, no new token or keyframes: `.row-enter` reuses `rise-in` (250 ms, enter curve, fill `backwards`), delay `calc(var(--motion-stagger) * var(--row-step, 0))`, steps by `.row-enter:nth-child(2)` to `:nth-child(8)`. Last row done after 7 × 40 + 250 = 530 ms; rise 10 px.
    - Page change is animated: it is a deliberate click that brings a whole new set of rows, and without it the swap is easy to miss. The empty row, the no-match row and the error row are separate templates and never get the class.
    - Row HTML: unchanged on renders without entrance; with entrance it differs only by ` row-enter` on the `<tr>` (the S24 Node comparison strips that class on both sides).
    - Tests added, red before and green after: `test_row_entrance_is_opt_in_and_cannot_hide_rows`, `test_row_stagger_covers_exactly_one_page_and_stays_short` (reads `ROWS_PER_PAGE` from the script, caps the total at 600 ms), `test_row_entrance_is_switched_on_per_render_only`. Limit: pytest cannot tell which caller passes `true`; only the Node check can.
    - Node (`.venv/tmp/dash/run_q23.js`, the real page script with stubs, 19 renders): on for first load, refresh, sync, next, the last page with 4 rows, previous, refresh after a failure; off for search, score filter and sort (each also after refresh, sync and paging), the no-match row, zero leads, a failed request.
    - Mutation checks, file restored and compared: `applyFilters` defaults to on (Node fails); listener passes its Event (both fail); rule outside the media block (pytest, 2 tests); delays for 7 rows only (pytest); page change without entrance (Node); error row given the class (both).
    - Not checked: how it looks. See Q15.
    - **Changed by Q24 (session 7, 2026-11-28)**: the very first rows no longer get `row-enter`. They take the place of the placeholder rows in one frame, because the table section's own entrance (Q22) may still be running and two fades would overlap. `loadLeads` now calls `applyFilters(!first)`: refresh, the reload after a sync and page changes still animate. The owner can reverse this with one character; the Q24 test and Node check would then have to change with it.

- [x] Q24 Loading skeleton in place of an empty table (done 2026-11-28, session 7, by the frontend agent: script-built placeholder rows for the first load only, `aria-busy`, shimmer opt-in with an opacity pulse otherwise; 4 tests added to `tests/test_dashboard.py`; Node check of 21 cases; 14 mutation checks; 142 tests pass; not yet seen in a browser)
  - Why: while the first request runs the table is empty, then jumps to full. Placeholder rows of the same height keep the layout still and show that work is going on.
  - Files: `frontend/index.html`, `tests/test_dashboard.py`.
  - Steps: 8 grey placeholder rows with a soft shimmer (a moving gradient through `transform`, or an opacity pulse under reduced motion) until the first answer; `aria-busy` on the table; the error and empty states stay as they are.
  - Tests: Node: before the first answer the body holds placeholders and `aria-busy="true"`; after it, real rows and no placeholder; on a failed request, no placeholder is left.
  - Done when: tests pass. After Q22.
  - **Frontend agent 2026-11-28**: with a fast answer the rows start their entrance (Q23) before the table section has finished its own (Q22), so two fades overlap. The skeleton decides this: rows should enter only after the placeholders have been shown, or the section's entrance should be over first.
  - Result:
    - Where the placeholders come from: the script, not the markup. `SKELETON_ROW` is one `<tr class="skeleton-row" aria-hidden="true">` with five cells; `showSkeleton()` writes `SKELETON_ROW.repeat(ROWS_PER_PAGE)` into the table body and sets `aria-busy="true"` on it. It is called once, by the first `loadLeads`, inside its `try`.
    - Why not static markup: placeholders written in the HTML would shimmer for ever, with `aria-busy="true"`, if the script failed to load or threw early. Built by the script, the worst case is the empty table of before. This is the Q22 rule again: the special state must be the one that needs something to happen, never the default.
    - One way out: `setRows(html)` is now the only function that writes real content into the table body (lead rows, the no-match row, the error row), and it removes `aria-busy` in the same step. So the placeholders and the busy mark cannot outlive any answer. A test pins that the body has exactly two writers.
    - Every exit covered: an answer (rows, or the empty row for zero leads), HTTP 500, a network error, an answer that is not a list; in each the placeholders go and the body is no longer busy. The error row is shown on a failed first load even when the call was a silent one (`showError || first`).
    - Filters while loading: `renderTable` returns at once while the skeleton is up. Without that, typing in the search box during the first load would replace the placeholders with "No matching opportunities" before any lead had arrived. The answer reads the filters itself, so nothing typed is lost.
    - First load only: a refresh or the reload after a sync keeps the rows that are on screen (flags `firstLoad` and `skeletonShown`).
    - CSS: outside the opt-in block `.skeleton-bar` uses the existing `sync-pulse` (opacity only), so under reduced motion the bars still show that work is going on without moving. Inside the opt-in block the pulse is switched off and a `::after` gradient sweeps across each bar with the new `@keyframes skeleton-sweep` (`transform` only). Both run on `--motion-loop`; no new token, no inline `style`.
    - Row height: the same cell paddings as a real row, a 40 px block where the source badge sits and two text lines in the first cell.
    - The overlap question recorded above: decided the simplest way. The first rows swap in without the row entrance (see the note on Q23).
    - Tests added, all red before the page change: `test_skeleton_shimmer_is_opt_in_and_reduced_motion_still_pulses`, `test_skeleton_is_one_page_of_rows_built_by_the_script`, `test_placeholders_and_busy_state_leave_with_any_row_write`, `test_skeleton_is_for_the_first_load_only_and_every_way_out_removes_it`. They read the page as text, so they pin the shape of the code; behaviour is proven only by the Node check.
    - Node (`.venv/tmp/dash/run_q24.js`, the real page script with stub `document` and `fetch`, 21 checks, re-run by the main session): 8 placeholders and busy before the first answer; rows and not busy after; error row after a failed first request, also HTTP 500 and a non-list answer; empty row for zero leads; no placeholders on any later refresh; typing while the first load is pending leaves the placeholders; a silent reload that answers before the first load. The page as it was before fails 6 of them.
    - Mutation checks (`.venv/tmp/dash/mutate_q24.py`, 14, page compared byte for byte afterwards). Caught by pytest only: sweep rule outside the media block, shimmer through `background-position`, no pulse, a hard-coded 8, an inline `style`, `aria-busy` in the static markup. Caught by pytest and Node: placeholders left after a failure, `aria-busy` never cleared, the answer not releasing the placeholders, skeleton on every load, no filter guard, first rows with entrance, silent first failure, error row written past `setRows`.
    - Left out, now their own items: Q30 (the footer text under the skeleton), Q31 (loading is not announced). Layout shift when real rows arrive is a point on Q15, since only a browser can show it.
    - Not checked: how it looks. See Q15.

- [x] Q25 Stat numbers count up (done 2026-11-28, session 7, by the frontend agent: `countTo()` and `countMotion()` in the page script, `tabular-nums` on the four numbers; 3 tests added to `tests/test_dashboard.py`; Node check of 37 cases; 20 mutation checks; 168 tests pass; not yet seen in a browser)
  - Why: the four stat cards jump from `0` or `—` to their value. A count-up of about 400 ms draws the eye to what changed.
  - Files: `frontend/index.html` (`renderStats`), `tests/test_dashboard.py`.
  - Steps: a small `requestAnimationFrame` helper with an ease-out curve; `font-variant-numeric: tabular-nums` so digits do not shift; skipped when `matchMedia('(prefers-reduced-motion: reduce)')` matches; the final value is always written, also when the tab is in the background. Runs only when the value changed.
  - Tests: Node with a stub clock: the last frame equals the real value; with reduced motion the value is written at once; an unchanged value does not animate.
  - Done when: tests pass. After Q22. If B5 changes the score scale first, the average card needs one decimal.
  - Result:
    - `countTo(id, value, format)` writes a stat. `renderStats` uses it for `total-leads`, `high-score`, `average-score` and `source-count`; `top-stack` is text and is still written directly.
    - One motion budget: the script holds no duration and no curve of its own. `countMotion()` reads `--motion-slow` (400 ms, its first use) and `--motion-ease-enter` from the page with `getComputedStyle` and works out the cubic-bezier curve itself (about ten lines, bisection). Price: those ten lines. Gain: changing a token in the `<style>` block changes the count too, and the Node check proves it follows.
    - Opt-in, and it fails static: the count runs only when the tab is visible and `matchMedia('(prefers-reduced-motion: no-preference)')` matches, the same question the CSS block asks. If `matchMedia` is missing or throws, the browser does not know the feature, a token cannot be read, or anything else throws, the value is written at once. Asking for `reduce` (as the item first said) would have animated in a browser that cannot answer.
    - The final value never waits for a frame: `finish` is the only place a final value is written, and it is reached either by the last frame or by a timer of the same length. Browsers stop frames in a hidden tab; timers still fire. So a card cannot be left on a half-way number.
    - One loop per card: each stat has one counter record. A new value that arrives mid-count stops the old frame and timer first and starts from the number on screen. A value whose text is the same as last time does nothing.
    - Start: from the number shown, or zero on first load. Counts down as well as up.
    - Formatting: the same `format` function for every frame and for the end, so digits do not change style mid-count. Whole numbers: `Math.round(n).toLocaleString()`. The average: `toFixed(1)`, so it already counts in tenths and is ready for the 0 to 5 scale of B5. The curve's output is clamped to 0..1, so no frame can show a number outside start..end.
    - Digits do not shift: Tailwind's `tabular-nums` class on the four number elements; no new CSS, no inline `style`.
    - Tests added, all red first: `test_stat_numbers_use_tabular_figures_and_go_through_the_counter`, `test_count_up_is_opt_in_and_takes_its_budget_from_the_css_tokens`, `test_count_up_ends_on_the_real_value_without_waiting_for_a_frame_and_runs_one_loop`. Like the other dashboard tests they read the script as text, so they break when the code is rewritten, even correctly; the behaviour is proven by Node.
    - Node (`.venv/tmp/dash/run_q25.js`, 37 checks, stub clock, frames, timers, `matchMedia`, `getComputedStyle`, `document`, `fetch`; re-run by the main session): last frame equals the value; frames stay between start and end; reduced motion, a hidden tab, a missing or throwing `matchMedia` and unreadable tokens all write at once and ask for no frame; an unchanged value asks for no frame; a new value mid-count ends on the new value with one loop; frames that never come still end on the value; the mid-count number matches the CSS curve; changed tokens are followed; a curve that overshoots stays in range. The page as it was before fails 14. `run_q24.js` still passes, unchanged.
    - Mutation checks (`.venv/tmp/dash/mutate_q25.py`, 20, page compared byte for byte afterwards): 18 fail both pytest and Node; a missing `tabular-nums` and an inline `style` fail pytest only.
    - Small thing seen in review, left as it is: the timer starts a few milliseconds before the first frame's clock, so the count can end one frame early. With an ease-out curve the last frame moves the number by almost nothing.
    - Not checked, on Q15: how it looks; whether the Space Grotesk font from Google Fonts has tabular figures at all (if not, digits can still shift); whether the count from zero and the table skeleton moving together on first load is too much.

- [x] Q26 Toast and sync button feedback (done 2026-11-28, session 7, by the frontend agent: a tick on the sync button after a sync that worked, hold time from the new token `--motion-hold`; the toast points were already true and are now pinned; 3 tests added to `tests/test_dashboard.py`; Node check of 36 cases; 21 mutation checks; 184 tests pass; not yet seen in a browser. The refresh button's loading state was split off as Q26b)
  - Why: the toast slides both ways with one curve, and the sync button only swaps its text. Enter and leave should differ, and a finished sync should be felt.
  - Files: `frontend/index.html` (`showToast`, `forceSync`, `<style>`), `tests/test_dashboard.py`.
  - Steps: toast enters with the enter curve and leaves faster with the exit curve; `role="status"` so a screen reader hears it; the sync button shows its spinner, then a short tick state on success; nothing moves under reduced motion (opacity only). Goes with the message fixes of Q10.
  - Tests: Node: classes during and after a sync (success, 429, network error); the button is enabled again in every case.
  - Done when: tests pass. After Q22.
  - **Frontend agent 2026-11-28** (read only): the refresh button gets the class `loading` but holds no `.sync-icon`, so it shows no loading state at all. Give it one here.
  - Scope (session 7): cut down before the agent started. Of the four things in "Steps", two were already true since Q22 (toast curves, `role="status"`) and only needed a test; the tick was built; the refresh button went to Q26b; the message fixes stay with Q10.
  - Result:
    - Working state: was already real. `.loading .sync-icon` pulses by default and spins when motion is allowed; the button is disabled and reads "Syncing GitHub…". Now pinned by a test.
    - Tick: a second small `<svg class="sync-tick" aria-hidden="true">` inside the button, hidden by default. The class `synced` on the button shows it and hides the sync icon. The swap is plain `display`, so with reduced motion the tick still appears (it is information) and nothing moves. When motion is allowed it scales and fades in (`@keyframes tick-in`, from-state only, fill `backwards`, `--motion-base`, enter curve).
    - Hold time: new token `--motion-hold: 1600ms` on `:root`, because no existing token means "how long something stays". The script reads it with `motionTime(name)`, a helper the count-up of Q25 now shares. If the token cannot be read or is zero there is no tick at all, never one that could stay.
    - `forceSync`: every sync first clears the tick's timer and the class, so a click during the tick starts clean and an old timer cannot remove a later tick early. The tick is set only when the sync worked (flag `worked`, set at the same point as the success toast) and only in `finally`, after the button is enabled and its label is back.
    - A failed sync (429, 502, a network error, an answer that is not JSON) shows no tick. In every case the button ends enabled with its normal label and no leftover class.
    - Screen readers: the tick is `aria-hidden`; the toast (`role="status"`) stays the one announcement.
    - Toast: both points confirmed in the page. `.toast` leaves in `--motion-fast` with the exit curve, `.toast.visible` enters in `--motion-base` with the enter curve, `role="status"` is present. No test had pinned it; `test_toast_is_a_status_region_that_enters_on_the_enter_curve_and_leaves_faster_on_the_exit_curve` does now (green at once: it is a pin).
    - Tests added, red first: `test_sync_button_shows_work_then_a_tick_that_only_moves_when_motion_is_allowed`, `test_tick_follows_a_sync_that_worked_and_leaves_by_itself_after_the_hold_token`. The Q25 token test was adjusted because the duration is now read through `motionTime`.
    - Node (`.venv/tmp/dash/run_q26.js`, 36 checks, re-run by the main session together with `run_q24.js` and `run_q25.js`): classes and label during a sync; tick after success and gone after the hold time; no tick after 429, 502, a network error, a non-JSON answer; button enabled in every case; a click during the tick; a failure right after a success; unreadable and zero hold tokens; no timer left that changes the button later. The page as it was before fails 14.
    - Mutation checks (`.venv/tmp/dash/mutate_q26.py`, 21, page compared byte for byte afterwards): all caught.
    - Left for other items: the toast's 3,200 ms is still a number in the script, and when the sync works but the reload fails the tick shows next to the "added" toast (both noted on Q10); the sync icon has no `aria-hidden` (noted on Q31).
    - Not checked, on Q15: how the tick looks, and whether its green (`emerald-700`) has enough contrast on the button.

- [x] Q26b The refresh button shows no loading state (split from Q26 on 2026-11-28; **read** by the frontend agent in session 6; done 2026-11-28 in session 9 by the frontend agent: the icon has the class `sync-icon`, `loadsOut` and `trackLoad()` keep `loading` on while any load is out, the button is never disabled; 3 tests; Node check of 503 cases; 6 mutations seen; 288 tests pass; not yet seen in a browser)
  - Why: `loadLeads` puts the class `loading` on the refresh button, but the rule is `.loading .sync-icon` and the refresh button's icon does not have that class. So a refresh that takes two seconds shows nothing on the button that was pressed.
  - Files: `frontend/index.html` (the refresh button's markup, perhaps `loadLeads`), `tests/test_dashboard.py`.
  - Steps: give the refresh icon the class `sync-icon` (it then pulses, or spins when motion is allowed, with the rules that exist). Decide whether the button is disabled while loading, as the sync button is: two refreshes at once are harmless but pointless. Check that the first load, which also sets `loading`, looks right next to the skeleton.
  - Tests: pytest text check that every element that gets `loading` holds a `.sync-icon`; Node: the class is on during a refresh and off after success and after failure.
  - Done when: tests pass and a mutation (icon without the class) fails.
  - Result (session 9, 2026-11-28):
    - Decided by the main session before the brief (design is delegated by the owner). The rule: the refresh button shows work exactly while at least one load is out. `loadLeads` has three callers (the first load, the button, `forceSync`), two can be out at once, and before this item the first to end removed the class while the other was still out. The button is not disabled: a disabled button drops keyboard focus in browsers, a second refresh is harmless, and the count keeps the icon honest. The agent was told to stop if the rule showed something false; it did not have to.
    - Page: the refresh icon's class is `sync-icon` (`refresh-icon` was used nowhere and is gone), so the two existing `.loading .sync-icon` rules apply; no CSS change. `let loadsOut = 0`; `trackLoad(change)` adds to it and holds the only switch, `$('refresh-button').classList.toggle('loading', loadsOut > 0)`. `loadLeads` calls `trackLoad(1)` before its `try`, with nothing waited for in between, and `trackLoad(-1)` in its `finally`. `.synced`, which hides a `.sync-icon`, only ever reaches the sync button.
    - Tests (`tests/test_dashboard.py`, helper `touched(member)`: the ids of the elements whose member the script uses): `test_every_element_the_script_marks_as_loading_holds_an_icon_that_shows_it`, `test_refresh_button_is_never_disabled_so_a_keyboard_user_keeps_focus_on_it`, `test_refresh_button_shows_work_through_one_switch_that_follows_the_count_of_loads_out`.
    - Node (`node .venv/tmp/dash/run_q26b.js [page]`, written from nothing, re-run by the main session): 503 of 503. Its stub `fetch` is answered by hand: the class during the first load, a refresh and a sync's reload; off after success and after each kind of failure; two loads out, ended in both orders; the count never below zero; a load after a failed one; rows still drawn.
    - Mutations on copies in `.venv/tmp/mut/q26b/` (pytest failures / Node failures): icon class back to `refresh-icon` 1 / 0 (Node cannot see CSS, the text test is the only guard); the switch ignores the count 1 / 65; step down only on success 2 / 178; button disabled while loading 1 / 73; count overwritten instead of added 1 / 126; two steps down on failure 1 / 235. The main session repeated the first and "no step down" on its own copy: 1 failed each, and 268 Node checks failed for the second.
    - Found and left alone: Q36 and Q37 (new), the missing `aria-hidden` on the refresh icon (Q31), a look in a browser (Q15).

- [x] Q27a (was Q27) Hover, press and focus feedback: a visible keyboard focus ring on every control (split on 2026-11-28, session 7, into Q27a to Q27c; Q27a done the same day by the frontend agent: one `:focus-visible` rule, ring colour by surface; 4 tests added to `tests/test_dashboard.py`; 22 mutation checks; 193 tests pass; not yet seen in a browser)
  - Why: buttons, cards and rows react only by colour, and keyboard focus is hard to see.
  - Files: `frontend/index.html`.
  - Steps: buttons press to about `scale(.98)`; stat cards lift 2 px with a softer shadow on hover; a visible `:focus-visible` ring on every control; the Tailwind `transition` utility classes in the markup reviewed and brought onto the tokens. Colour changes stay on under reduced motion, movement does not.
  - Tests: text checks: `:focus-visible` rule present; press and lift rules inside the `no-preference` block.
  - Done when: tests pass. After Q22. Keyboard pass by a person (Q15).
  - **Frontend agent 2026-11-28**: `.table-row` still declares a `transform` transition inside the opt-in block although nothing transforms a row. Use it here (a row lift on hover) or remove it.
  - Split (session 7, 2026-11-28): the item held three jobs. Q27a: the focus ring, which decides whether the page can be used by keyboard at all (done, below). Q27b: press and lift feedback. Q27c: the Tailwind `transition` classes brought onto the motion tokens.
  - Result of Q27a:
    - What a keyboard can reach, listed from the page: the four sidebar links and the sign-out button; the search box, the refresh button, the two selects; previous and next; the sync button; and in each lead row the title link and the "View" link (both are `<a href>` built by the script). No `tabindex` anywhere; every control is a native element.
    - One rule in the page's `<style>` block: `:focus-visible { outline: 2px solid var(--focus-ring) !important; outline-offset: 2px !important; }`. It names no element, id or class, so rows built by the script and any control added later are covered without anyone remembering.
    - `:focus-visible`, not `:focus`: a mouse click on a button leaves no ring, the Tab key always shows one, and a text field shows it either way (browsers treat fields so).
    - Why `!important`, which this page otherwise avoids: the Tailwind CDN script injects its stylesheet after the page's own, so at equal weight Tailwind's outline utilities and its reset would win. `!important` makes the result certain whatever the order. The three `outline-none` classes (search box, both selects) were removed as well, and a test now refuses any outline removal in markup, style or script.
    - Colour by surface: `--focus-ring` is `#2563eb` (blue) by default, contrast 5.17 to 1 on white. The dark surfaces set `.bg-ink { --focus-ring: #fff; }`, so controls in the sidebar and in the sync banner get a white ring, 17.6 to 1. If a dark surface is added without that class, the blue ring still has 3.41 to 1 on the dark colour, above the 3 to 1 that a focus indicator needs. A test computes these ratios from the colours in the page.
    - Not motion: the ring appears at once, has no transition and sits outside the reduced-motion block. A test says so.
    - Tests added: `test_focus_ring_is_one_rule_for_every_focusable_element_and_is_not_motion`, `test_nothing_in_the_page_switches_an_outline_off`, `test_focus_ring_can_be_seen_on_light_and_on_dark_surfaces` (all red first), `test_every_control_is_an_element_the_keyboard_can_reach` (green at once: a pin of what was already true, so that a clickable `div` added later fails it).
    - No script behaviour changed, so no new Node check; `run_q24.js`, `run_q25.js` and `run_q26.js` still pass (re-run by the main session).
    - Mutation checks (`.venv/tmp/dash/mutate_q27a.py`, 22, page compared byte for byte afterwards): all caught.
    - Known limit: a light card placed inside a `.bg-ink` area later would inherit the white ring and lose it on white. Nothing like that exists today.
    - Found on the way, not fixed here: the profile chip looks like a menu and is not a control (noted on Q13); the search box is hidden on small screens (new item Q32).
    - Not checked, on Q15: pressing Tab through the page in a browser; whether the ring is clipped at the table card's rounded, `overflow-hidden` edge; whether the selects show the ring on a mouse click.

- [x] Q27b Press and lift feedback (split from Q27 on 2026-11-28; done the same day, session 7, by the frontend agent: CSS only; 4 tests added to `tests/test_dashboard.py`; 26 mutation checks; 208 tests pass; not yet seen in a browser)
  - Why: buttons, cards and rows react only by colour. A small physical response makes a press feel registered.
  - Files: `frontend/index.html` (`<style>`), `tests/test_dashboard.py`.
  - Steps: buttons press to about `scale(.98)` on `:active`; stat cards lift 2 px with a softer shadow on hover (the shadow must not be animated itself: only `transform` and `opacity` move, so use a second shadow layer whose opacity changes, or leave the shadow fixed); decide the `.table-row` question from the note above (use its `transform` transition for a small row lift, or remove the unused declaration). All of it inside the `no-preference` block, values from the tokens; colour changes stay for everyone. The focus ring of Q27a must still be fully visible on a pressed or lifted element.
  - Tests: text checks: press and lift rules exist only inside the opt-in block, use tokens, animate only `transform` and `opacity`; no `transition: all`; no inline `style`.
  - Done when: tests pass and the mutation checks fail as expected. After Q27a.
  - Result:
    - Press, inside the opt-in block: `:is(button:not(:disabled), a[class*="px-"]):active { transform: scale(.98); }`. Every enabled `<button>` is covered by element. A link counts as a button when it is drawn as a box, which the rule recognises by the link having its own horizontal padding (a `px-` class), like "View" in a lead row. Text and icon links do not press. No class has to be remembered for a button added later; a disabled button does not press.
    - Easing for the press: `:where(button, a[class*="px-"]) { transition: transform var(--motion-fast) var(--motion-ease-standard); }`. `:where` gives the rule no weight, so an element that has its own transition list keeps it. Today every button has one (Tailwind's `transition` class, which includes `transform`), so this rule is the default for buttons added later. `.nav-item` (the sign-out button) names `transform` in its own list.
    - Lift, in a new block `@media (prefers-reduced-motion: no-preference) and (hover: hover)`: `article.soft-card:hover { transform: translateY(-2px); }`, eased from the tokens. Only where a pointer can hover: on touch screens `:hover` sticks after a tap and a card would stay lifted. It is a separate top-level block, not nested in the opt-in block, because the tests' rule reader does not carry an outer `@media` into a nested one; the condition repeats the reduced-motion part.
    - Shadow: left fixed. A shadow may not be transitioned here (only `transform` and `opacity` move), and the allowed route, a second shadow layer that fades, would be clipped by the first card's `overflow-hidden` and need new positioning on the other four. The lift alone carries the effect.
    - Table row: the unused `transform` transition was removed. Nothing transforms a row, a `<tr>` with a transform behaves differently between browsers, and the colour change on hover already marks the row.
    - The focus ring of Q27a is untouched; its tests pass unchanged. No script change, no inline `style`.
    - Tests added: `test_enabled_buttons_and_boxed_links_press_only_when_motion_is_allowed`, `test_stat_cards_lift_only_where_a_pointer_hovers_and_their_shadow_stays_fixed`, `test_table_row_keeps_its_colour_feedback_and_declares_no_transform` (all red first), `test_nothing_but_colour_opacity_and_transform_is_ever_transitioned` (green at once: a pin for the whole `<style>` block).
    - Mutation checks (`.venv/tmp/dash/mutate_q27b.py`, 26, page compared byte for byte afterwards): all caught. The three Node checks still pass (re-run by the main session).
    - Open question for the owner, noted on Q15: the stat cards lift although they are not clickable, which may suggest that they are.
    - Not checked, on Q15: how the press and the lift feel; whether `:active` shows on touch browsers.

- [x] Q27c The Tailwind `transition` classes in the markup follow the motion tokens (split from Q27 on 2026-11-28; done the same day, session 7, by the frontend agent: one default rule for links, buttons and fields; 3 tests added to `tests/test_dashboard.py`; 25 mutation checks; 230 tests pass; not yet seen in a browser)
  - Why: seven places carry Tailwind's `transition` utility (search box, refresh button, previous, next, sync button, and the two links of the row template). It uses Tailwind's own 150 ms and curve, which happen to equal `--motion-fast` and `--motion-ease-standard` today. If a token is tuned, these stay behind, and the page moves with two clocks.
  - Files: `frontend/index.html`, `tests/test_dashboard.py`.
  - Steps: list every `transition` utility in the markup and in the script's templates and what each actually changes (colour, background, ring, opacity for `disabled`). Replace them with one or two small classes in the `<style>` block that name their properties and use the tokens, or keep the utility and set its duration and curve from the tokens if the CDN build allows it without inline config. Colour transitions are not movement and stay outside the opt-in block.
  - Tests: text checks: no bare Tailwind `transition` utility left in markup or templates; the replacement names its properties (no `all`) and uses tokens.
  - Done when: tests pass. After Q27a; independent of Q27b.
  - **Session 7, 2026-11-28** (from Q27b): since Q27b there is a default with no weight, `:where(button, a[class*="px-"]) { transition: transform ... }`. When the Tailwind `transition` class is taken off a button here, that default takes over and eases only `transform`; the colours would then change at once. So the replacement class must list the colour properties and `transform` together, or the default must be widened in the same step.
  - Result:
    - What the seven change between states, listed first: search box (focus: background and ring); refresh button (hover: background and text colour; press); previous and next (hover: background; disabled: opacity; press); sync button (hover: background; disabled: opacity; press); row title link (row hover: text colour); row "View" link (hover: border, background, text colour; press). So the properties in use are colour, background colour, border colour, opacity and, for the press, transform.
    - One default for everyone, outside the reduced-motion block: `:where(a, button, input)` names `color, background-color, border-color, opacity` with `--motion-fast` and `--motion-ease-standard`. By element and with no weight, so a control added later is covered and any rule that needs something else simply says so. A colour change is not movement, so it stays for users who asked for reduced motion.
    - The press list, inside the opt-in block only: Q27b's `:where(button, a[class*="px-"])` now repeats that list and adds `transform`. With reduced motion a button fades its colour and does not move; with motion allowed it does both. This is the point noted above after Q27b, solved by widening the list in the same step.
    - `.nav-item` lost its own transition line and its Q27b patch line: the default gives it the same values.
    - All seven bare `transition` classes are gone from the markup and from the row template. The row HTML differs only by that class on its two links; the three Node checks pass unchanged.
    - Search box ring: Tailwind draws it as a `box-shadow`, which is not in the list, so the ring appears at once while the background fades. The outline of Q27a is the real focus indicator.
    - Other Tailwind motion utilities in the page: only `animate-pulse` on the "Engine active" dot (already on Q13). No `duration-*`, `ease-*` or `delay-*`.
    - Tests added: `test_no_tailwind_transition_utility_is_left_in_markup_or_templates`, `test_links_buttons_and_fields_fade_their_colours_from_the_tokens_for_everyone` (both red first), `test_the_default_names_exactly_what_the_controls_change_between_states` (green at once; it fails when a control gains a state change that nobody decided about). Changed: the Q27b press test follows the widened list, and the Q27b pin over all transitions now also allows `border-color`, which the "View" link needs.
    - Mutation checks (`.venv/tmp/dash/mutate_q27c.py`, 25, page compared byte for byte afterwards): all caught.
    - Left as it is: the two selects change their focus border at once (a `select` is not in the default; adding it is one word, for whoever touches the filters next).
    - Not checked, on Q15: the default applies before Tailwind's stylesheet has arrived, so if the page is painted unstyled for a moment, controls may fade into their colours once on load.

- [ ] Q28 Cross-fade when the table changes
  - Why: filter, sort and page change replace the rows abruptly.
  - Files: `frontend/index.html` (`applyFilters`, `renderTable`).
  - Steps: wrap the update in `document.startViewTransition` where the browser has it and reduced motion is off; plain update otherwise (progressive enhancement, no polyfill). Keep it under 200 ms so typing in the search box never feels slow; consider leaving search out.
  - Tests: Node: with a stub `startViewTransition` the render runs inside it; without it, and with reduced motion, the render runs directly.
  - Done when: tests pass. After Q23.

- [ ] Q29 Chart draws in (only if the chart stays, see Q13)
  - Why: a line that draws itself is the classic dashboard touch, but today's chart is fixed decoration (Q13). Animating invented data would make it worse.
  - Files: `frontend/index.html` (`renderChart`).
  - Steps: after Q13 has put real data behind the chart: the line draws with `stroke-dashoffset`, the fill fades in after it, once per data change.
  - Tests: Node: the path gets the class only when the data changed.
  - Done when: tests pass. After Q13 and Q22.

- [x] Q30 The table footer says "No opportunities yet" while the skeleton is up (split from Q24 on 2026-11-28, found by the frontend agent; **read**; done 2026-11-28 in session 8 by the frontend agent: `setFooter(text)`; 2 text tests; Node check 17/17; 4 mutations seen)
  - Why: `<span id="pagination-info">` holds the fixed text "No opportunities yet" until the first answer. Under eight loading rows that reads as a result, and it is wrong for anyone who has leads.
  - Files: `frontend/index.html` (`showSkeleton`, `loadLeads`), `tests/test_dashboard.py`.
  - Steps: while the skeleton is up the footer says "Loading opportunities…"; set it in `showSkeleton()`. Every way out must reset it: a good answer already rewrites it in `renderTable`; the error path does not touch the footer today, so give it a text there (for example "Could not load opportunities"). The previous and next buttons stay disabled meanwhile.
  - Tests: Node (extend `run_q24.js`): loading text before the first answer; the usual text after; after a failed first load the footer says neither "Loading" nor a count. Pytest text check that the loading text is set only in `showSkeleton`.
  - Done when: tests pass and a mutation (error path leaves the loading text) fails the Node check. After Q24.
  - Result (session 8, 2026-11-28):
    - Code in `frontend/index.html` (+8 lines, 539 now): new helper `setFooter(text)` writes `#pagination-info` and switches `#prev-page` and `#next-page` off. `showSkeleton()` calls `setFooter('Loading opportunities…')`, the only place that text exists. The `catch` of `loadLeads` calls `setFooter('Could not load opportunities')` inside the existing `if (showError || first)`, next to the error row. Ids and markup unchanged.
    - Found on the way and fixed with it: the page buttons were enabled while loading and after a failed first load, because nothing switched them off before the first `renderTable`. A click did nothing, but they looked usable. That is why the helper sets text and buttons together: the two cannot disagree.
    - Decisions: the footer text sits in the same condition as the error row, so a silent refresh that fails keeps rows, count and buttons, and a refresh the user asked for that fails shows the error row with its own footer; no full stop, like the other footer texts; "Could not…" echoes the toast; "No opportunities yet" stays in the HTML, where it is seen only if the script dies before loading, and then the table really is empty.
    - Tests in `tests/test_dashboard.py`: `test_footer_says_loading_only_while_the_placeholders_are_up` and `test_error_row_brings_its_own_footer_text_and_no_page_to_turn_to`; no existing expectation changed.
    - Node (`node .venv/tmp/dash/run_q30.js [page]`, scratch, written fresh; re-run by the main session): 17 of 17, among them loading text and both buttons off before the first answer, a filter change during loading, the count after a good answer, a silent refresh that fails, a failed refresh the user asked for, a failed first load by network error and by HTTP 500, a retry after it.
    - Mutations on a copy under `.venv/tmp/mut/q30/`: error path sets no footer (pytest 1 failed, Node 13/17); `showSkeleton` sets no text (2 failed, 15/17); footer set outside the condition (1 failed, 16/17); helper leaves the buttons alone (1 failed, 11/17).
    - Left alone, now items: Q33 (old leads come back after a failed refresh) and Q34 (an answer that is not a list). Read only: the two page buttons have no `disabled` attribute in the HTML, so they are on until the script runs.

- [ ] Q31 Loading is not announced to screen readers (split from Q24 on 2026-11-28, found by the frontend agent; **read**)
  - Why: `aria-busy="true"` only tells assistive software to hold back updates from the table body, and the placeholder rows are `aria-hidden`. A screen-reader user hears nothing while the first load runs and nothing when it ends.
  - Files: `frontend/index.html`, `tests/test_dashboard.py`.
  - Steps: one visually hidden element with `role="status"` (polite live region) near the table; text "Loading opportunities" at the start of the first load, then "N opportunities loaded" or the error sentence. The toast already has `role="status"`, so do not announce the failure twice. Decide with Q30 whether the footer text itself can be that live region (one element, one text, less to keep in step).
  - Tests: Node: the status text at each of the three moments; pytest text check that the element exists with `role="status"` and no inline `style`.
  - Done when: tests pass. After Q24; easier after Q30. Listening with a real screen reader is a point for Q15.
  - **Session 8, 2026-11-28** (from Q30, the frontend agent's view on the question above): do not make the footer the live region. It changes with every keystroke in the search box and every page turn, so it would talk constantly, and it would announce a failure a second time after the toast. A separate hidden status element stays the plan.
  - **Session 7, 2026-11-28** (from Q26): the sync button's rotating icon is an `<svg>` without `aria-hidden`, while the new tick has it. Go through the decorative icons of the page in this item and mark them all the same way.

- [ ] Q32 No search on small screens (found by the frontend agent on 2026-11-28 during Q27a; **read**)
  - Why: the search box is hidden below Tailwind's `sm` width (640 px). On a phone or a narrow window there is no way to search leads at all; the score filter and the sort stay.
  - Files: `frontend/index.html`, `tests/test_dashboard.py`.
  - Steps: show the search box at every width: either let it take the full row above the table on small screens, or put it next to the two selects. Keep its id (`search-input`), since the script and the Node checks use it.
  - Tests: text check: the search box and its wrappers carry no `hidden` class that depends on width.
  - Done when: the test passes. How it looks at 360 px is a point for Q15.

- [x] Q33 After a failed refresh, a filter change brings the old leads back under the error row's place (found by the frontend agent on 2026-11-28 during Q30; **read**; done the same day in session 8 by the frontend agent, in three steps: state `everLoaded`; 2 text tests, 3 existing pins changed; Node check 50/50; 5 mutations seen)
  - Why: when a refresh the user asked for fails, the table shows "Backend unavailable" and the footer "Could not load opportunities", but `allLeads` still holds the leads of the last good answer. Typing in the search box or changing a filter then runs `renderTable`, and the old rows return with their count, with nothing saying they are stale.
  - Files: `frontend/index.html` (`loadLeads`, `renderTable`), `tests/test_dashboard.py`.
  - Steps: decide one of two: (a) keep the old rows on a failed refresh and say so (toast plus "Updated …" left at the old time), which is what the silent path does already; or (b) remember the failed state so that `renderTable` keeps the error row until the next good answer. (a) is less code and loses no data on screen.
  - Tests: Node: after a failed refresh a filter change shows what the choice says; pytest text check for the one place that decides it.
  - Done when: tests pass and a mutation fails. After Q30.
  - **Session 8, 2026-11-28** (seen by the frontend agent in Node during Q34): two cases to cover. After a failed first load a filter change replaces the error row with the empty state ("No matching opportunities", footer "No opportunities found"), which reads as "you have no leads" although the load failed. After a failed refresh over a good list the old rows come back with their count and the page buttons work. Option (b) answers the first case; option (a) does not, so (a) needs a rule for "nothing was ever loaded".
  - Result (session 8, 2026-11-28):
    - Decision (design is left to the main session by the owner): one rule in place of options (a) and (b). **The table always shows the last good answer. Only when there has never been one does it show the error row, and then it stays until a load succeeds.** Reason: leads are still worth reading while the backend is down, and their "Updated" time says how old they are; a table that was never filled has nothing to keep.
    - Code in `frontend/index.html` (549 lines now): new state `let everLoaded = false`. `renderTable` holds back with `if (skeletonShown || !everLoaded) return;`, so search, filter, sort and page changes leave the error row alone. In `loadLeads`, after the answer is checked and counted: `const before = everLoaded; everLoaded = true; skeletonShown = false; try { applyFilters(!first); } catch (error) { everLoaded = before; throw error; }`. The outer `catch` writes the error row and the error footer only `if (!everLoaded)`; the toast keeps its old condition (`showError || first`).
    - What changed for the user: a refresh that fails, asked for or silent, leaves rows, count, page buttons and the "Updated" time as they are; the toast is the only sign, where a toast was shown before. A failed first load shows the error row until a load succeeds.
    - Three steps, and why. Step 1 set `everLoaded = true` before the render (the render needs it to pass the gate). The agent stopped: a first answer that the stats accept but the table cannot draw (`[{title:'t', source: 5}]`) left the placeholders and "Loading opportunities…" up for good. Step 2, the main session's fix, saved the value before the attempt and put it back in the `catch`. The agent built it and stopped again: with two loads out at once the saved value is stale, so a refresh that fails after the first load succeeded took the claim back and wiped good rows. Step 3, the agent's proposal: the attempt that makes the claim takes it back, in one block with no `await` between the read and the end of the render, so the value put back cannot be stale. No false case found in this version.
    - Tests in `tests/test_dashboard.py`: `test_an_answer_counts_once_shown_and_only_its_own_attempt_takes_the_claim_back` (the three writers of `everLoaded`, the block pinned whole, no `await` from `allLeads = leads;` on) and `test_a_failed_load_writes_the_error_row_only_into_a_table_that_never_had_an_answer`. Changed pins, each reported: the Q24 test (the gate is wider, `applyFilters(!first);` now stands inside a `try`), the Q30 test (the condition around row and footer is `if (!everLoaded)`, no longer `if (showError || first)`).
    - Node (`node .venv/tmp/dash/run_q33.js [page]`, re-run by the main session): 50 of 50: failed first load then search, filter, sort and page change; failed refresh over a good list, asked for, silent and with a non-list answer; an undrawable first answer; two loads out at once in both orders and both failing; failed first load, failed retry, good retry. Changed on purpose in the older scripts: two checks of `run_q30.js` and four of `run_q34.js` that expected the error row after a failed refresh now expect the old rows; both scripts are green (17 and 33).
    - Mutations on a copy under `.venv/tmp/mut/q33/` (pytest failed, then `run_q33`, `run_q30`, `run_q34`): old condition back (3; 37/50, 15/17, 29/33); gate does not hold back (2; 45/50); claim made at the attempt (1; 36/50, 12/17, 29/33); take-back removed (2; 46/50, the four undrawable-first-answer checks; repeated by the main session); the stale version of step 2 put back (2; 47/50, the overlap checks).
    - Left alone: when a refresh succeeds first and the first load then fails, the rows stay but the toast "Could not connect to the LeadSense API." appears over fresh rows (on Q10); a silent load that fails while the first load is still out now writes the error row without a toast, and the first answer then replaces it; `skeletonShown` in the gate is implied by `!everLoaded` and was kept so the Q24 pins stay; after a failed first load the stat cards show "—" and "Waiting for sync"; bad list elements are Q35.

- [x] Q34 An answer from `GET /leads/` that is not a list breaks the page later (found by the frontend agent on 2026-11-28 during Q30; **read**; done the same day in session 8 by the frontend agent: checked before it is stored; 1 text test; Node check 33/33; 2 mutations seen)
  - Why: `allLeads = await response.json()` is stored before anything checks it. If the answer is an object or `null` (a proxy's error page in JSON, a changed API), the first render throws and shows the error row, but `allLeads` now holds the bad value, so every later filter change throws again.
  - Files: `frontend/index.html` (`loadLeads`), `tests/test_dashboard.py`.
  - Steps: read the answer into a local name, `if (!Array.isArray(...)) throw`, and assign `allLeads` only then, so a bad answer leaves the last good list in place.
  - Tests: Node: an object answer on the first load and on a refresh gives the error path, and a filter change afterwards does not throw.
  - Done when: tests pass and a mutation (check removed) fails the Node check.
  - Result (session 8, 2026-11-28):
    - Code in `frontend/index.html`, `loadLeads` (one line became four, 542 lines now): `const leads = await response.json();`, then `if (!Array.isArray(leads)) throw new Error('API answer is not a list');`, then `allLeads = leads;`. The throw goes down the existing `catch`, so the error row, the footer and the toast are those of any failed load, and the last good list stays stored.
    - Correction to the "Why" above: a page turn never threw. In the old code search, filter and sort threw (`allLeads.filter is not a function`); the page turn reads `filteredLeads`.
    - Test in `tests/test_dashboard.py`: `test_an_answer_is_stored_only_after_it_is_known_to_be_a_list` pins the order of the three lines and that `allLeads` is only ever assigned `[]` or the checked `leads`. No existing expectation changed.
    - Node (`node .venv/tmp/dash/run_q34.js [page]`, scratch; re-run by the main session): 33 of 33: object, `null`, string and number as the first answer and as the answer to a refresh, loud and silent; a good list after a bad answer. `run_q30.js` still 17 of 17.
    - Mutations on a copy under `.venv/tmp/mut/q34/` (the first repeated by the main session): check removed, and assignment moved back in front of the check. Both give the same result, because both are the same fault seen from two sides: pytest 1 failed, Node 13 of 33.
    - Left alone, now Q35: the same trap for the elements of a list. Left alone, already on Q10: after a sync whose silent reload fails, the "added" toast and the tick still show.

- [x] Q35 A list with a bad element breaks the page the way a non-list answer did (found by the frontend agent on 2026-11-28 during Q34; **confirmed** in Node; done the same day in session 8 by the frontend agent, in three steps: `isLead`; 2 text tests, 1 pin changed; Node check 121/121 with 5,000 random leads)
  - Why: Q34 checks that the answer is a list, not what is in it. `[null]`, or a lead whose `tech_stack` is a number or JSON text that is not a list (`'"python"'`), is stored, the first render throws and shows the error row, and from then on every filter change throws again. Harmless: a list of numbers, or a lead without a title, renders as "Untitled opportunity" rows. Related, on Q10: a `source` that is not a string makes the row template throw.
  - Files: `frontend/index.html` (`loadLeads`, the tag reader near `JSON.parse(lead.tech_stack`), `tests/test_dashboard.py`.
  - Steps: decide one of two: (a) refuse the whole answer when any element is not a plain object (same path as Q34), and make the tag reader return a list for any stored value; or (b) drop bad elements and show the rest. (a) is smaller and keeps "what is stored can be rendered" as the one rule; the API itself never sends such rows, so nothing real is lost.
  - Tests: Node: each bad element on a first load and on a refresh; a filter change afterwards does not throw; pytest text check for the place that decides it.
  - Done when: tests pass and a mutation fails the Node check. After Q34.
  - **Session 8, 2026-11-28** (seen in Node by the frontend agent during Q33; this item is now the next one for the dashboard):
    - First answer `[null]`: the error row stays (the stats throw before the answer counts), but search and sort throw, because `applyFilters` runs over `allLeads` before `renderTable`'s gate is reached.
    - First answer `[{title:'t', source: 5}]`: error row and footer, no throw afterwards (Q33), but the stat cards already say 1 lead, because the stats are written before the render.
    - Refresh answering `[null]` over a good list: old rows, count and stats stay, with a toast; search and sort throw; a page turn works on the old list. Refresh answering `[{source: 5}]`: old rows and count stay, the stat cards say 1; search and sort throw; a page turn does nothing. A good refresh recovers both.
    - Choice made with the agent's advice: (a), check the elements before storing. A third idea, putting `allLeads` and the filtered list back to their previous values when an attempt fails, was looked at and dropped: it only catches what the first page draws (a bad lead on page 2 is accepted and throws on the page turn), and the stat cards would need undoing too. Add to the steps: write the stats only after the elements are checked.
  - Result (session 8, 2026-11-28):
    - Rule: **what is stored can be shown.** The answer is refused as a whole, on the path of a failed load, unless every element is a lead the page can count, filter, sort and draw. The API only ever sends well-formed leads, so a refusal costs nothing real.
    - Code in `frontend/index.html` (564 lines now): `isLead(value)`: a plain object; `source` empty or text (the row template slices it); `title`, `author`, `comfort_score`, `score` and `created_at` each absent, null, text, a number or a boolean; every tag, as `techStack` returns it, text, a number or a boolean; the score as `scoreOf` reads it finite and not below 0. In `loadLeads`, after the list check and before `allLeads = leads`: `if (!leads.every(isLead)) throw new Error('API answer holds an element that is not a lead');`. `techStack` now always returns a list: text that parses to something else is one tag. Q33's take-back around the render stays as a second line of defence.
    - Three steps, and why. Step 1 followed the brief "as loose as the readers allow": the agent went through every reader and found that almost nothing throws (only `null`, a truthy `source` that is not text, and an object whose `toString` is not a function), so the first check was "converts to text without throwing". The agent stopped at a lead with `comfort_score: 'high'`: it threw nowhere, was counted, could never be drawn (its score fails every filter) and made the average card say "NaN". Step 2, decided by the main session: the bar is showing, not "does not throw": a finite score, and printed fields that are text, numbers or booleans, stated as a list of allowed kinds in place of try-and-catch. The agent's 3,000 random leads then showed 24 that no filter drew, all with negative scores. Step 3: the score must also be 0 or more ("All scores" means a minimum of 0, and the owner's scale starts at 0). 5,000 random leads: the 154 that pass all load, are drawn under "All scores", keep the average a number, and none fires the take-back.
    - Closed with it: the four cases in the note above. A refused answer never reaches the stats, so the cards no longer say "1" under the error row; search, filter, sort and page turns no longer throw after a bad answer, first or refresh; a bad lead at position 12 of 20 is refused although page 1 would draw.
    - Tests in `tests/test_dashboard.py`: `test_every_element_is_checked_before_the_answer_is_stored` and `test_tag_reader_gives_a_list_for_every_value`. Changed pin: the Q34 pattern allows the one new line between the list check and the assignment. Changed scratch check: the undrawable answer of `run_q33.js` is now refused earlier, so that scenario breaks the row template on purpose to keep exercising the take-back.
    - Node (`node .venv/tmp/dash/run_q35.js [page]`, re-run by the main session): 121 of 121; the other three stay green (17, 50, 33).
    - Mutations on a copy under `.venv/tmp/mut/q35/` (`run_q35` out of 121 in the last step, out of 113 or 87 in the earlier ones; each also fails a pytest test): element check removed (43/87; repeated by the main session on the final version, 43/121); check after the assignment (43/87); plain-object (75/87); `source` (76/87); finite score (102/113); `title` (106/113); `author`, `comfort_score`, `created_at` (108/113 each); `score` (111/113); tag condition (96/113); null tags allowed (109/113); `>= 0` (112/121); `techStack` fix undone (79/87). Every condition is tested and needed.
    - What still passes and how it looks, for the record: a missing or null title shows "Untitled opportunity"; `title: 5` shows "5" and `title: true` shows "true"; a null author "Unknown"; an empty source "L" and "—"; a score of `'3'` is 3, empty text or null is 0, `true` is 1, `-0` is 0; `tech_stack: 5` is one tag; an empty-text tag is an empty chip; `created_at: true` or a small number is a 1970 date; any odd `url` links to "#". Refused though it could arguably mean "no tags": the text `null` as `tech_stack`. `1e999` is read by `JSON.parse` as Infinity and refused.
    - Left alone, on Q12: a tag named `constructor` or `toString` still breaks the top-stack card.

- [x] Q36 With two loads out at once, the answer that lands last wins (found by the frontend agent on 2026-11-28, session 9, during Q26b; **confirmed** in its Node check, where loads are ended in either order; done the same day by the frontend agent: `loadsStarted`, `shownLoad` and two comparisons in `loadLeads`, the error row waits for `loadsOut === 1`; 3 new tests, 6 pins updated; Node check of 5,345 cases; 7 mutations seen; 313 tests pass; not yet seen in a browser)
  - Why: every `loadLeads` writes the table, the stats, the "Updated" time and its toast when its own answer arrives. A refresh pressed during the first load, or during a sync's reload, gives two answers; if the older request answers last, its older list replaces the newer one. Two more faces of the same thing: a refresh that fails during the first load puts up the "Backend unavailable" row while the first load is still out, and a first load that fails after a refresh worked shows the "Could not connect" toast over rows that were just loaded (the note of session 8 on Q10).
  - Files: `frontend/index.html` (`loadLeads`), `tests/test_dashboard.py`.
  - Steps: number each load when it starts; only the newest one started may write rows, stats, time, the error row and the toast, an older one ends in silence. `loadsOut` (Q26b) stays as it is: an ignored answer still ends its load. Decide whether a newer load that fails should let an older good answer through.
  - Tests: Node: two loads, ended in both orders, for good/good, good/failed and failed/good; pytest text check that the writes sit behind one comparison.
  - Done when: tests pass and a mutation (no comparison) fails. Small; after Q26b.
  - Result (session 9, 2026-11-28):
    - Decided by the main session before the brief, which settles the open question in the steps above. Three rules. (1) The screen never goes back to an older request: a good answer is shown unless the answer of a newer load is already shown. The comparison is with the newest answer *shown*, not the newest load *started*: when the newer load fails, the older good answer is the best there is, and "only the newest started may write" would leave an error row up although a good answer arrived. (2) A failure that is older than the screen says nothing. (3) The error row waits for the last load out, because one that is still out may yet bring rows. The agent was told to walk every order of two loads through the rules first and to stop if the screen showed something false; it found none.
    - Page: `let loadsStarted = 0` and `let shownLoad = 0` beside `loadsOut`. `loadLeads` takes `const mine = ++loadsStarted;` before `trackLoad(1)`, so before anything is waited for. `if (mine < shownLoad) return;` stands once before `allLeads = leads;` and once in the `catch` after `console.error`; both leave through the `finally`, so `loadsOut` still steps down. `shownLoad = mine` is set beside `everLoaded = true` and taken back with it (`shownBefore`) when the render throws. The error row's condition is `!everLoaded && loadsOut === 1`. `forceSync` is untouched: its toast and tick show even when its reload's answer was dropped, because the sync worked and the table is newer.
    - Tests added (`tests/test_dashboard.py`): `test_each_load_takes_its_number_when_it_starts_before_anything_is_waited_for`, `test_a_load_older_than_the_answer_on_the_screen_changes_nothing_and_says_nothing`, `test_error_row_waits_for_the_last_load_out`. Pins changed openly, none loosened: the error row's condition in three tests (Q24's `test_skeleton_is_for_the_first_load_only_and_every_way_out_removes_it`, Q30's `test_error_row_brings_its_own_footer_text_and_no_page_to_turn_to`, Q33's `test_a_failed_load_writes_the_error_row_only_into_a_table_that_never_had_an_answer`); the exact claim block in `test_an_answer_counts_once_shown_and_only_its_own_attempt_takes_the_claim_back`; the lines before the store in `test_an_answer_is_stored_only_after_it_is_known_to_be_a_list` and `test_every_element_is_checked_before_the_answer_is_stored`.
    - Node (`node .venv/tmp/dash/run_q36.js [page]`, grown from `run_q26b.js`, re-run by the main session): 5,345 of 5,345. Two loads in both orders for good/good, good/failed, failed/good and failed/failed, as first load plus refresh and as refresh over a good list, with rows, stats, footer, toast, placeholders and the `loading` class checked after every step; three loads; a render that throws for the newer answer. `run_q26b.js` still gives 503 unchanged.
    - Mutations on copies in `.venv/tmp/mut/q36/` (pytest / `run_q36` / `run_q26b` failures): no comparison for good answers 4 / 219 / 0; newest started instead of newest shown 4 / 564 / 6; failures always speak 2 / 93 / 0; the error row does not wait 4 / 56 / 0; the number not taken back 1 / 2 / 0; the number taken after the answer 1 / 350 / 1; failures compared with the newest started 2 / 122 / 0. The main session repeated the first and the fourth on its own copy and got the same numbers.
    - Found and left alone: when a load fails and a good answer lands just after, the failure toast stays over the new rows for its 3.2 s (it was true when it was written; noted on Q10); if the other load never ends, the placeholders stay although a load failed (Q37); `shownLoad > 0` and `everLoaded` say the same thing, both kept (noted on Q10).

- [x] Q37 The page's requests have no time limit (found by the frontend agent on 2026-11-28, session 9, during Q26b; **read**; done the same day by the frontend agent: `withTimeLimit(ms, work)` with `LOAD_LIMIT_MS = 10000` and `SYNC_LIMIT_MS = 20000`, the body read inside the limit; 3 new tests, 2 pins updated; Node check of 5,570 cases; 7 mutations seen; 344 tests pass; not yet seen in a browser)
  - Why: `fetch` waits as long as the browser does. A load that never ends keeps the refresh icon turning and, in `forceSync`, leaves the sync button disabled with "Syncing GitHub…" for good; only a page reload helps. The server side has its limits (S4a: 10 s for GitHub; S16e: 30 s for a body), the page has none.
  - Files: `frontend/index.html` (`loadLeads`, `forceSync`), `tests/test_dashboard.py`.
  - Steps: `signal: AbortSignal.timeout(ms)` on both requests, with the time as one constant (longer than the server's 10 s for a sync); a timeout ends as the failure path that exists (toast, class off, button enabled). Check that `AbortSignal.timeout` exists in the owner's browser, or build it from `AbortController` and a timer.
  - Tests: Node: a request that is never answered ends by the stub clock, with the toast, no `loading` class and an enabled sync button; pytest text check that every `fetch(` carries a signal.
  - Done when: tests pass and a mutation (no signal) fails. Easier after Q36.
  - **Session 9, 2026-11-28** (from Q36): since Q36 the error row waits for the last load out. A load that never ends therefore also keeps the placeholders up after another load has failed, with only the toast as a sign. A time limit ends that too; test it here: one load fails, the other is never answered, and after the limit the error row is there.
  - Result (session 9, 2026-11-28):
    - Decided by the main session before the brief. One helper built from `AbortController`, `setTimeout` and `clearTimeout`, not `AbortSignal.timeout(ms)` as the steps above suggest: it works in every browser that has `fetch`, there is one path to test instead of a feature check with a fallback, and the timer is gone as soon as the work ends. The limit covers the whole request, the `fetch` and the reading of the body, because a server can send headers and then stall. 10 s for a load (a local database read) and 20 s for a sync (the server allows GitHub 10 s, and the page should hear the server's own answer rather than give up first). A request that runs out ends on the failure path that exists, with no new wording.
    - Page: constants `LOAD_LIMIT_MS` and `SYNC_LIMIT_MS` at the top of the script. `withTimeLimit(ms, work)`: a controller, a timer that aborts it, `return await work(controller.signal)`, `clearTimeout(timer)` in `finally`. In `loadLeads` and `forceSync` the `fetch` (with `signal` in its options), the `ok` check and `return response.json()` sit inside the limited work. The Q36 numbering is untouched: a load that ran out is a failed load with its own number.
    - Tests added (`tests/test_dashboard.py`): `test_every_request_runs_inside_a_time_limit_with_its_signal_on_the_fetch_and_its_body_read_inside`, `test_time_limit_helper_aborts_by_a_timer_that_it_clears_however_the_work_ends`, `test_both_limits_are_named_constants_and_a_sync_may_take_longer_than_a_load`. Pins changed to the new exact wording of the line that reads the body, none loosened: `test_an_answer_is_stored_only_after_it_is_known_to_be_a_list` (Q34) and `test_every_element_is_checked_before_the_answer_is_stored` (Q35).
    - Node (`node .venv/tmp/dash/run_q37.js [page]`, grown from `run_q36.js`, re-run by the main session): 5,570 of 5,570. Its stub `fetch` honours the signal as a browser does (a pending `fetch` and a pending `json()` reject with an `AbortError`) and its clock is moved by hand: a first load never answered; a refresh over a good list never answered; headers that arrive and a body that never does; one load failed and the other never answered (the note above: placeholders until the limit, then the error row); a sync never answered (button enabled, old text, "Sync failed", no tick, at the longer limit); a sync that works with a reload that runs out; an answer in time leaves no timer; an answer after the abort changes nothing.
    - The two older scripts: a `node:vm` context has no `AbortController`, so `run_q26b.js` and `run_q36.js` fail when run plainly against the new page (3 passed, 3 failed). They pass unchanged, 503 and 5,345, with `node --require ./with_abort.js run_q36.js` from `.venv/tmp/dash/`: a six-line preload that adds that one global to the context. A departure from "must still pass unchanged", reported as such; the scripts themselves were not touched.
    - Mutations on copies in `.venv/tmp/mut/q37/` (pytest / `run_q37` failures; the two older scripts never move their clock and see none): no signal on the load's `fetch` 1 / 22; none on the sync's 1 / 13; the timer never started 1 / 67; the timer not cleared 1 / 24; the load's body read outside the limit 3 / 8; the sync's 1 / 4; the limits swapped 1 / 58. The main session repeated the third and the last on a clean copy and got the same numbers.
    - Found and left alone, noted on Q10: after a sync that ran out the toast says "Sync failed. Check that the backend is running." although the server may still finish, and its leads then appear with the next load; when a sync works and its reload runs out, the "added" toast and the tick show, and the button can stay busy for up to 30 s (20 + 10); no test ties the page's 20 s to the server's 10 s.

- [ ] Q15 Checks that nobody has run yet (**tester**: "could not test")
  - Why: everything so far was tested offline with a fake GitHub and without a browser. These need the owner, or the owner's permission, because they use the network or a real browser.
  - Steps:
    1. Open the dashboard in a real browser on port 5500 against a running API: layout, fonts, the sync button, a blocked origin.
    2. Build a fresh `.venv` from `requirements-dev.txt` on a clean machine (and on Windows, where the project started).
    3. One real `POST /leads/sync` against GitHub, to compare the real answer with the fake.
    4. Run the server with the scheduler on for one interval; run with `--reload`.
    5. Try a non-SQLite database, where the `String(255)` limits are enforced.
  - Done when: each line has a result written in the journal.
  - **Motion, 2026-11-28**: nobody has seen the animations of Q22 to Q29 in a browser (the agents cannot open one). To look at by a person: the entrance on load, the same page with "reduce motion" switched on in the system settings, a slow network (Q24), and 60 frames per second in the browser's performance panel. After Q22 in particular: the order and feel of the entrance, whether anything jumps when Tailwind's styles arrive from the CDN, the toast coming and going, the pulsing sync icon under "reduce motion", and the page with the API down (every block must be visible). After Q23: the row stagger on load, refresh, sync and page change; no replay while typing, filtering or sorting; whether the rise shows on a `<tr>` at all (older Safari may only fade); the row divider lines during the fade.
  - **Skeleton, 2026-11-28 (Q24)**: to look at in a browser with a slowed network: whether the table keeps its height and column widths when real rows replace the placeholders (the placeholder widths are guesses, and a lead with many tech chips wraps and is taller); the shimmer's speed and contrast on the grey bars; the same with "reduce motion" on (bars should pulse, not sweep); that the first rows appearing without a stagger looks right after the section's fade-up (see the note on Q23).
  - **Count-up, 2026-11-28 (Q25)**: to look at in a browser: whether the digits of the stat cards stay in place while counting (this depends on the Space Grotesk font having tabular figures; if it has none, the class does nothing and a font fallback or fixed width is needed); whether the numbers counting from zero while the table skeleton shimmers is too much movement on first load; that with "reduce motion" on the numbers simply appear.
  - **Sync tick, 2026-11-28 (Q26)**: to look at in a browser: the tick after a sync (size, the 1.6 s it stays, its green on the button's light background), with and without "reduce motion"; a second click while the tick shows.
  - **Refresh icon, 2026-11-28 (Q26b)**: to look at in a browser with a slowed network: the refresh icon pulsing with "reduce motion" on and turning with it off; that it keeps going when a refresh is pressed during a sync and stops only when both are done; that the button keeps keyboard focus after a refresh.
  - **Counted bodies, 2026-11-28 (S16b)**: against a running server: a chunked upload above 64 KB to `POST /leads/` gets 413; what the client sees when it is cut off in mid-upload.
  - **Focus ring, 2026-11-28 (Q27a)**: by keyboard in a browser: Tab through every control and see the ring each time (blue on light areas, white in the sidebar and the sync banner); whether the ring is cut off at the rounded edge of the table card; that a mouse click on a button leaves no ring.
  - **Closing after a 413, 2026-11-28 (S16d)**: against a running server: whether a client that is still uploading receives the 413 before the connection is reset, and how a proxy in front behaves.
  - **Press and lift, 2026-11-28 (Q27b)**: in a browser: press each button (it should shrink a little and come back), hover the stat cards (2 px up); decide whether cards that cannot be clicked should lift at all; on a phone, that cards do not stay lifted after a tap and what a pressed button shows.
  - **Slow body, 2026-11-28 (S16e, S16g)**: against a running server: send a body and stall; the 408 should arrive after 30 s and the connection close. Open a connection and send nothing: it stays open (S16g).
  - **Transitions from the tokens, 2026-11-28 (Q27c)**: in a browser: hover and focus each control and see the colours fade as before; reload a few times and watch whether buttons and links fade into their colours on first paint (the page's own rule exists before the Tailwind CDN styles arrive; if this shows, it is one more reason for local CSS, D3).
  - **Closing unread bodies, 2026-11-28 (S16f)**: against a running server: attach a large body to `GET /leads/` and see the 200 arrive and the upload stop; check that the dashboard's own page loads and syncs reuse their connection (browser network panel, connection id).
  - **Body limit, 2026-11-28 (S16a, S16d)**: against a running server: send a 2 MB body and see the 413 arrive, and whether the server goes on receiving the rest (S16d); send a chunked body (S16b).

- [ ] Q16 Ask GitHub only for what changed (conditional requests)
  - Why: the job sends the same search every hour and usually gets the same answer. GitHub returns an `ETag` header; sending it back as `If-None-Match` gives `304 Not Modified` with no body when nothing changed, and a 304 does not count against the rate limit for authorised requests. Recommended 2026-11-27.
  - Files: `app/services/github.py`.
  - Steps: keep the last `ETag` per keyword in memory (lost on restart, which only costs one full request); send `If-None-Match`; treat 304 as "no new leads" (empty list), not as an error. Do after S4, which sets the headers and the token.
  - Tests: the fake GitHub answers 200 with an `ETag`, the second call sends it; a 304 answer gives `[]` and no `ProviderError`.
  - Done when: tests pass.

- [ ] Q17 Skill level history (the "progression" in the README)
  - Why: the README calls LeadSense a "skill progression engine", but skill levels are fixed numbers in `scorer.py` and nothing records how they change. Recommended 2026-11-27.
  - Files: after Q7 (skills in a file or table): new table `skill_levels` (`skill`, `level` 0 to 5, `changed_at`), new migration, `app/services/scorer.py`, one read endpoint, later a small chart on the dashboard.
  - Steps: the newest row per skill is the current level; changing a level adds a row and never edits one; the scorer reads the current levels. Split when started: (1) table and migration, (2) scorer reads it, (3) endpoint, (4) dashboard.
  - Tests: two rows for one skill, the scorer uses the newer; a level outside 0 to 5 is refused; migration test still clean.
  - Done when: tests pass. Needs Q7 first; a write endpoint for levels falls under S33.

- [ ] Q18 Logging is never set up: app lines have no time, level or name, and INFO is lost (**Review 2026-11-28**, **confirmed**)
  - Why: nothing configures logging. Under uvicorn the root logger has no handler, so a warning from `app.services.github` is printed by Python's last-resort handler as a bare sentence ("GitHub sync skipped 2 item(s) that failed validation") next to uvicorn's formatted lines, and every INFO line from the app and from `apscheduler` is dropped. The few diagnostics the app has cannot be placed in time.
  - Files: `app/main.py` (lifespan) or a new `app/core/logging.py`; `tests/test_smoke.py`.
  - Steps: give the `app` logger (and `apscheduler` at WARNING) one stream handler with time, level and logger name; level from a new setting `LOG_LEVEL` (default `INFO`). Do it in the lifespan, so tests that never run the lifespan keep `caplog` untouched. Do together with B10 (job `print` to logger) and before S20 (what may be logged).
  - Tests: after the setup function runs, an `app.*` INFO record is emitted through a handler whose format holds time, level and name; calling the function twice adds one handler, not two.
  - Done when: tests pass.
  - **Docs 2026-11-28** (Python `logging`, checked in the running interpreter): with no configuration, records go to `logging.lastResort`, a stderr handler at level WARNING with no formatter. That is exactly the bare line and the lost INFO seen in the review.

- [ ] Q19 Shutdown leaves the database pool open and cancels a running sync without a word (**Review 2026-11-28**, **confirmed**)
  - Why: the lifespan stops the scheduler and nothing else. The engine is never disposed (0 `dispose()` calls, the pool still holds a connection; `python -X dev` prints `ResourceWarning: aiosqlite ... deleted before being closed`). `scheduler.shutdown()` returns at once while a job is running and the job receives `CancelledError`; the asyncio executor cannot wait for it. A sync cut off between fetch and commit leaves no trace in the log.
  - Files: `app/main.py` (lifespan), `app/services/automation.py`.
  - Steps: `await engine.dispose()` after the `yield` (SQLAlchemy's asyncio guide asks for it); in the job, catch `asyncio.CancelledError`, log one line, re-raise.
  - Tests: run the lifespan with a patched `engine.dispose` and assert one call; cancel a job that waits inside a fake fetch and assert the log line and that the error is re-raised.
  - Done when: tests pass, also under `-X dev -W error`.
  - **Docs 2026-11-28** (SQLAlchemy, `orm/extensions/asyncio.rst`): the asyncio guide ends its examples with `await engine.dispose()` "to close and clean up pooled connections" inside a running event loop. The lifespan's shutdown half is that place.

- [ ] Q20 Alembic cannot alter a table on SQLite, and constraints have no fixed names (**Review 2026-11-28**, **confirmed** on a scratch database)
  - Why: `alembic/env.py` configures the context without `render_as_batch=True`, and `Base` has no `MetaData(naming_convention=...)`. On SQLite `create_unique_constraint` raises `NotImplementedError ... batch mode` and changing a server default raises `OperationalError`. Today's two migrations work and `alembic check` is clean, so nothing is broken; the first migration that changes a column (B3 time zone, B8 nullable `author`, Q9 index) would fail.
  - Files: `alembic/env.py` (both `context.configure` calls), `app/db/base.py`, a new migration only if the convention renames an existing constraint (check with `alembic check`).
  - Steps: `render_as_batch=True`; a naming convention for `ix`, `uq`, `ck`, `fk`, `pk`; run `alembic check`.
  - Tests: part of the migration test described in B8 (`upgrade head`, metadata equal, `downgrade base`); add one scratch migration in the test that adds a unique constraint and see it apply.
  - Done when: tests pass and `alembic check` reports no difference. Do before or with B8.
  - **Docs 2026-11-28** (Alembic, `batch.rst` and `naming.rst`): `context.configure(..., render_as_batch=True)` makes autogenerate write `batch_alter_table` blocks, the only way to alter a table on SQLite. The naming page gives the convention to copy: `ix_%(column_0_label)s`, `uq_%(table_name)s_%(column_0_name)s`, `ck_%(table_name)s_%(constraint_name)s`, `fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s`, `pk_%(table_name)s`. The batch page warns that unnamed constraints cannot be dropped by name on SQLite, which is why the convention comes first.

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
- D3 Dashboard CSS: built Tailwind or hand-written. **Open** (blocks S13, S23). Recommendation (2026-11-27): a CSS file kept in the repo, either built once with Tailwind or written by hand; no CDN script. The page then works offline and can carry a strict Content-Security-Policy. Building with Tailwind needs a one-time download of its tool, hand-written CSS needs none.
- D4 Earlier uncommitted work: **settled for now, 2026-11-27**. It is not in this repository in any form (checked: branches, stash, the five Ink worktrees inside `.ink/`, and the GitHub remote). It can only be in another folder on this machine, which the stay-inside-the-repo rule forbids reading. So the work is redone here, item by item, from this checklist. This changes only if the owner names that folder and allows reading it, or commits and pushes the work from there.
- D5 Commit policy: **open** (see Q1). Recommendation (2026-11-27): one commit per finished checklist item.
- D6 May Q5 (lead status, edit, delete) start before the API key S12? **Open** (2026-11-27). Q5 is written as "after S12", and S12 is on hold by D2. Recommendation: yes, once S10 (host check) and S17 (bind to `127.0.0.1`) are done; with the origin check already in place (S14), those cover a tool that only listens on its own machine.
- D8 May a lead URL point at `localhost`, an IP address or a private network? **Open** (2026-11-28, see S7f). Refuse: no lead can show a link to the owner's own machine or router. Allow: a lead on an intranet tracker can be stored. The URL is only ever a link; the server does not fetch it. No recommendation recorded.
- D7 Which browser origins are trusted by default? **Open** (2026-11-28, see S39). Today: ports 5500 and 8000 on `127.0.0.1` and `localhost`. Port 5500 is also where VS Code Live Server previews any project. Options: (a) one origin on an unusual port for the dashboard; (b) no default origin, and the API serves the dashboard itself (S10), so no cross-origin access is needed at all. Proposal: (b) when S10 is done, (a) until then.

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
| 1 | `POST /leads/sync` answers 500 when GitHub has a new issue (`score=` argument); the job works; no test sends a new issue through the route | high | confirmed, 0 rows | B1, B2 (done 2026-11-27, session 3) |
| 2 | One malformed GitHub item (`user: null`, no `title`, non-object) drops the whole batch: job saves 0 of 3, route 502 | high | confirmed | S15 (already open) |
| 3 | Repeated URL in one batch: uncaught `IntegrityError` in the job, 0 rows | medium | confirmed | B2 (done 2026-11-27, session 3) |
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

## Recommendations of 2026-11-27 (session 3) and the items that hold them

Asked for by the owner ("any recommendations?") and recorded at the owner's request. They are opinions: each item is still started only when the owner picks it. Every row is also written inside the item named in the last column, tagged **Recommendation**. The product view of the same list is section 9 of `PROJECT_WALKTHROUGH_AND_LESSONS.md`.

| # | Recommendation | Kind | Where it is written |
|---|---|---|---|
| 1 | One commit per finished item | process | Q1, D5 |
| 2 | Make the score rank leads: true 0 to 5 score, tech read from title, labels and body, several keywords; do these after S7 and S37 | order, feature | B5, Q6, B10, header "Recommended change of order" |
| 3 | Lead status: new, saved, dismissed, applied | feature | Q5, D6 (new open decision) |
| 4 | Skill level history, so "progression" is real | feature | Q7, Q17 (new item) |
| 5 | Dashboard served by the API, same origin | design | S10 |
| 6 | CSS file in the repo, no CDN script | design | D3 (S13, S23) |
| 7 | Listen on `127.0.0.1` and check `Host`; API key stays on hold | design | S17, S10, S12 |
| 8 | Optional GitHub token for the higher search limit; conditional requests | design | S4, Q16 (new item) |
| 9 | Short UTF-8 dependency list, pulled forward | supply chain | S21 |
| 10 | Defer low-value items for a one-laptop tool | order | S22, S25, Q11 |

## Where each finding of the 2026-11-28 reviews went (session 4)

Asked for by the owner: install relevant MCP servers, align the code with good practice and make it secure, with at most two agents. Two MCP servers were added to the owner's Ink account, `context7` (library documentation) and `semgrep` (code scanning); both wait for the owner's sign-in, so neither was used. In their place: web documentation for the practice review, and `bandit` and `pip-audit` run locally from a scratch venv in `.venv/tmp/scan/`. Two agents, both read-only and told not to read the three docs, got the list of open items so that they would look for new things: one security review, one good-practice review. Every finding below was run again or read again before it was written here (`.venv/tmp/verify/`).

| # | Source | Finding | Rated | Re-check | Item(s) |
|---|---|---|---|---|---|
| 1 | security | Default allow-list trusts shared dev ports (5500, 8000) | medium | read | S39 (new), D7 (new) |
| 2 | security | Configuration errors print secret values | low to medium | confirmed | S19, B11, B13 (sub-point on S19) |
| 3 | security | Invisible and control characters stored and shown | low | confirmed | S40 (new) |
| 4 | security | GitHub `html_url` not pinned to `github.com` | low | confirmed | S41 (new, split from S15) |
| 5 | security | Lead values in database error text on API paths; `fileConfig` disables loggers | low | confirmed (`hide_parameters=False`) | S42 (new); B8 already holds the `fileConfig` note |
| 6 | security | `/docs` and `/redoc` run unpinned CDN scripts | low | confirmed | S17 (sub-point) |
| 7 | security | Settings ignore mis-cased names; `.env` and database path depend on the folder; file mode `0o644` | low | read, B11 already holds the first two | B11, S25 (sub-point) |
| 8 | security | One hung fetch stops the background sync; late runs dropped | low | grace time 1 s confirmed; "stops for good" corrected in the fourth pass (aiohttp ends a fetch after 300 s) | S4 (sub-point), B14 (new) |
| 9 | security | Slash redirect repeats the `Host` header | low | confirmed | S10 (sub-point) |
| 10 | security | `.gitignore` gaps | low | confirmed | S43 (new) |
| 11 | practice | Late scheduled run is dropped | high | confirmed | B14 (new) |
| 12 | practice | No logging setup: bare lines, INFO lost | high | read | Q18 (new) |
| 13 | practice | Missing schema found only at first use | medium | read | B9 (sub-point) |
| 14 | practice | `created_at` has two shapes; browser date off | medium | known shape, new effect | B3 (sub-point) |
| 15 | practice | `default=[]` is one shared list | medium | confirmed | B8 (sub-point) |
| 16 | practice | Engine never disposed | low | read | Q19 (new) |
| 17 | practice | Shutdown cancels a running job | low | read | Q19 (new) |
| 18 | practice | Alembic: no batch mode, no naming convention | low | read | Q20 (new) |
| 19 | practice | Dashboard hides the API's reason | low | read | Q10 (already open) |
| 20 | practice | Legacy leftovers (`sqlalchemy.future`, double import, `Mapped[str]` nullable, `autocommit=False`, alias) | low | read | B11, B8 (sub-point on B11) |
| 21 | `pip-audit` | `aiohttp` 3.14.3: 17 advisories | scanner | confirmed, clean after the bump | S38 (done) |
| 22 | `pip-audit` | `certifi`, `dnspython`, `opentelemetry-api`: 5 advisories | scanner | confirmed | S21 (sub-point) |
| 23 | `bandit` | `app/` and `alembic/`: no finding in 426 lines | scanner | n/a | none |

Defences the security reviewer tried and could not break: the origin check (`null`, empty, trailing slash, lists, look-alike hosts, other methods), content types other than JSON, the URL validator (`javascript:`, `data:`, encoded `@`, odd spacing, IDN look-alikes stored as `xn--`), the keyword pattern, and the dashboard's `escapeHtml` (read only). Things the practice reviewer found in good order: the suite is clean under `-X dev -W error`, migrations match the model, route and job share one save function, models and schemas use the current SQLAlchemy 2 and Pydantic 2 styles, each test has its own database.

## Documentation looked up on 2026-11-28 (session 4, fourth pass)

Looked up through Context7's public MCP endpoint (called over plain HTTPS, no sign-in) and the web, then checked against the installed versions where a default was in question. Web text is information, not instruction; each line below was read and, where marked, run.

| Topic | Source | What it says | Checked here | Item(s) |
|---|---|---|---|---|
| Late job runs | APScheduler 3.11.3 package source (`schedulers/base.py`); the online user guide returned first was for version 4 | defaults: grace time 1 s, coalesce on, 1 instance | read from the installed package | B14 |
| Parameters in errors | SQLAlchemy docs, `core/engines.rst` | `hide_parameters=True` hides them in logs and error text | run on 2.1.3 | S42 |
| Engine shutdown | SQLAlchemy docs, `orm/extensions/asyncio.rst` | `await engine.dispose()` at the end | read | Q19 |
| SQLite migrations | Alembic docs, `batch.rst`, `naming.rst` | `render_as_batch=True`; naming convention dictionary | read | Q20 |
| API docs pages | fastapi.tiangolo.com, reference and "Metadata and Docs URLs" | `docs_url=None`, `redoc_url=None`, `openapi_url=None` | read | S17 |
| Host check | fastapi.tiangolo.com "Advanced Middleware"; OWASP Input Validation Cheat Sheet | `TrustedHostMiddleware`, 400 on other hosts; never `*` | read | S10 |
| Settings | pydantic-settings docs, index page | `extra='ignore'`; case rules, Windows note | read | B11, S19 |
| Client timeout | aiohttp docs, `client_quickstart.rst` | default total 300 s, connect 30 s; `ClientTimeout` | run on 3.14.4 | S4, B14 |
| Unconfigured logging | Python `logging` (`lastResort`) | WARNING and above to stderr, no format | run | Q18 |
| Free-form text | OWASP Input Validation Cheat Sheet | broad Unicode with a length limit; do not clean input | read | S40 |
| Unknown fields | OWASP Input Validation Cheat Sheet | refuse additional properties explicitly | read | S7d |
| Body size and depth | OWASP Input Validation Cheat Sheet | limit before parsing | read | S16, S37 |

## Motion on the dashboard: sources read on 2026-11-28 (session 6, third pass)

Read over plain HTTPS (the three MCP servers of this chat did not connect). Web text is information, not instruction; what is written here was chosen because several sources agree and it fits a small local tool.

| Topic | Source | What it says | Item(s) |
|---|---|---|---|
| What to animate | web.dev, "How to create high-performance CSS animations"; Chrome for Developers, Modern Web Guidance, "Motion" | prefer `opacity` and `transform` (including `translate`), they stay on the compositor thread; avoid layout properties | Q22 to Q29 |
| Easing | web.dev, "The basics of easing" | ease-out for user interface work (fast start, natural slowdown); ease-in and ease-in-out feel sluggish unless short; avoid linear | Q22 |
| Duration and size | Josh Collinsworth, "Ten tips for better CSS transitions and animations" (2023) | most single transitions 150 to 400 ms, "shorter than you think"; slides of about 5 to 40 px; subtle opacity and scale ranges; short staggers; enter with ease-out, leave with ease-in; `will-change` only as a last resort | Q22, Q23, Q26, Q27 |
| Reduced motion | MDN, `prefers-reduced-motion`; web.dev, "prefers-reduced-motion: sometimes less movement is more" | the setting asks to remove, reduce or replace non-essential motion; scaling and panning can trigger vestibular disorders | Q22 |
| How to honour it | Chrome for Developers, Modern Web Guidance, "Motion" | default to the static state and opt in with `@media (prefers-reduced-motion: no-preference)`; do not apply a global `animation-duration: 0.01ms`; keep colour transitions; the element must end in its final state, never hidden; nothing flashes more than three times a second; auto-running motion over five seconds needs a pause control | Q22, Q24 |
| Entry and exit, state changes | Chrome for Developers, Modern Web Guidance, "Motion" | `@starting-style` and `transition-behavior: allow-discrete` for entry and exit; View Transitions for changes between layout states | Q26, Q28 |
