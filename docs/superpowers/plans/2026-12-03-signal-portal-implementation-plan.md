# LeadSense Signal Portal: Implementation Plan

**Status:** Planning baseline for owner review; no product-code implementation is authorized by this document.  
**Planning date:** 2026-12-03  
**Product source:** [2026-11-20-signal-portal-design.md](../specs/2026-11-20-signal-portal-design.md)  
**Current codebase:** FastAPI + async SQLAlchemy + SQLite + APScheduler + static vanilla-JS dashboard.  
**Target product:** Multi-tenant signal discovery and agency client portal, with FastAPI services, Supabase Auth/Postgres, and a Next.js App Router frontend.

## 1. Executive Summary

LeadSense is currently a local, single-user lead finder, not a production SaaS. The existing app has a useful security-hardening foundation and some agency-domain models, but it does not yet provide tenant isolation, user authentication, workspace authorization, Supabase persistence, a Next.js portal, or production operations. This plan treats the current application as the migration starting point and the supplied Signal Portal design as the desired product direction.

The delivery strategy is incremental and security-gated:

1. Establish product decisions, architecture boundaries, threat model, test contracts, and repository layout before feature work.
2. Prove authentication and database tenant isolation with a two-workspace adversarial test before moving customer data into the service.
3. Build the tenant-aware domain and API foundations before exposing source ingestion, enrichment, outreach, analytics, or billing.
4. Add discovery as bounded, source-specific adapters; perform browser research only on an explicit per-lead action in a separately constrained worker.
5. Keep outreach user-reviewed and user-sent. The product will not send bulk cold email, evade platform restrictions, or promise deliverability.
6. Launch to one controlled agency workspace first. Add self-serve onboarding and paid plans only after security, privacy, reliability, and usage evidence gates pass.

No item in this document implies that an external account, paid service, deployment, or credential has been created. The `$0` goal is a planning constraint, not a guarantee: free-tier limits, terms, feature availability, and pricing can change.

## 2. Current-State Baseline

Verified from the repository on 2026-12-03:

- `app/main.py` owns FastAPI construction, middleware, APScheduler lifecycle, health checks, and static dashboard hosting.
- `app/api/leads.py` owns manual lead creation, list pagination, and GitHub sync routes.
- `app/db/models.py` currently contains `Lead`, `TeamMember`, `OutreachLog`, and `ScanRun`; agency-shaped fields are already present, but none has `workspace_id`.
- `app/core/config.py` has local-app settings and some source configuration, including Greenhouse boards, RSS feeds, and YouTube channel IDs.
- The current persistent database is SQLite. The repository has Alembic migrations and offline pytest coverage.
- `frontend/` is static HTML/CSS/JavaScript served by FastAPI. It is not a Next.js app and is not currently deployed on Vercel.
- Existing protections include bounded request bodies, host/origin checks, response security headers, input validation, offline networking guards, and dependency-lock work. These are valuable controls, not evidence that the SaaS threat model is complete.
- The existing TODO has an agency Phase 5 (`A1`–`A11`) that describes a local three-person tool. The new portal plan supersedes it for hosted multi-tenant delivery; do not silently mark the old work complete or mix the two targets.

### Migration principle

Do not replace the working local app in one large rewrite. Keep its tested behavior available while building tenant-aware modules alongside it. Cut over only after data migration, authorization, RLS, and rollback tests pass. Avoid renaming or moving `app/` until the new package boundaries and import tests are stable.

## 3. Product Goals and Non-Goals

### Goals

- Give a workspace a configurable ICP, enabled signal sources, scoring weights, and a shared, filterable lead queue.
- Collect public buying-intent signals from Show HN, Product Hunt RSS, YouTube RSS, and Reddit JSON/RSS, with new sources added through one normalized contract.
- Show a lead dossier with source provenance, timestamped evidence, detected opportunity gaps, bounded company context, and contact evidence.
- Run expensive deep research only after an authorized user explicitly requests it for one lead.
- Support team assignment, pipeline state, feedback-driven scoring, a follow-up queue, and useful source/outreach analytics.
- Keep secrets server-side; enforce workspace isolation in the API and database, not just in the UI.
- Support a client-zero workspace before exposing signup or paid plans.

### Non-goals for the first controlled pilot

- Automated SMTP sending, bulk email, automated direct messages, inbox scraping, tracking pixels, stealth, or deliverability guarantees.
- Scraping sources that prohibit the activity or bypassing authentication, bot controls, rate limits, or paywalls.
- A promise that free tiers can sustain commercial workloads or browser automation.
- Billing collection before plan limits, cancellation, refunds, tax/legal requirements, and support ownership are decided.
- A generalized CRM, arbitrary workflow builder, or unrestricted user-authored crawler.

### Outreach integrity requirements

- A person reviews and initiates every send in Gmail or another supported client; LeadSense stores drafts and outcome events, not SMTP credentials.
- Copy must be truthful, specific to documented public evidence, and clearly attributable to the workspace. Do not impersonate a person, invent familiarity, or claim a human wrote AI-generated text.
- Provide suppression/opt-out handling and honor applicable laws, source terms, and provider policies before enabling any outreach workflow. The app must not optimize for bypassing spam filters.
- Per-member pacing is a conservative product safeguard, not a compliance determination or a guarantee of inbox placement.

## 4. Target Architecture

