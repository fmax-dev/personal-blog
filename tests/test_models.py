from datetime import date

import pytest
from pydantic import ValidationError

from app.models import PostForm


def make(**overrides):
    data = {
        "title": "Hello",
        "content": "Body",
        "published_on": date(2026, 1, 1)
    }
    return PostForm(**(data | overrides))


def test_defaults_to_drafts():
    assert make().status == "draft"


@pytest.mark.parametrize("field,value", [
    ("title", "   "), ("title", "x" * 151),
    ("content", ""), ("content", "x" * 50_001),
    ("status", "hidden"), ("published_on", ""),
])
def test_rejects_bad_input(field, value):
    with pytest.raises(ValidationError):
        make(**{field: value})


def test_normalises_line_endings():
    assert make(content="one\r\ntwo").content == "one\ntwo"

