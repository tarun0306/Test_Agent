"""AI context loader."""

from __future__ import annotations

import json
import os
from typing import Dict


class AIContextLoader:
    """Loads AI context markdown files from /docs/context/."""

    def __init__(self, root_path: str) -> None:
        """Initialize with the project root path."""

        self._root_path = root_path

    def load_context(self, file_name: str) -> str:
        """Load a context file by name."""

        context_path = os.path.join(self._root_path, "docs", "context", file_name)
        with open(context_path, "r", encoding="utf-8") as file_handle:
            return file_handle.read()

    def replace_headers(self, content: str, replacements: Dict[str, str]) -> str:
        """Replace H1/H2/H3 headings with provided values."""

        updated = content
        for header, value in replacements.items():
            updated = updated.replace(header, value)
        return updated

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps({"utility": "AIContextLoader"}, ensure_ascii=True)
