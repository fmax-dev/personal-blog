import os
import tempfile
from pathlib import Path

import frontmatter

from app.models import Post, PostForm


class PostStore:
    def __init__(self, directory: Path):
        self.directory = directory