```text
Browser
  Next.js App Router on Vercel
  Supabase Auth session (secure, httpOnly server-managed cookies where supported)
       | same-origin server actions / typed API client
       v
FastAPI API on a managed Python host
  JWT verification -> workspace membership + role -> request authorization
  domain services -> bounded provider adapters / bounded job requests
       | user-scoped credentials or an explicitly reviewed RLS-preserving DB role
       v
Supabase Postgres (RLS on every tenant-owned table) + Supabase Auth

Scheduled scan dispatcher -> durable scan-run/job records -> source adapters
On-demand deep-research request -> isolated worker/queue -> SSRF-safe browser sandbox
Observability -> redacted structured logs, metrics, traces, audit events, alerts
```

### Service boundaries

- **Web (`web/` target):** routing, server-side session handling, presentation, form validation for usability, and API calls. It is never the authorization authority. Browser code receives public configuration only.
- **API (`api/` target; initially existing `app/`):** JWT verification, workspace membership and role checks, domain use cases, request/response schemas, provider orchestration, quotas, audit events, and stable API errors.
- **Domain (`domain/` target):** lead lifecycle, scoring, feedback, outreach state transitions, quota rules, and interfaces. It must not import FastAPI, provider SDKs, or UI concerns.
- **Persistence (`persistence/` target):** repositories and transaction boundaries. Every tenant-scoped read/write accepts an authorized workspace context and includes a workspace predicate; database RLS is a second enforcement layer.
- **Providers (`providers/`):** one adapter per source; each has bounded network behavior, source-specific parsing, normalization, error taxonomy, attribution, and fixture-based offline tests.
- **Workers (`workers/` target):** scheduled scans, expiry/archive/purge, email/MX checks, and Playwright research. Jobs are idempotent, bounded, observable, and scoped to one workspace/job record.
- **Shared contracts (`contracts/`):** versioned API DTOs and enums. Do not share ORM models with the browser.

Keep the current Python package structure until a separate, tested refactor task defines the destination. The names above are logical ownership boundaries, not a mandate to move every existing file immediately.

### Authentication and database/RLS decision gate

The design requires Supabase Auth and Postgres RLS, but the exact FastAPI-to-Postgres credential path is a security-critical architecture decision and must be proven before implementation:

- Preferred user request path: validate the Supabase JWT (signature/JWKS, issuer, audience, expiry, subject) in FastAPI, resolve membership from trusted records, and execute tenant data access in a way that preserves the verified user's RLS context.
- Never use a Supabase `service_role` key in browser code or as the default credential for ordinary tenant CRUD. That role bypasses RLS and would turn every route into the only tenant boundary.
- Before choosing direct Postgres, PostgREST, or a supported scoped-role pattern, build a minimal two-workspace spike and prove that missing, expired, wrong-audience, forged, and cross-workspace tokens cannot read or mutate another workspace through every access path.
- If a privileged background identity is necessary, isolate it from web/API request credentials, restrict the callable operations, require an explicit workspace ID from a trusted job record, and run negative cross-tenant tests. No general-purpose endpoint may accept a caller-provided workspace ID as authority.
- Record the selected mechanism, pool/transaction context behavior, secret handling, and failure modes in an ADR before proceeding past the identity foundation gate.

## 5. Domain Model and Data Contracts

Every tenant-owned row has a non-null `workspace_id`, indexed for its primary query patterns and protected by RLS. Foreign keys between tenant-owned entities should include workspace consistency where Postgres permits it (composite keys or equivalent constraints), so an ID from another workspace cannot be attached accidentally.

| Entity | Purpose | Security and lifecycle requirements |
|---|---|---|
| `workspaces` | Tenant, plan state, usage cycle, retention and scoring configuration | Created only through an authorized onboarding flow; immutable internal ID; bounded display name; plan/usage changes audited. |
| `workspace_members` | Supabase user-to-workspace membership, role, status | Unique `(workspace_id, user_id)`; roles are allowlisted; disabled membership revokes access promptly; never trust a role from client JSON. |
| `icp_configs` | Keywords, target profile, exclusions, source preferences | Workspace-scoped; version changes audited; validate lengths/counts and reject secrets/unsafe patterns. |
| `leads` | Normalized prospect and buying signal | Workspace-scoped unique dedupe key; source URL and source ID; observed/published timestamps; status; assignment; score; expiry; provenance; bounded text. |
| `lead_evidence` / `lead_updates` | Facts behind a signal or dossier timeline | Store source, observed time, URL, excerpt/hash, extraction version, and confidence; bounded retention; no unsupported inferred facts. |
| `deep_research_runs` | Explicitly requested per-lead browser research | Workspace and lead foreign keys; requester, status, timestamps, budget, outcome/error type; no arbitrary user-supplied internal URL fetch. |
| `contacts` | Public contact details and verification evidence | Workspace-scoped; source URL/method, checked time, confidence and retention; MX means domain accepts mail routing, not that a mailbox exists. |
| `outreach_logs` | Drafts and user-recorded send/reply outcomes | Workspace/lead/member scoped; no credentials; status transitions validated; minimize message retention and protect it as sensitive personal/business data. |
| `score_feedback` | Booked/skip/qualified feedback for calibration | Workspace-scoped, actor and event time recorded; prevent duplicate feedback abuse; model version and weights snapshot retained. |
| `scan_runs` / `jobs` | Auditable source scans and worker tasks | Workspace-scoped; idempotency key; bounded retry count; redacted error class; no raw secrets or unbounded provider payloads. |
| `usage_events` | Monotonic quota and analytics facts | Append-only or transactionally guarded; unique ingestion event key; expiry/purge never decrements accepted-ingest usage. |
| `audit_events` | Security-relevant administrative and data changes | Workspace-scoped where possible; append-only to app roles; actor, action, target, request ID, timestamp; redact payloads. |
| `billing_accounts` / `subscriptions` | Future paid entitlements | Introduce only after billing provider and legal decisions; webhook signature verification, idempotency, and entitlement reconciliation. |

