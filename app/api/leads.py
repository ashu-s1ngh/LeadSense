import logging
import math

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from app.core.config import settings
from app.db.session import get_db
from app.db.models import Lead
from app.schemas.lead import LeadResponse, ManualLeadCreate
from app.services.github import KEYWORD_PATTERN, GitHubProvider, RateLimitError, TokenRefusedError
from app.services.leads import build_lead, save_new_leads
from app.services.limits import Cooldown, RateLimiter
from app.services.scorer import ProgressionEngine

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/leads", tags=["Leads"])

# One window for every caller of the sync route: anything that can reach the API could press sync in a loop and use
# up the GitHub quota. The scheduled job is not held back by it: it calls the service, not the route.
sync_cooldown = Cooldown(settings.SYNC_COOLDOWN_SECONDS)
SYNC_TOO_SOON = "Sync was started a moment ago. Try again shortly."
SYNC_RATE_LIMITED = "GitHub rate limit reached. Try again later."  # the other 429: GitHub's limit, not the window

MANUAL_LEAD_RATE_WINDOW_SECONDS = 60
manual_lead_rate_limiter = RateLimiter(settings.MANUAL_LEADS_PER_MINUTE, MANUAL_LEAD_RATE_WINDOW_SECONDS)
MANUAL_LEAD_RATE_LIMITED = "Manual lead creation limit reached. Try again later."

# One answer of the lead list holds a page, not the table: the table grows with every sync, the answer must not.
DEFAULT_LIMIT = 100
MIN_LIMIT = 1  # a negative limit is no limit at all to SQLite
MAX_LIMIT = 500
MIN_OFFSET = 0
# Far above any table this app will hold, and far below 2**63: a larger number is one SQLite cannot take, which
# would be a 500 and not an empty page.
MAX_OFFSET = 1_000_000

@router.post("/", response_model=LeadResponse)
async def create_lead(lead_in: ManualLeadCreate, request: Request, db: AsyncSession = Depends(get_db)):
    client_key = request.client.host if request.client else "unknown"
    retry_after = manual_lead_rate_limiter.claim(client_key)
    if retry_after:
        raise HTTPException(
            status_code=429,
            detail=MANUAL_LEAD_RATE_LIMITED,
            headers={"Retry-After": str(retry_after)},
        )

    db_lead = build_lead(lead_in, ProgressionEngine())

    db.add(db_lead)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=409, detail="A lead with this URL already exists.") from None
    await db.refresh(db_lead)

    return db_lead

@router.get("/", response_model=list[LeadResponse])
async def get_leads(
    limit: int = Query(DEFAULT_LIMIT, ge=MIN_LIMIT, le=MAX_LIMIT),
    offset: int = Query(MIN_OFFSET, ge=MIN_OFFSET, le=MAX_OFFSET),
    db: AsyncSession = Depends(get_db),
):
    # Newest first, and the `id` as a second key: the leads of one sync share their `created_at`, and in an order
    # that leaves them tied two pages could repeat a lead or leave one out.
    newest_first = select(Lead).order_by(Lead.created_at.desc(), Lead.id.desc())
    result = await db.execute(newest_first.limit(limit).offset(offset))
    leads = result.scalars().all()
    return leads

@router.post("/sync", response_model=list[LeadResponse])
async def sync_github_leads(keyword: str = Query("fastapi", pattern=KEYWORD_PATTERN), db: AsyncSession = Depends(get_db)):
    # Asked first, before anything is made for GitHub; a sync that goes on starts the window, however it ends.
    # A refusal is not logged: a loop of presses must not fill the log, and the server's access log shows each 429.
    left = sync_cooldown.claim()
    if left > 0:
        # The number is in the header, whole seconds rounded up, so never 0; the sentence is fixed, like the others.
        raise HTTPException(status_code=429, detail=SYNC_TOO_SOON, headers={"Retry-After": str(math.ceil(left))})
    github_provider = GitHubProvider()
    # Clients only ever get these fixed sentences; the real error stays in the server log.
    try:
        fetched_leads = await github_provider.fetch_leads(keyword)
    except RateLimitError:
        logger.warning("GitHub sync refused: rate limit reached")
        raise HTTPException(status_code=429, detail=SYNC_RATE_LIMITED)
    except TokenRefusedError as error:
        # The log names the setting; the client gets the same answer as for any failure, not that a token exists.
        logger.error("GitHub sync failed: %s", error)
        raise HTTPException(status_code=502, detail="Could not fetch leads from GitHub.")
    except Exception:
        logger.exception("GitHub sync failed")
        raise HTTPException(status_code=502, detail="Could not fetch leads from GitHub.")

    return await save_new_leads(db, fetched_leads)