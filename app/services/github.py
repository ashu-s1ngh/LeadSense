import asyncio
import json
import logging
import re

import aiohttp
from pydantic import ValidationError
from app.core.config import settings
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

# Ten issues are a few hundred kilobytes at most: a larger answer is not the one asked for and is not held in memory.
MAX_ANSWER_BYTES = 1_000_000
TOO_LARGE = "GitHub answer is too large"

# Asked for in one read. Above aiohttp's 256 KiB it would raise how much aiohttp itself holds and decompresses at once.
READ_BYTES = 65_536

# The rule of aiohttp's `response.json()`, matched from the start of the lowercased header.
JSON_CONTENT_TYPE = r"application/(?:[\w.+-]+?\+)?json"
NOT_JSON = "GitHub answer is not JSON"

# A parser's error holds the whole answer, so it is kept as the cause only.
MALFORMED = "GitHub answer is malformed"

def clip(value):
    """Cut outside text to the column size: a long title is still a lead. Other types go to validation as they are."""
    return value[:TEXT_MAX_LENGTH] if isinstance(value, str) else value

class ProviderError(Exception):
    """The lead source could not be read."""

class RateLimitError(ProviderError):
    """The lead source asked us to slow down."""

async def read_answer(response) -> bytes:
    """The body of an answer of at most `MAX_ANSWER_BYTES`; a larger one is refused, unread if it says so itself."""
    # Compared as text, so no run of digits is too long to judge. No other declared length is believed, also because
    # it is the size before decompression: the bytes are counted.
    limit = str(MAX_ANSWER_BYTES)
    declared = response.headers.get("Content-Length", "").lstrip("0")
    if declared.isascii() and declared.isdigit() and (len(declared), declared) > (len(limit), limit):
        raise ProviderError(TOO_LARGE)
    pieces, room = [], MAX_ANSWER_BYTES + 1
    # One read hands over what has arrived, not what was asked for; only an empty piece is the end.
    while room and (piece := await response.content.read(min(room, READ_BYTES))):
        pieces.append(piece)
        room -= len(piece)
    if not room:
        raise ProviderError(TOO_LARGE)
    return b"".join(pieces)

def parse_answer(body: bytes) -> dict:
    """A search answer: a JSON object whose `items` is a list."""
    try:
        data = json.loads(body)
    # `ValueError` is also what bytes in no Unicode encoding and a number of too many digits raise. Nesting deeper
    # than the stack holds is a `RecursionError`: about 130,000 levels on 16 MB, under 2,000 on a 256 KiB thread.
    except (ValueError, RecursionError) as error:
        raise ProviderError(MALFORMED) from error
    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        raise ProviderError(MALFORMED)
    return data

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

        # Read for each request, and never added to `HEADERS`, which every request shares.
        token = settings.GITHUB_TOKEN.get_secret_value()
        headers = {**HEADERS, "Authorization": f"Bearer {token}"} if token else HEADERS

        try:
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=TIMEOUT_SECONDS), headers=headers) as session:
                # No redirect is followed: the answer comes from the address above, or its status refuses it below,
                # and the token goes to no other address.
                async with session.get(self.BASE_URL, params=params, allow_redirects=False) as response:
                    if response.status == 429 or (
                        response.status == 403
                        and (response.headers.get("x-ratelimit-remaining") == "0" or "retry-after" in response.headers)
                    ):
                        raise RateLimitError(f"GitHub rate limit reached: {response.status}")
                    if response.status != 200:
                        raise ProviderError(f"Failed to fetch leads from GitHub: {response.status}")

                    if not re.match(JSON_CONTENT_TYPE, response.headers.get("Content-Type", "").lower()):
                        raise ProviderError(NOT_JSON)
                    data = parse_answer(await read_answer(response))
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