### Status and lifecycle invariants

- Separate pipeline status (`new`, `qualified`, `in_outreach`, `replied`, `booked`, `skipped`, `archived`) from retention state (`active`, `archived`, `purged`) rather than overloading one field. Agree final vocabulary before migrations.
- Leads in active outreach, replied, or booked states do not auto-expire. Restore operations are audited and may not alter monotonic usage.
- Expiry is workspace-configurable within hard system bounds. Archive is reversible only within the configured grace window. Purge removes heavy research and lead-level identifying data only after dependency/retention checks; durable aggregates must be non-identifying and sufficient for promised analytics.
- Unique ingestion is atomic: a dedupe conflict must not increment usage twice. Ingest, usage-event insertion, and lead persistence share a transaction or an idempotent reconciliation strategy.
- Store UTC timestamps as timezone-aware values; use stable cursor pagination for large tenant datasets.

## 6. API Contract and Authorization Rules

All routes are versioned (`/api/v1`), typed, documented in source, and return a consistent error envelope with a request ID. Disable public API docs in production unless an explicit operator setting and access policy allow them. Apply pagination, field bounds, body-size bounds, rate limits, and timeouts at the edge and application layers.

| Capability | Initial contract | Required checks |
|---|---|---|
| Auth context | `GET /api/v1/me` and workspace list/selection | Valid token; derive user ID from verified subject; return only active memberships. |
| Workspace | Create/list/update settings | Owner/admin authorization; membership established atomically; plan limits checked server-side. |
| Scan | `POST /api/v1/runs` and `GET /api/v1/runs/{id}` | Member role; source allowlist; idempotency key; per-workspace quota and concurrency; never accept arbitrary callback URLs. |
| Leads | `GET /api/v1/leads`, `GET /api/v1/leads/{id}`, `PATCH /api/v1/leads/{id}`, export | Tenant scoping on every query; field-level update allowlist; stable cursor; export authorization, audit, row and byte caps. |
| Deep research | `POST /api/v1/leads/{id}/research`, `GET /api/v1/research/{id}` | Explicit user action; authorized lead; per-workspace rate/budget; worker sandbox; idempotency; safe URL policy. |
| Weights/feedback | `PATCH /api/v1/workspace/scoring`, `POST /api/v1/leads/{id}/feedback` | Admin for shared weights; member for feedback; bounds; versioned model; audit and explanation. |
| Outreach | Draft, mark user-sent, record reply, list due follow-ups | Human-reviewed/send-only workflow; workspace/lead/member scoping; suppression checks; append audit event; no SMTP endpoint. |
| Analytics | `GET /api/v1/analytics/summary` and bounded series | Aggregate only authorized workspace data; define denominators and event times; avoid exposing other tenants through cache keys. |
| Billing (later) | Entitlement/usage endpoints and provider webhook | Server-side secret; signature verification; idempotent event processing; never trust frontend plan state. |

### Cross-cutting API rules

- Verify auth before reading or mutating tenant data. Resolve workspace membership server-side on each request or through a short-lived, revocable cache with explicit invalidation behavior.
- Never treat `workspace_id`, `user_id`, `role`, `plan_tier`, score, quota counters, or audit actor sent by the browser as authoritative.
- Use allowlisted patch schemas and optimistic concurrency (`updated_at`/version) for mutable records. Reject unknown fields and oversized inputs.
- Make retries safe with idempotency keys on scan, research, import, feedback, and billing event operations.
- Use generic external errors; detailed provider failures are structured, redacted, and visible only to authorized operators.
- Enforce per-user and per-workspace rate limits. An in-memory limiter is not sufficient across server instances.

## 7. Source Discovery and Enrichment Safety

### Provider contract

Each provider implements a narrow async interface such as `discover(query, workspace_config, cursor) -> ProviderBatch`. The normalized batch contains candidate records and bounded evidence, not ORM entities. Providers do not write directly to the database. A shared ingestion service validates, deduplicates, scores, records provenance, enforces quota, and commits atomically.

Each adapter must define: exact hosts and endpoints; allowed methods; timeout/connect/read limits; redirect policy; compressed and decompressed byte caps; response media types; pagination ceiling; source rate limits/terms; parser limits; malformed-item behavior; dedupe key; attribution; retryability; data retention; and fixture-based tests. Do not scrape login-protected services or evade anti-bot controls.

### SSRF and browser-research gate

All network fetching of user- or provider-derived URLs is a high-risk boundary. URL string checks alone do not prevent DNS rebinding or redirect-to-private-host attacks.

