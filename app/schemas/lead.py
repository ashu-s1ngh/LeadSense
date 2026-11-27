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
    model_config = ConfigDict(str_strip_whitespace=True)

    title: Text
    url: HttpUrl
    source: Text
    author: Optional[str] = Field(default=None, max_length=TEXT_MAX_LENGTH)
    tech_stack: list[Tag] = Field(default=[], max_length=TAGS_MAX_COUNT)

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
