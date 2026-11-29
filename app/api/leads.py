import logging

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.db.session import get_db
from app.db.models import Lead
from app.schemas.lead import LeadCreate, LeadResponse
from app.services.github import KEYWORD_PATTERN, GitHubProvider, RateLimitError, TokenRefusedError
from app.services.leads import save_new_leads

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/leads", tags=["Leads"])

# One answer of the lead list holds a page, not the table: the table grows with every sync, the answer must not.
DEFAULT_LIMIT = 100
MIN_LIMIT = 1  # a negative limit is no limit at all to SQLite
MAX_LIMIT = 500
MIN_OFFSET = 0
# Far above any table this app will hold, and far below 2**63: a larger number is one SQLite cannot take, which
# would be a 500 and not an empty page.
MAX_OFFSET = 1_000_000

@router.post("/", response_model=LeadResponse)
async def create_lead(lead_in: LeadCreate, db: AsyncSession = Depends(get_db)):
    db_lead = Lead(**lead_in.model_dump(exclude = {"url"}), url= str(lead_in.url))

    db.add(db_lead)
    await db.commit()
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
    github_provider = GitHubProvider()
    # Clients only ever get these fixed sentences; the real error stays in the server log.
    try:
        fetched_leads = await github_provider.fetch_leads(keyword)
    except RateLimitError:
        logger.warning("GitHub sync refused: rate limit reached")
        raise HTTPException(status_code=429, detail="GitHub rate limit reached. Try again later.")
    except TokenRefusedError as error:
        # The log names the setting; the client gets the same answer as for any failure, not that a token exists.
        logger.error("GitHub sync failed: %s", error)
        raise HTTPException(status_code=502, detail="Could not fetch leads from GitHub.")
    except Exception:
        logger.exception("GitHub sync failed")
        raise HTTPException(status_code=502, detail="Could not fetch leads from GitHub.")

    return await save_new_leads(db, fetched_leads)