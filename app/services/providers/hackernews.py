import json
import logging
import re

import aiohttp
from pydantic import ValidationError

from app.schemas.lead import LeadCreate
from app.services.providers.base import (
    ProviderError,
    RateLimitError,
    TIMEOUT_SECONDS,
    clip_text,
    read_limited_body,
    strip_html,
)

logger = logging.getLogger(__name__)
PER_PAGE = 15
HN_BASE_URL = "https://hn.algolia.com/api/v1/search_by_date"
KEYWORD_RE = re.compile(r"^[A-Za-z0-9.][A-Za-z0-9 +.#_-]{0,49}$")


class HackerNewsProvider:
    source_name = "show_hn"

    async def fetch_leads(self, keyword: str = "ai") -> list[LeadCreate]:
        if not KEYWORD_RE.fullmatch(keyword):
            raise ValueError("Invalid search keyword")
        params = {"tags": "show_hn", "query": keyword, "hitsPerPage": PER_PAGE}
        headers = {"Accept": "application/json", "User-Agent": "LeadSense"}
        try:
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=TIMEOUT_SECONDS), headers=headers) as session:
                async with session.get(HN_BASE_URL, params=params, allow_redirects=False) as response:
                    if response.status == 429:
                        raise RateLimitError("Hacker News rate limit reached")
                    if response.status != 200:
                        raise ProviderError(f"Failed to fetch Show HN leads: {response.status}")
                    raw = await read_limited_body(response)
        except (aiohttp.ClientError, TimeoutError) as error:
            raise ProviderError("Hacker News request failed") from error

        try:
            payload = json.loads(raw)
        except (ValueError, RecursionError) as error:
            raise ProviderError("Hacker News answer is malformed") from error

        hits = payload.get("hits") if isinstance(payload, dict) else None
        if not isinstance(hits, list):
            raise ProviderError("Hacker News answer is malformed")

        leads: list[LeadCreate] = []
        for item in hits[:PER_PAGE]:
            if not isinstance(item, dict):
                continue
            object_id = str(item.get("objectID") or "").strip()
            raw_title = strip_html(str(item.get("title") or ""))
            if not object_id or not raw_title:
                continue
            author = strip_html(str(item.get("author") or "")) or "Unknown"
            hn_url = f"https://news.ycombinator.com/item?id={object_id}"
            tags = [keyword, "show_hn", "launch"]
            if not item.get("url"):
                tags.append("needs_demo")
            try:
                leads.append(
                    LeadCreate(
                        title=clip_text(raw_title),
                        url=hn_url,
                        source="Show HN",
                        author=clip_text(author),
                        tech_stack=tags,
                    )
                )
            except ValidationError:
                continue
        return leads
