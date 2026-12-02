# LeadSense

An automated, full-stack gig-tracking platform designed to seamlessly aggregate, score, and manage freelance developer opportunities.

LeadSense autonomously monitors platforms like GitHub for open issues matching a predefined technical skill matrix, evaluates them via a custom progression engine, and surfaces high-value leads on a clean, edge-to-edge SaaS dashboard.

## 🚀 Features

- **Automated Background Sync:** Utilizes APScheduler to run asynchronous fetching tasks at defined intervals without blocking the main API thread.
- **Intelligent Scoring Engine:** Automatically assigns a "Comfort Score" (out of 5) to incoming leads based on tech stack alignment.
- **Duplicate Prevention:** Checks incoming URLs against the database in real-time, executing commits only for novel leads.
- **Edge-to-Edge Dashboard:** A brutalist, dark-themed responsive UI built with Tailwind CSS, featuring client-side pagination and real-time mapping of SQLite data.
- **Schema Versioning:** Database architecture and iterative changes (like tracking issue authors) are managed entirely through Alembic migrations.

## 🛠️ Tech Stack

**Backend**

- **Framework:** FastAPI (Python)
- **Database:** SQLite via SQLAlchemy (Async)
- **Migrations:** Alembic
- **Automation:** APScheduler
- **Network:** aiohttp, Pydantic (Data Validation)

**Frontend**

- **UI/UX:** HTML5, Tailwind CSS
- **Logic:** Vanilla JavaScript (ES6+), Fetch API
- **Design Language:** High-contrast, minimalist SaaS aesthetic

## ⚙️ Getting Started

### 1. Backend Setup

Clone the repository and install the required dependencies:

```bash
git clone https://github.com/ashu-s1ngh/LeadSense.git
cd LeadSense
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Running the tests

The tests are offline: GitHub is faked and any real network call fails the test.

```bash
pip install -r requirements-dev.txt
python -m pytest
```

### 2. Database Initialization

LeadSense uses Alembic to manage the SQLite database schema. Construct the tables by running the latest migration:

```bash
alembic upgrade head
```

### 3. Run the API Engine

Start the FastAPI server. The APScheduler background task fetches new GitHub issues every 60 minutes; the first run is one interval after start-up, so use "Force sync now" on the dashboard for an immediate fetch.

```bash
uvicorn app.main:app --reload
```

By default uvicorn listens on `127.0.0.1`, so only this machine can reach the API. When running it:

- **Do not pass `--host 0.0.0.0`.** The API has no login, and that address opens it to every machine on the network.
- **Add `--limit-concurrency 20`**, far more than one person's dashboard uses at once. While 20 connections are open or 20 requests are running, uvicorn answers every new request with 503 at once and does not call the app, so a flood cannot pile work onto it. It closes none of the open connections: a held one stays open, and while held ones fill the limit the dashboard gets 503 too.
- **Put a reverse proxy in front of anything reachable from another machine.** Neither this app nor uvicorn ends a new connection that sends its request headers slowly or sends nothing at all (`BODY_TIMEOUT_SECONDS` starts only when the body is read), so that needs a proxy with time limits for both.

### Configuration

Settings are read from the environment or from a `.env` file in the folder the server is started from.

| Setting | Default | Meaning |
|---|---|---|
| `DATABASE_URL` | `sqlite+aiosqlite:///./leadsense.db` | Database location. The legacy `Database_URL` name is also accepted. The server and Alembic resolve relative SQLite paths from the repo's folder. Run `alembic` from the repo root, or pass its `alembic.ini` with `-c` when starting elsewhere |
| `CORS_ORIGINS` | ports 5500 and 8000 on `127.0.0.1` and `localhost` | Comma-separated pages allowed to call the API |
| `ALLOWED_HOSTS` | `127.0.0.1,localhost` | Comma-separated host names the API answers to; a request under any other name gets 400. Plain names only, no `*` and no port; an IPv6 address in brackets, `[::1]` |
| `SYNC_INTERVAL_MINUTES` | `60` | Minutes between background fetches (minimum 5) |
| `SYNC_COOLDOWN_SECONDS` | `10` | Seconds that must pass after a sync was started through the API before the next one is let through; one asked for sooner gets 429 with `Retry-After`. `0` switches it off; maximum 3600. The background fetch is not held back by it |
| `MANUAL_LEADS_PER_MINUTE` | `30` | Manual leads allowed per client address and process in a rolling minute (range 1–300); excess requests get 429 with `Retry-After` |
| `GITHUB_TOKEN` | empty | Optional GitHub token; with one, GitHub's search allows 30 requests a minute and not 10. Use a fine-grained token with no repository permissions and keep it in `.env`, which Git ignores |
| `MAX_BODY_BYTES` | `65536` | Largest request body accepted, in bytes; a larger one gets 413 (minimum 32768, maximum 10485760) |
| `BODY_TIMEOUT_SECONDS` | `30` | Seconds a request body may take to arrive in full; a slower one gets 408 (minimum 5, maximum 300) |
| `SCHEDULER_ENABLED` | `true` | Set to `false` to run the API without the background fetch |
| `DB_ECHO` | `false` | Set to `true` to print every SQL statement while debugging |
| `LOG_LEVEL` | `INFO` | Lowest level of the app's own log lines that is written: `DEBUG`, `INFO`, `WARNING` or `ERROR`, in capitals; any other value stops the start. The scheduler's warnings (a missed run) are written whatever it says |

