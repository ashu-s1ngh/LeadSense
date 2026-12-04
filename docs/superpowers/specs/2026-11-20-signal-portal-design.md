# Design Spec: Zero-Budget Signal-Based Lead Engine & Client Portal

**Date:** 2026-11-20  
**Target Repo Path:** `docs/superpowers/specs/2026-11-20-signal-portal-design.md`  
**Build Size:** Project (FastAPI + Playwright + Supabase Backend, Next.js 6-View Dashboard on Vercel)

---

## 1. Intent & Why
Build a **$0 AI-powered signal-based lead generation platform** (Portal-First: **FastAPI + Supabase + Next.js on Vercel**) so that:
1. **Phase 1 (Client Zero):** Your friends' creative/video-editing agency uses the live portal daily to discover high-intent leads, run on-demand Playwright deep research on specific prospects, send human-style plain-text emails/DMs without hitting spam, close 2–3 retainers, and capture verified analytics as proof.
2. **Phase 2 (B2B Commercialization):** You demo the live portal and `/analytics` metrics to sell tiered subscriptions (Starter, Growth, Scale, and custom-priced Enterprise plans) to external B2B agencies and SaaS teams.

## 2. Goals, Non-Goals & Anti-Goals
- **Goals:**
  - `$0/month` infrastructure cap (Vercel Hobby, Supabase Free, Render/Koyeb Free, Gemini/Groq Free Tier, GitHub Actions Free).
  - Source-agnostic discovery across **Show HN**, **Product Hunt RSS**, **YouTube RSS**, and **Reddit (`.json` feeds)**—built so new sources plug into the same lead schema.
  - **On-Demand Playwright Deep Research:** Triggered *only* when opening/researching a specific lead to inspect their `/blog`, `/changelog`, `/careers`, hero `<video>` presence, and recent company updates without burning `$0` limits on bulk crawls.
  - **Amazon-Style Lead Dossier (`/leads/[id]`):** Deep intelligence page per lead showing latest updates timeline, AI-detected video/content gaps, company/tech specs, verified contact box, humanized pitch composer, and similar leads.
  - **Hybrid Dynamic Scoring:** Adjustable workspace weight sliders + automatic weight tuning from **Booked / Skip** feedback.
  - **Spam-Safe, Anti-AI Humanized Outreach:** 1-click **Open in Gmail** (plain text, zero tracking pixels, zero automated SMTP headers) + **Copy DM** for Reddit/X/YouTube + **Team Inbox Rotation** (splitting daily sends across 2–3 team members) + `Due Today` 4-step follow-up queue.
  - **Analytics Page (`/analytics`):** Visual charts for Signal Source Performance, Outreach Funnel, 30-Day Activity & Reply Trend, and Dynamic Score Calibration.
- **Non-Goals (Phase 1):**
  - Paid APIs (Apify, Tavily, Anymailfinder, MillionVerifier, Instantly).
  - Automated SMTP cold email blasting (replaced by 1-click Gmail/DM human send to guarantee deliverability).
- **Anti-Goals:**
  - Polished, corporate "AI-sounding" templates (no em-dashes, no "I hope this finds you well", no buzzwords).
  - Sending cold blasts from your primary agency domain.

## 3. Constraints
- **Budget:** Strict `$0` until Client #1 pays.
- **Rate Limits:** Gemini `2.5-flash-lite` (`15 RPM`), Groq fallback (`1,000 req/day`), Supabase Free (`500 MB` DB, `5 GB` egress), Vercel Hobby (`100 GB` transfer), Gmail safe human send (`25–35/day` per team member inbox).
- **Security:** Supabase Auth + Row-Level Security (`workspace_id` isolation) on every table; API keys strictly server-side.

## 4. Approaches Considered
1. **Approach A — Lean Python CLI + SQLite + CSV:** Fastest to first email, but no live dashboard or analytics to demo.
2. **Approach B — Full FastAPI + Supabase + Next.js Portal (Chosen):** Delivers the production multi-tenant portal, deep lead dossiers, and analytics dashboard from day one.

