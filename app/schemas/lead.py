from pydantic import BaseModel, ConfigDict, HttpUrl, field_validator
from pydantic_core import PydanticCustomError
from datetime import datetime
from typing import Optional

# Size of the `leads.url` column.
URL_MAX_LENGTH = 255

class LeadCreate(BaseModel):
    title: str
    url: HttpUrl
    source: str
    author: Optional[str] = None
    tech_stack: list[str] = []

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
