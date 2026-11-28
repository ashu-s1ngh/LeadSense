import asyncio
import logging
import re

import aiohttp
from pydantic import ValidationError
from app.schemas.lead import TEXT_MAX_LENGTH, LeadCreate

logger = logging.getLogger(__name__)

# The keyword is placed inside a quoted phrase of the GitHub search string,
# so quotes and colons must never get through.
KEYWORD_PATTERN = r"^[A-Za-z0-9.][A-Za-z0-9 +.#-]{0,49}$"

# Connecting and reading the whole answer; aiohttp's own five minutes would hold the sync button and the job's only run.
TIMEOUT_SECONDS = 10

# What GitHub asks of every client. The version is the one a request without the header gets, so naming it changes
# no answer. GitHub supports it until 2028-03-10 and answers 410 after that: it must move to a newer one before then.
HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "LeadSense",
    "X-GitHub-Api-Version": "2022-11-28",
}

# An aiohttp error's text holds the URL and what the other side said, so it is kept as the cause only.
REQUEST_FAILED = "GitHub request failed"

def clip(value):
    """Cut outside text to the column size: a long title is still a lead. Other types go to validation as they are."""
    return value[:TEXT_MAX_LENGTH] if isinstance(value, str) else value

class ProviderError(Exception):
    """The lead source could not be read."""

class RateLimitError(ProviderError):
    """The lead source asked us to slow down."""

class GitHubProvider:
    BASE_URL = "https://api.github.com/search/issues"

    async def fetch_leads(self, keyword: str) -> list[LeadCreate]:
        if not re.fullmatch(KEYWORD_PATTERN, keyword):
            raise ValueError("Invalid search keyword")

        query = f'"{keyword}" state:open type:issue'
        params = {
            "q": query,
            "sort": "created",
            "order": "desc",
            "per_page": 10,
        }

        try:
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=TIMEOUT_SECONDS), headers=HEADERS) as session:
                # No redirect is followed: the answer comes from the address above, or its status refuses it below.
                async with session.get(self.BASE_URL, params=params, allow_redirects=False) as response:
                    if response.status == 429 or (
                        response.status == 403
                        and (response.headers.get("x-ratelimit-remaining") == "0" or "retry-after" in response.headers)
                    ):
                        raise RateLimitError(f"GitHub rate limit reached: {response.status}")
                    if response.status != 200:
                        raise ProviderError(f"Failed to fetch leads from GitHub: {response.status}")

                    data = await response.json()
                    leads, skipped = [], 0
                    for item in data.get("items", []):
                        try:
                            leads.append(
                                LeadCreate(
                                    title=clip(item["title"]),
                                    url=item["html_url"],
                                    source="GitHub",
                                    author=clip(item.get("user", {}).get("login", "Unknown")),
                                    tech_stack=[keyword],
                                )
                            )
                        except ValidationError:
                            skipped += 1
                    if skipped:
                        # Count only: the rejected values come from outside and stay out of the log.
                        logger.warning("GitHub sync skipped %d item(s) that failed validation", skipped)
                    return leads
        except (aiohttp.ClientError, asyncio.TimeoutError) as error:  # aiohttp's total timeout is not a ClientError
            raise ProviderError(REQUEST_FAILED) from error