## 5. Architecture & Interfaces (Decided)
- **Backend (`backend/` on FastAPI + Python 3.11+):**
  - `scrapers/`: `show_hn.py`, `product_hunt.py`, `youtube_rss.py`, `reddit_json.py` (all normalizing into `LeadCandidate`).
  - `enrichment/`: `website_crawler.py` (fast footer/about email check), `mx_validator.py` (`dnspython` MX + disposable filter), and `playwright_deep_dive.py` (**on-demand** crawler for `/changelog`, `/blog`, hero video detection, and tech stack).
  - `scoring/`: `dynamic_scorer.py` (combines workspace weight sliders + feedback history) & `humanizer_pitch.py` (Gemini Free Tier + Groq fallback, enforcing <55 words, lowercase subjects, randomized human personas, zero AI clichés).
  - `api/`: FastAPI endpoints (`POST /runs/trigger`, `POST /leads/{id}/deep-research`, `GET /leads`, `GET /leads/{id}`, `PATCH /leads/{id}/rerank`, `PATCH /workspace/weights`, `GET /analytics/summary`, `GET /export/csv`) with Supabase JWT verification.
- **Database (`supabase/schema.sql`):**
  - Tables: `workspaces` (includes `plan_tier`, `monthly_lead_limit`, `billing_cycle`, `scoring_weights` JSONB), `icp_configs`, `leads` (includes `deep_research_json`, `latest_updates`, `detected_gaps`, `tech_stack`, `dynamic_score`), `outreach_logs` (tracks `sent_by_member`, `channel` email/dm, `step_number`, `reply_sentiment`), and `score_feedback`.
- **Frontend (`frontend/` on Next.js App Router + Vercel Hobby):**
  - `/login`: Supabase Auth.
  - `/radar`: ICP & Signal Mode Configurator + Dynamic Scoring Weight Sliders.
  - `/leads`: Filterable Lead Queue with Dynamic Score & Channel badges.
  - `/leads/[id]`: **Amazon-Style Lead Dossier** (Signal & Playwright Updates Timeline, AI Needs & Gaps Audit, Tech/Channel Specs, Sticky Contact & Humanized Pitch Composer with 1-click Gmail/Copy DM, Similar Leads).
  - `/outreach`: `Due Today` follow-up queue, team member send-limit tracker (`25/day` per member), and 4-step sequence manager.
  - `/analytics`: KPI strip + 4 interactive charts (Source Performance, Conversion Funnel, 30-Day Send/Reply Trend, Score Calibration).
  - `/billing`: Usage meter + Starter (`$299–$499/mo`), Growth (`$899–$1,200/mo`), Scale (`$2,000–$3,000/mo`), and **Enterprise (Custom Plan)**.

## 6. Open Decisions Left to Implementation Planning
- Exact charting library for `/analytics` (Recharts vs. lightweight SVG/Tremor) and Playwright deployment footprint on Render/Koyeb free tier (or running Playwright locally/via GitHub Actions worker if free container RAM is `<512 MB`).

## 7. Lead Lifecycle, Expiration & Instagram-Style Archive
To keep the Supabase Free Tier (`500 MB`) lean and ensure your team only works fresh buying signals:
1. **Active Window (`status = 'active'`):** Every newly discovered lead gets an `expires_at` timestamp (default `14 days` for fast-moving launches/Reddit posts, `30 days` for YouTube cadence gaps). Leads marked **In Outreach**, **Replied**, or **Booked** are pinned and never auto-expire.
2. **Soft-Expired Archive (`status = 'archived'`):** When `expires_at` passes without action, a daily cron moves the lead into the **Archive** view (`/leads?tab=archive`) with a `restore_until` grace window (`14 days`, configurable per workspace). Users can browse expired leads and click **Restore** to bring any lead back to Active.
3. **Hard Purge (`status = 'purged'`):** Once `restore_until` passes, the daily cleanup job hard-deletes the heavy `deep_research_json` and lead row from `leads`, retaining only lightweight aggregate counts in analytics so database storage stays flat at `$0`.
- **Monotonic Billing Quota (No Reset on Expiry):** `workspaces.leads_used_this_cycle` is an append-only counter incremented when a new unique lead is ingested—it is **never** decremented when leads expire, are archived, or are purged. It resets only when the workspace's billing cycle rolls over (`cycle_resets_at`).
