import logging

from sqlalchemy.exc import SQLAlchemyError

from app.services.github import GitHubProvider, ProviderError
from app.services.leads import save_new_leads
from app.db.session import AsyncSessionLocal as session

logger = logging.getLogger(__name__)

async def auto_sync_github_gigs():
    print("Background Task: Waking up to fetch gigs...")
    provider = GitHubProvider()

    try:
        fetched_leads = await provider.fetch_leads("fastapi")
    except ProviderError as e:
        print(f"Background Task Failed: {e}")
        return
    except Exception as e:
        # Type only: an error nobody raised on purpose can carry in its text what it choked on, a lead's field for one.
        print(f"Background Task Failed: {type(e).__name__}")
        return

    try:
        async with session() as db:
            saved_leads = await save_new_leads(db, fetched_leads)
    except SQLAlchemyError as e:
        # Type only: the error text carries the SQL statement with lead values.
        logger.error("Background sync could not save leads: %s", type(e).__name__)
        return

    if saved_leads:
        print(f"Background Task: Successfully auto-synced {len(saved_leads)} new gigs!")
    else:
        print("Background Task: No new gigs found.")
