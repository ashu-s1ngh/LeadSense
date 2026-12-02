import unicodedata
from itertools import pairwise

from pydantic import AfterValidator, BaseModel, ConfigDict, Field, HttpUrl, StringConstraints, field_validator
from pydantic_core import PydanticCustomError
from datetime import datetime
from typing import Annotated, Optional

# Sizes of the `leads.url` column and of the `title`, `source` and `author` columns.
URL_MAX_LENGTH = 255
TEXT_MAX_LENGTH = 255
TAG_MAX_LENGTH = 50
TAGS_MAX_COUNT = 20

# Unicode categories no lead text may hold: control (a NUL, a terminal escape, a tab or line break inside the text),
# format (direction overrides, zero-width characters, the byte order mark, the soft hyphen) and the two separators
# that many programs take for a line break (U+2028, U+2029).
REFUSED_CATEGORIES = frozenset({"Cc", "Cf", "Zl", "Zp"})

# The two format characters that real text is spelled with: the joiner makes one emoji of several (a family, a flag),
# the non-joiner is part of Persian and Indic words. Neither reorders text, breaks a line or tells a terminal anything.
# Each only between two other characters, where it does that work: so no text is made of them alone and looks empty,
# and none is padded with a run of them. Every other format character stays refused.
JOINERS = ("\N{ZERO WIDTH JOINER}", "\N{ZERO WIDTH NON-JOINER}")

def refuse_control_characters(text: str) -> str:
    # Stored text is shown in the dashboard and may be printed to a log or a terminal: a direction override shows it
    # reversed, a zero-width character makes it look empty, a line break forges a log line. Refused, not removed:
    # taking a character out can change what the text says.
    misplaced = text.startswith(JOINERS) or text.endswith(JOINERS) or any(one in JOINERS and other in JOINERS for one, other in pairwise(text))
    if misplaced or any(character not in JOINERS and unicodedata.category(character) in REFUSED_CATEGORIES for character in text):
        # No values in the message or its context: they would be repeated in the answer.
        raise PydanticCustomError("text_has_control_characters", "Text should not contain control or invisible formatting characters")
    return text

# Runs after the string's own checks, so it sees the text without its outer spaces and line ends (the first and the
# last character it judges are the ones that get stored), and never a text above the size limit.
PLAIN = AfterValidator(refuse_control_characters)

Text = Annotated[str, StringConstraints(min_length=1, max_length=TEXT_MAX_LENGTH), PLAIN]
Author = Annotated[str, StringConstraints(max_length=TEXT_MAX_LENGTH), PLAIN]
Tag = Annotated[str, StringConstraints(min_length=1, max_length=TAG_MAX_LENGTH), PLAIN]

class LeadCreate(BaseModel):
    # Lengths are checked after the outer spaces are removed.
    # Unknown fields are refused: a dropped field would look accepted to the caller.
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    title: Text
    url: HttpUrl
    source: Text
    author: Optional[Author] = None
    tech_stack: list[Tag] = Field(default=[], max_length=TAGS_MAX_COUNT)

    @field_validator("author")
    @classmethod
    def empty_author_is_none(cls, author: str | None) -> str | None:
        return author or None

    @field_validator("url")
    @classmethod
    def url_uses_https(cls, url: HttpUrl) -> HttpUrl:
        # A stored URL is shown as a link: over plain `http` the page behind it can be read or swapped on the way.
        if url.scheme != "https":
            raise PydanticCustomError("url_not_https", "URL should use the https scheme")
        return url

    @field_validator("url")
    @classmethod
    def url_has_no_credentials(cls, url: HttpUrl) -> HttpUrl:
        # A stored URL is shown as a link: a password would be published, and a user name
        # such as `github.com@` makes another host look like GitHub.
        if url.username is not None or url.password is not None:
            # No values in the message or its context: they would be repeated in the answer.
            raise PydanticCustomError("url_has_credentials", "URL should not contain a user name or password")
        return url

    @field_validator("url")
    @classmethod
    def url_fits_the_column(cls, url: HttpUrl) -> HttpUrl:
        # Measured after percent-encoding, because that is the text that gets stored.
        if len(str(url)) > URL_MAX_LENGTH:
            raise PydanticCustomError(
                "url_too_long",
                "URL should have at most {max_length} characters once encoded",
                {"max_length": URL_MAX_LENGTH},
            )
        return url

class LeadResponse(BaseModel):
    """A stored lead. Not derived from `LeadCreate`: reading a row must never fail on an input rule."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    url: str
    source: str
    author: Optional[str] = None
    tech_stack: list[str] = []
    comfort_score: int
    created_at: datetime
