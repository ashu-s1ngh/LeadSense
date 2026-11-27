import re

import aiohttp
from app.schemas.lead import LeadCreate

# The keyword is placed inside a quoted phrase of the GitHub search string,
# so quotes and colons must never get through.
KEYWORD_PATTERN = r"^[A-Za-z0-9.][A-Za-z0-9 +.#-]{0,49}$"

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

        async with aiohttp.ClientSession() as session:
            async with session.get(self.BASE_URL, params=params) as response:
                if response.status == 429 or (
                    response.status == 403
                    and (response.headers.get("x-ratelimit-remaining") == "0" or "retry-after" in response.headers)
                ):
                    raise RateLimitError(f"GitHub rate limit reached: {response.status}")
                if response.status != 200:
                    raise ProviderError(f"Failed to fetch leads from GitHub: {response.status}")
                
                data = await response.json()
                leads = [
                    LeadCreate(
                        title=item["title"],
                        url=item["html_url"],
                        source="GitHub",
                        author=item.get("user", {}).get("login", "Unknown"),
                        tech_stack=[keyword],
                    )
                    for item in data.get("items", [])
                ]
                return leads