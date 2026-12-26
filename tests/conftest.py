from datetime import date

import pytest

from app.models import PostForm
from app.storage import PostStore


@pytest.fixture
def store(tmp_path):
    return PostStore(tmp_path)


@pytest.fixture
def make_form():
    def _make(**overrides):
        data = {
            "title": "Hello",
            "content": "Body",
            "published_on": date(2026, 1, 1),
            "status": "published"
        }
        return PostForm(**(data | overrides))
    return _make