### 4. Launch the Dashboard

The frontend operates independently via API calls.

1. Serve the `frontend` directory on port 5500, either with VS Code Live Server (its default port) or with:

   ```bash
   python -m http.server 5500 --bind 127.0.0.1 --directory frontend
   ```

2. Open `http://127.0.0.1:5500` in your browser.
3. The dashboard will automatically fetch data from `http://127.0.0.1:8000` and populate the gig pipeline.

Opening `index.html` straight from disk no longer works: the API only answers pages from the origins listed in `CORS_ORIGINS`, and it refuses write requests from any other site. To serve the dashboard from a different address, set a comma-separated list in `.env`, for example `CORS_ORIGINS=http://127.0.0.1:3000,http://localhost:3000`. Wildcards are rejected at start-up. If the API itself is reached under another name than `127.0.0.1` or `localhost`, add that name to `ALLOWED_HOSTS`.

## 🏗️ Project Architecture

```text
LeadSense/
├── alembic/                # Database migration scripts
├── app/
│   ├── main.py             # FastAPI app and Lifespan manager (APScheduler)
│   ├── core/               # App configuration and shared middleware
│   ├── db/
│   │   ├── models.py       # SQLAlchemy ORM models (Lead)
│   │   └── session.py      # Async engine and session factories
│   ├── schemas/
│   │   └── lead.py         # Pydantic validation models
│   └── services/
│       ├── automation.py   # Scheduled GitHub sync job
│       ├── github.py       # Async GitHub provider
│       ├── leads.py        # Lead persistence and shared creation logic
│       └── scorer.py       # Lead skill scoring
├── frontend/
│   └── index.html          # Edge-to-edge Tailwind dashboard
├── alembic.ini             # Alembic configuration
└── requirements.txt
```

## 📖 Development Philosophy

This project is built on a 70/30 practical learning split—prioritizing 70% hands-on engineering and 30% architectural theory. It serves as a continuous project journal for mastering backend systems, asynchronous task scheduling, and seamless API-to-frontend integrations.

## 🗺️ Roadmap

- [x] Wire the "Force Sync Now" UI button to trigger immediate backend fetches.
- [ ] Expand scraping modules to include Upwork and Reddit pipelines.
- [ ] Implement Discord webhooks for instant notifications on score 4+ gigs.
- [ ] Transition from local web view to a native desktop application wrapper (Tauri/Electron).
