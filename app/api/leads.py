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

@router.post("/", response_model=LeadResponse)
async def create_lead(lead_in: LeadCreate, db: AsyncSession = Depends(get_db)):
    db_lead = Lead(**lead_in.model_dump(exclude = {"url"}), url= str(lead_in.url))

    db.add(db_lead)
    await db.commit()
    await db.refresh(db_lead)

    return db_lead

@router.get("/", response_model=list[LeadResponse])
async def get_leads(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Lead).order_by(Lead.created_at.desc()))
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