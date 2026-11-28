from pydantic import BaseModel, ConfigDict, Field, HttpUrl, StringConstraints, field_validator
from pydantic_core import PydanticCustomError
from datetime import datetime
from typing import Annotated, Optional

# Sizes of the `leads.url` column and of the `title`, `source` and `author` columns.
URL_MAX_LENGTH = 255
TEXT_MAX_LENGTH = 255
TAG_MAX_LENGTH = 50
TAGS_MAX_COUNT = 20

Text = Annotated[str, StringConstraints(min_length=1, max_length=TEXT_MAX_LENGTH)]
Tag = Annotated[str, StringConstraints(min_length=1, max_length=TAG_MAX_LENGTH)]

class LeadCreate(BaseModel):
    # Lengths are checked after the outer spaces are removed.
    # Unknown fields are refused: a dropped field would look accepted to the caller.
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    title: Text
    url: HttpUrl
    source: Text
    author: Optional[str] = Field(default=None, max_length=TEXT_MAX_LENGTH)
    tech_stack: list[Tag] = Field(default=[], max_length=TAGS_MAX_COUNT)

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
