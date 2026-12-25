from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


# What the admin submits
class PostForm(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=150)
    content: str = Field(min_length=1, max_length=50_000)
    published_on: date
    status: Literal["draft", "published"] = "draft"

    @field_validator("content", mode= "before")
    @classmethod
    def normalise_line_endings(cls, value):
        if isinstance(value, str):
            return value.replace("\r\n", "\n")
        return value


# What gets stored
class Post(PostForm):
    post_id: int = Field(ge=1)
    created_at: datetime
    updated_at: datetime