- Permit only explicit `https` destinations and host allowlists where the source is known. For user-entered company domains, resolve and validate every A/AAAA result at connection time and revalidate every redirect; block loopback, private, link-local, multicast, reserved, metadata-service, and IPv4-mapped IPv6 destinations.
- Ensure the HTTP client connects to the validated address while preserving TLS hostname verification, or route all egress through a controlled proxy that enforces destination policy. A preflight DNS lookup followed by a normal client request is not sufficient by itself.
- Reject credentials, nonstandard ports unless explicitly needed, ambiguous URL encodings, unsupported schemes, and oversized URLs. Do not forward cookies, Authorization headers, or internal headers to prospect sites.
- The Playwright worker runs separately from the API, with no cloud metadata route, no database/admin credentials, no mounted secrets, no arbitrary downloads, restricted egress, CPU/memory/time/page limits, and a disposable browser context per job. Disable downloads and service workers unless a reviewed requirement exists.
- Research is per-lead, user-triggered, quota-bound, observable, cancellable, and idempotent. Inspect a small fixed route set; do not recursively crawl an entire domain. Strip scripts and active content; extract bounded plain text and provenance only.
- Tests must cover DNS rebinding, redirect chains, private IPv4/IPv6, mixed DNS answers, encoded IP forms, userinfo, alternate ports, timeouts, decompression bombs, giant DOMs, popups, downloads, browser crashes, and worker resource exhaustion.

### Source rollout order

1. Establish and test the provider contract and ingestion transaction.
2. Add structured, low-risk feeds first: Show HN, Product Hunt RSS, and YouTube RSS.
3. Add Reddit JSON/RSS only within permitted public endpoints and stated rate limits.
4. Validate per-source yield, duplication, freshness, and failure rates before adding more sources.
5. Keep any source requiring fragile scraping, prohibited access, or paid terms disabled until explicitly approved.

## 8. Scoring, Contact Data, and Outreach

### Scoring

- Use versioned, workspace-configurable weights with explicit ranges and server-side normalization. Persist input features, score, rationale, and scorer version so a result can be reproduced.
- Separate signal strength, ICP fit, freshness, and service fit; document how they combine into the displayed 0–100 or 0–5 scale before UI work. The supplied spec's adjustable weights and Booked/Skip feedback are requirements, not a finalized formula.
- Avoid automatic weight updates that can be poisoned by a few clicks. Use minimum sample sizes, bounded update magnitude, a reversible prior, audit/version history, and a workspace admin review/accept step. Compare new and previous calibration offline before rollout.
- Explain scores with evidence linked to source records. Never present model inference as a verified fact.

### Contact discovery

- Fetch only public, user-triggered pages through the SSRF-safe fetch service. Bound page count, bytes, time, and extracted fields.
- Email syntax validation and MX lookup do not verify a specific mailbox or permission to contact. Label evidence precisely; never call an address "verified deliverable" based only on DNS.
- Do not use purchased/contact-enrichment APIs in the zero-budget phase. Apply retention and deletion controls to personal data.

### Outreach workflow

- Draft, edit, copy/open in an email client, and explicitly record the user's own send/reply event. Do not collect mailbox passwords, OAuth scopes, or SMTP credentials in Phase 1.
- Require factual grounding: each personalization statement must point to a stored evidence record or be removed. Show the user the source and timestamp beside the draft.
- Enforce a workspace/member daily cap, follow-up due date, opt-out/suppression list, and duplicate-contact check. Limits should be conservative configuration, not claims about safe or legal volume.
- Do not rotate accounts to evade platform limits. Team assignment is workload balancing only and must respect source rules and recipient opt-outs.
- Do not include open/click tracking pixels. Keep message retention configurable and minimal.

## 9. Frontend Information Architecture and UX Acceptance

Required routes from the supplied design: `/login`, `/radar`, `/leads`, `/leads/[id]`, `/outreach`, `/analytics`, and `/billing`. The design additionally calls for archive views and settings; route ownership and navigation should be resolved in the information architecture before component implementation.

Every route must define: allowed roles; loading, empty, error, and stale-data behavior; keyboard access; responsive behavior; data freshness; API failure handling; optimistic-update rollback; and telemetry that excludes personal data and secrets.

- **Login:** Supabase Auth flow, recovery/expired-session behavior, safe redirect allowlist, clear logout.
- **Radar:** ICP and source configuration with server-side validation, bounded sliders, scan status and quota preview; no secret values rendered after save.
- **Lead queue:** stable cursor pagination, filters that compose, explicit score explanation, source/provenance, archive tab, bulk operations gated by permissions and confirmation.
- **Dossier:** timeline, research status, evidence, contact evidence, gap detection, similar leads scoped to current workspace, draft composer, and clear action history. No network request is triggered merely by opening a dossier unless the user initiates the research action.
- **Outreach:** due-today queue, opt-out/suppression status, member cap, four-step draft sequence, manual-send recording, reply sentiment as editable and fallible classification.
- **Analytics:** source performance, funnel, activity/reply trends, and calibration. Label sample size and date range; handle empty denominators; distinguish user-reported outcomes from observed platform events.
- **Billing:** disabled/preview-only until billing decisions and provider integration are approved. Do not display a plan as purchased based on client state.
- **Accessibility:** WCAG 2.2 AA target; semantic structure, keyboard-only workflows, focus visibility, labels/errors, reduced motion, contrast, screen-reader announcements, zoom and mobile reflow.
- **Frontend security:** same-origin API where possible, strict CSP, no untrusted HTML, schema-validated API responses, no secrets in bundles or source maps, CSRF defenses for cookie-authenticated mutations, safe redirects, and dependency/build provenance.

