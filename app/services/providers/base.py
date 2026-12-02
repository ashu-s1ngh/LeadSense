import re
from typing import Protocol
import xml.etree.ElementTree as ET

import aiohttp

from app.core.url_security import is_public_https_url
from app.schemas.lead import TEXT_MAX_LENGTH, LeadCreate

TIMEOUT_SECONDS = 10
MAX_ANSWER_BYTES = 1_000_000
READ_BYTES = 65_536
TOO_LARGE = "Provider answer is too large"
HTML_TAG_RE = re.compile(r"<[^>]+>")
XML_FORBIDDEN_RE = re.compile(rb"<!(?:DOCTYPE|ENTITY)\b", re.IGNORECASE)


class ProviderError(Exception):
    """The lead source could not be read."""


class RateLimitError(ProviderError):
    """The lead source asked us to slow down."""


class TokenRefusedError(ProviderError):
    """The lead source did not take the token it was sent."""


class LeadProvider(Protocol):
    source_name: str

    async def fetch_leads(self, keyword: str) -> list[LeadCreate]:
        ...


def clip_text(value: object, limit: int = TEXT_MAX_LENGTH) -> object:
    return value[:limit] if isinstance(value, str) else value


def strip_html(value: str) -> str:
    cleaned = HTML_TAG_RE.sub(" ", value)
    return " ".join(cleaned.split())


async def read_limited_body(response: aiohttp.ClientResponse, max_bytes: int = MAX_ANSWER_BYTES) -> bytes:
    limit = str(max_bytes)
    declared = response.headers.get("Content-Length", "").lstrip("0")
    if declared.isascii() and declared.isdigit() and (len(declared), declared) > (len(limit), limit):
        raise ProviderError(TOO_LARGE)
    pieces, room = [], max_bytes + 1
    while room and (piece := await response.content.read(min(room, READ_BYTES))):
        pieces.append(piece)
        room -= len(piece)
    if not room:
        raise ProviderError(TOO_LARGE)
    return b"".join(pieces)


def parse_safe_xml(body: bytes) -> ET.Element:
    """Parse RSS/Atom XML while rejecting DOCTYPE/ENTITY declarations (XXE / entity expansion)."""
    if XML_FORBIDDEN_RE.search(body[:8192]):
        raise ProviderError("XML feed contains forbidden DTD or entity declarations")
    try:
        return ET.fromstring(body)
    except ET.ParseError as error:
        raise ProviderError("XML feed is malformed") from error