## 10. Security, Privacy, and Abuse Controls

Security is a release blocker, not a later hardening pass. Maintain a threat model and security acceptance record as the system changes.

### Identity and tenant isolation

- Supabase Auth only for identity; validate JWT signature against trusted keys and enforce issuer, audience, expiration, not-before, and algorithm allowlists. Handle JWKS rotation and temporary key-fetch failures safely.
- Verify membership and status on every request. Enforce least privilege with explicit `owner`, `admin`, and `member` capabilities; deny by default.
- Enable RLS on every tenant-owned table, including joins, event tables, storage objects, views, and future tables. Policies must be tested for SELECT/INSERT/UPDATE/DELETE and for missing/disabled membership.
- Add database constraints and workspace-aware foreign keys. A cross-tenant object ID must behave as not-found without disclosing its existence.
- Add automated two-tenant isolation tests at API and database policy levels. Include all endpoints, background workers, exports, search, caches, signed URLs, and analytics.

### Secrets and cryptography

- Keep Supabase service/admin secrets, provider keys, signing keys, and deployment secrets in the hosting secret manager only. Never place them in `NEXT_PUBLIC_*`, logs, test snapshots, exception responses, or generated client bundles.
- Use separate keys/projects for local, preview, staging, and production. Rotate and revoke procedures are documented and exercised before external users.
- TLS for every external hop. Encrypt provider/job payloads at rest using platform encryption; document what is not end-to-end encrypted.
- Do not log request bodies, auth headers, cookies, full prospect content, email drafts, or database connection strings. Redaction tests run against structured logs and error reporting.

### Application and platform security

- Strict schema validation; bounded JSON depth/size; per-route and per-tenant quotas; parameterized SQL; explicit transaction boundaries; no dynamic query fragments from user input.
- CSRF token/origin controls for cookie-authenticated writes; exact CORS; CSP; secure cookie flags; HSTS only when served exclusively over HTTPS; safe cache directives for tenant data.
- SSRF controls and isolated Playwright worker as described above. Outbound webhooks require host allowlists, DNS/redirect checks, signing/secret rotation, payload minimization, and egress limits.
- Prevent mass assignment; authorize each object mutation; audit administrative changes; use safe file/export handling and spreadsheet formula-injection defenses for CSV.
- Apply dependency pinning, lockfile review, secret scanning, SAST, dependency/advisory scanning, container scanning, and protected CI. No automated deploy on unreviewed dependency or migration changes.
- Rate-limit login, token verification, scans, research, exports, feedback, and mutations using shared infrastructure or atomic DB-backed limits. Return `Retry-After`; never rely solely on browser-side caps.
- Add abuse operations: workspace suspension, provider kill switches, source-level circuit breakers, quota alarms, and a documented incident contact/process.

### Privacy and retention

- Publish a data inventory, purpose, source, retention period, deletion path, subprocessors, and user export/delete process before onboarding external workspaces.
- Minimize personally identifying data; collect only public business contact information required for a user-requested workflow. Do not store scraped page bodies by default; keep bounded evidence snippets and hashes when possible.
- Define workspace deletion semantics across leads, evidence, outreach drafts, audit events, backups, logs, analytics aggregates, and provider caches. Document backup expiry and legal holds.
- Honor opt-outs/suppression durably across leads and imports. Suppressed contacts cannot re-enter an active outreach queue through a new source or duplicate URL.
- Obtain legal/privacy review for jurisdictions, platform terms, outreach rules, cookie/session behavior, and billing before commercialization; this plan is not legal advice.

## 11. Reliability, Observability, and Operations

- Structured JSON logs with request/job IDs, workspace ID only where non-sensitive, actor ID pseudonymized where possible, route, duration, status, and error class. Never emit raw provider content, tokens, email, or full URLs containing query secrets.
- Metrics: request rate/error/latency; DB pool health; job queue depth/age; scan success/failure/skip/dedupe counts; provider latency/rate-limit responses; research worker CPU/memory/timeouts; quota use; auth failures; RLS denials; and retention job results.
- Tracing must redact headers and query strings. Set sampling and retention limits appropriate to the zero-budget target.
- Define SLOs only after observing the pilot. Initial operational objectives: no cross-tenant data exposure; no acknowledged ingest silently lost; clear user-visible degraded state when a provider fails; bounded job retries; restore from backup demonstrated before paid launch.
- Background operations use a durable state machine: queued, running, succeeded, failed, cancelled; leases/heartbeats prevent duplicate workers; retries are bounded with exponential backoff and jitter; idempotency keys prevent duplicate side effects.
- Use per-source circuit breakers, concurrency caps, fair scheduling by workspace, and kill switches. A failure from one source must not abort unrelated sources or starve another tenant.
- Define backup cadence, restore objectives, migration rollback/forward-fix policy, incident severity, on-call ownership, and a runbook for credential compromise, tenant data exposure, provider outage, and quota exhaustion.
- Health endpoints must distinguish liveness from dependency readiness and must not reveal environment/configuration details.

## 12. Data Lifecycle, Quotas, and Analytics

- Ingest usage increments exactly once per unique accepted lead, transactionally keyed by workspace and cycle. It is monotonic within the cycle and does not decrement on archive, expiry, or purge.
- Cycle rollover is an explicit, idempotent operation with an audited old/new cycle boundary. Never derive paid entitlement solely from a client-supplied date.
- Archive after source- and workspace-specific freshness windows; pin active outreach/replied/booked records. Restore is permitted only during the grace period unless an authorized admin override is audited.
- Purge is staged: preview eligible count, verify state and retention/legal holds, delete large research/evidence first, then identifying lead data, then expire backups by documented schedule. Preserve only non-identifying aggregates necessary for analytics and billing proof.
- Analytics definitions are event-based and documented: what counts as discovered, qualified, contacted, reply, positive reply, booked, and conversion; which timestamp controls each chart; how deleted/purged records affect historical counts; and how sample size is displayed.
- Reconcile usage events against leads and billing entitlements. Alert on drift. Quota exhaustion must be atomic, race-safe, and return a predictable response without partial lead writes.

## 13. Testing and Quality Strategy

### Required test layers

1. **Unit:** domain transitions, scoring, normalization, retention decisions, quota arithmetic, provider parsing, validation, and error mapping.
2. **API integration:** auth context, role checks, transaction boundaries, pagination, idempotency, rate limits, error envelopes, and migrations against a real local PostgreSQL-compatible test service where possible.
3. **RLS adversarial tests:** two workspaces and multiple roles; attempt cross-tenant read/write/delete via every table, join, RPC, view, export, background job, and cache path. Assert default-deny for absent context.
4. **Provider contract:** saved fixtures only, malformed and oversized payloads, duplicate records, rate limits, timeouts, parser bombs, redirects, encoding oddities, source attribution, and terms/rate-limit behavior.
5. **SSRF/browser worker:** destination allow/deny matrix, DNS rebinding and redirect cases, time/resource ceilings, browser escape/network isolation, and no secret availability in worker.
6. **Frontend:** component and route tests, schema-invalid responses, authorization-aware navigation, loading/empty/error states, keyboard and accessibility checks, mobile and desktop viewport checks, and no cross-tenant cache reuse.
7. **End-to-end:** signup/login, create workspace, invite/member role flows, configure ICP, scan, review lead, dossier research, draft/copy outreach, record outcome, analytics, archive/restore, delete workspace.
8. **Operational:** backup restore, migration forward/backward compatibility, worker restart/retry/idempotency, provider outage, secret rotation, rollback, and alert routing.

### Test rules

- Normal CI tests remain deterministic and offline. External services are mocked or represented by checked-in sanitized fixtures; no real user accounts, tokens, outreach recipients, or production data.
- A separate opt-in integration environment may exercise Supabase, but uses ephemeral projects/credentials and synthetic tenants; it never runs against production by default.
- Every security control gets a negative test that proves the attack is denied. Where practical, perform a mutation check that disables the control and confirms the test fails.
- Migration tests start from the previous schema with representative legacy data, upgrade, verify invariants, and test the documented rollback or forward-fix path.
- CI must fail on formatting/lint/type errors, test failures, migration drift, secret findings, unsafe dependency changes, or generated contract drift.
- Keep test data synthetic. Scrub provider fixtures and logs of personal data before commit.

## 14. Delivery Phases and Release Gates

The detailed task IDs are in the Phase 6 section of `TODO_CHECKLIST.md`. Each checklist task is implemented separately, with focused tests first, full required gates after each item, and docs updated in the same change. A phase is not considered done because its code exists; its exit criteria must pass.

### Gate 0: planning and owner decisions

- Confirm product route map, roles, source priorities, lifecycle statuses, score scale, outreach boundaries, plan entitlements, workspace deletion semantics, and zero-budget tradeoffs.
- Approve the auth-to-RLS execution pattern through an adversarial spike.
- Identify legal/terms review owner and pilot data-handling expectations.

### Gate 1: foundation and identity

- Separate web/API/domain/provider/worker boundaries; secure configuration; local and CI environments; typed contracts; error format; request IDs.
- Supabase Auth login/session handling and FastAPI JWT validation work end to end.
- Two-workspace API and SQL tests prove default-deny and isolation before tenant data migration.

### Gate 2: tenant-aware data plane

- Tenant schema, RLS policies, composite consistency constraints, migrations, audit records, quotas, and idempotent repository operations are tested.
- Import/export dry-run and rollback are proven with synthetic data before moving the local SQLite database.

### Gate 3: discovery MVP

- Provider contract and first approved sources; bounded parsing; dedupe; provenance; per-workspace scan schedules/quotas; scan history.
- A provider outage, malformed response, and duplicate scan do not corrupt data or exceed configured limits.

### Gate 4: lead workflow and portal

- Lead queue, dossier, status/assignment, evidence, scoring explanation, workspace settings, responsive/accessibility criteria, and error/loading states pass acceptance.

### Gate 5: on-demand enrichment and outreach assistance

- SSRF policy, isolated worker, contact evidence labels, user-triggered research, draft grounding, suppression, manual-send recording, and per-member caps pass security and product review.
- No automated email or DM sending is enabled.

### Gate 6: analytics and retention

- Metric definitions, source/outreach funnel, calibration, archive/restore/purge, monotonic usage, and data deletion are reconciled and tested on synthetic lifecycle data.

### Gate 7: controlled client-zero pilot

- Staging deployment, independent security review, restore drill, secrets rotation rehearsal, runbooks, alerting, accessibility pass, and owner sign-off.
- Pilot is limited to one workspace with known users; no public signup or billing.

### Gate 8: commercialization readiness

- Legal/privacy/terms review, public signup abuse controls, billing provider and webhook design, entitlements, support process, incident response, data export/deletion, and budget monitoring are approved.
- Subscription tiers are not advertised as available until entitlement enforcement and support commitments work end to end.

## 15. Migration and Rollback Plan

1. Inventory local schema, row counts, source values, URLs, tags, statuses, timestamps, and any sensitive notes/contact data. Never copy `.env`, secrets, SQLite files, or real lead data into Git or a shared agent context.
2. Build a deterministic export with explicit field mapping and a dry-run report. Preserve provenance and UTC timestamps; flag invalid, duplicate, non-public, or unsupported records for owner review rather than silently dropping them.
3. Create the initial workspace and memberships through authenticated setup; assign every imported row to exactly one authorized workspace. Do not infer workspace identity from a request parameter.
4. Import into an isolated staging Supabase project. Verify counts, uniqueness, foreign keys, RLS visibility, quotas, and representative dossier rendering under two distinct user identities.
5. Take a backup/export before cutover. Use a short write freeze or an explicit delta-sync plan. Record a reconciliation checksum and owner approval.
6. Keep the local SQLite application read-only and available for rollback until the hosted pilot has passed its agreed observation period. Never point development scripts at production by default.
7. Rollback by disabling new writes/worker triggers and routing users back to the local/staging path; do not attempt destructive schema downgrade if production data has been written. Prefer forward fixes and restore-from-backup procedures.

## 16. Deployment and Environment Plan

- Environments: local, CI, preview, staging, production. Separate Supabase projects, auth settings, keys, hostnames, and datasets. No production data in preview.
- Vercel frontend and FastAPI service deploy independently from protected branches, with immutable build artifacts and an explicit compatibility window for API versions.
- Apply database migrations as a reviewed release step using a dedicated migration credential; app runtime cannot run arbitrary DDL.
- Use backward-compatible expand/migrate/contract changes: add nullable fields/tables, deploy readers/writers, backfill, enforce constraints, then remove old fields in a later release.
- Pin runtime and build dependencies; produce lockfiles and provenance; use least-privilege CI secrets; do not expose secrets to untrusted pull-request workflows.
- Use health/readiness checks, graceful shutdown, bounded worker concurrency, and database connection-pool sizing appropriate to the actual hosted limits.
- Add an operator kill switch for scans, enrichment, outreach UI actions, and signup independently.
- A free-tier deployment is a trial environment until availability, data recovery, egress, compute, database sleep/limits, and terms are verified against actual platform behavior.

## 17. Open Decisions for Owner Review

| ID | Decision | Options | Recommended planning default |
|---|---|---|---|
| SP-D1 | Product name and first customer segment | Keep LeadSense; agency-only vs agency/SaaS | Pilot for the friends' creative/video agency; keep product name provisional. |
| SP-D2 | Tenant identity model | One workspace per account; multi-workspace membership | Support multiple memberships in schema; pilot one workspace. |
| SP-D3 | Roles | Owner/admin/member/custom | Owner, admin, member; least privilege and no client-controlled role. |
| SP-D4 | JWT-to-RLS data access | Supabase Data API with user JWT; direct Postgres with a reviewed scoped role/context | No decision until the two-tenant security spike proves all access paths. Never default CRUD to service-role bypass. |
| SP-D5 | Frontend migration | Keep static dashboard; introduce Next.js alongside; replace in one cutover | Introduce Next.js alongside and migrate route-by-route; preserve current app until gates pass. |
| SP-D6 | Phase 1 sources | Show HN, Product Hunt RSS, YouTube RSS, Reddit JSON | Start with stable structured/public feeds, then add Reddit after terms/rate review. |
| SP-D7 | Deep research runtime | Local worker; hosted isolated worker; deferred | Defer Playwright until SSRF sandbox and actual memory/cost test are approved. |
| SP-D8 | Scoring scale/formula | 0–5 existing; 0–100 normalized; composite | Keep a documented 0–5 UI scale initially; version formula and test calibration before adaptive changes. |
| SP-D9 | Outreach policy | Draft-only; manual send log; automated send | Draft + open/copy + user-recorded outcome only; no automated sends. |
| SP-D10 | Contact retention | Retain until deletion; time-limited evidence | Minimize and set explicit retention before contact collection. |
| SP-D11 | Plans/billing | No billing; manual pilot; subscription provider | No billing in client-zero. Define entitlements and support first. |
| SP-D12 | Lifecycle statuses and grace period | As supplied; split pipeline and retention fields | Separate sales pipeline from active/archive/purge state; agree final enum before migration. |
| SP-D13 | AI provider and data terms | Gemini/Groq; no AI; workspace opt-in | No provider selected here; require data-retention/privacy review and workspace opt-in before sending prospect data. |
| SP-D14 | Analytics retention after purge | Aggregate counters; event ledger; delete all | Keep non-identifying aggregates only when documented and tested; define deletion semantics before implementation. |
| SP-D15 | Budget and service fallback | Strict $0; allow small paid budget after client | Strict $0 for pilot, with documented stop conditions; no silent service upgrade or paid usage. |

The earlier D9–D12 in the legacy checklist describe the local agency tool and remain historical. The SP-D identifiers are the controlling decisions for this hosted portal plan; reconcile them explicitly before implementation rather than rewriting the old history.

## 18. Risk Register

| Risk | Impact | Preventive/detective control | Gate/owner |
|---|---|---|---|
| RLS bypass through service-role or unsafe DB pooling | Critical cross-tenant disclosure/modification | Two-tenant adversarial spike; no generic service-role CRUD; transaction/context tests | Gate 1; backend/security owner |
| Missing tenant predicate in one route, join, export, or cache | Critical data leakage | RLS on every table; repository workspace context; endpoint-wide negative tests | Gates 1–2; API owner |
| SSRF via company URL, redirects, DNS rebinding, or Playwright | Critical internal/metadata access | Egress proxy/isolation; resolve-and-connect policy; no credentials in worker; hostile test matrix | Gate 5; security/platform owner |
| Free-tier sleep, resource cap, or provider policy change | Availability/cost failure | Verify real limits; alert budgets; pilot kill switch; no guarantee of $0 availability | Gates 7–8; product owner |
| Scraper violates source terms or is blocked | Legal, account, and availability risk | Source allowlist and terms review; structured endpoints; per-source off switch | Gate 3; product/legal owner |
| Outreach is unlawful, unwanted, or misleading | Reputational/legal harm | Human review; evidence-grounded drafts; opt-out suppression; jurisdiction/terms review; no automated send | Gate 5; workspace owner |
| AI provider retains prospect data | Privacy disclosure | Provider review, opt-in, data minimization, redaction, no secrets; fallback/no-AI mode | Gate 5; privacy owner |
| Browser worker exhausts memory or follows hostile content | Service outage or compromise | Separate sandbox, strict budgets, concurrency cap, disposable context, kill switch | Gate 5; platform owner |
| Duplicate ingest races quota accounting | Incorrect limits and billing | Transactional unique key and usage event; concurrency tests; reconciliation job | Gate 2–3; backend owner |
| Purge removes needed analytics or leaves personal data | Compliance and trust failure | Data map, staged purge, deletion tests, backup expiry policy | Gate 6; privacy/data owner |
| Billing webhook replay or frontend plan tampering | Unauthorized entitlement | Signature verification, idempotency, server-side entitlement checks, audit | Gate 8; billing owner |
| Scope expansion delays first usable pilot | No user feedback; growing complexity | Pilot-first gates; defer billing and Playwright until core loop proves value | All gates; product owner |

## 19. Definition of Done

An implementation item is done only when all applicable conditions hold:

- The change maps to an approved checklist item and does not silently expand scope.
- Auth, workspace authorization, input bounds, data classification, retention, and abuse impact are reviewed before coding.
- Unit/integration/security tests cover the behavior and relevant negative cases; external dependencies are mocked in normal CI.
- Database changes include migration, downgrade/forward-fix rationale, data backfill plan, RLS policy, and migration tests.
- API schemas, frontend states, accessibility, error handling, and docs are updated together.
- Logs/metrics do not leak secrets or unnecessary personal data; operations have a rollback/kill-switch story.
- Focused validation and required full gates pass; CI, secret scan, dependency checks, and migration checks are green.
- Acceptance evidence is recorded in the journal and the TODO item is checked only after its done-when conditions pass.

## 20. Agent Handoff Protocol

A new agent should:

1. Read `PREFERENCES.md` first; its project-root-only rule, offline test rules, small-task rule, append-only journal rule, and no-background-work rule remain controlling.
2. Read this plan and [the supplied design spec](../specs/2026-11-20-signal-portal-design.md), then read `TODO_CHECKLIST.md` and the current code near the exact task.
3. Pick one unchecked Phase 6 task only after the owner names it. Do not start a later dependency because it looks convenient.
4. Before implementation, report the local hypothesis, owning code path, one falsifiable check, and smallest proposed edit. Do not read, run, or write outside this repository.
5. Keep tests offline, mock external APIs, never use production data/credentials, and do not leave a server, worker, routine, or agent running after the task.
6. Add a migration/RLS/test/doc update wherever the item requires it; update `TODO_CHECKLIST.md`, `PROJECT_JOURNAL.md`, and `PROJECT_WALKTHROUGH_AND_LESSONS.md` in the same work item.
7. Stop and report if a task needs an unresolved security decision, external credentials, legal approval, or a task split. Do not infer approval from this plan.

## Appendix A: Supplied Videos

The conversation exposed only the first 128 bytes of each MP4 and identified the originals as files under the Windows Recycle Bin, outside the project root. The project rule prohibits reading or copying those external paths, and the available preview bytes are insufficient to reconstruct playable videos. No MP4 is represented as copied into this repository. The uploaded attachment names and reported sizes are: `$R6CF81H.mp4` (494,444 bytes), `$R8M30UU.mp4` (494,444), `$RFM0XDT.mp4` (532,981), `$RXIPMHF.mp4` (514,855), `$R8JX499.mp4` (514,855), `$RSRHGKI.mp4` (514,855), `$RWU2LTK.mp4` (425,425), `$REKAGWT.mp4` (425,425), `$R9HAB3G.mp4` (492,836), `$RW4Z4P8.mp4` (638,546), `$RMFMA91.mp4` (638,546), and `$RP6AHX7.mp4` (474,871). To include them, the owner must place the actual files inside a project subdirectory (for example `docs/assets/reference/`) in a later authorized task; then record purpose and redistribution permission. Do not commit unrelated or sensitive recordings by default.
