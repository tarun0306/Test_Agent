"""Download result models."""

from __future__ import annotations

import json
from dataclasses import dataclass


@dataclass(frozen=True)
class DownloadResult:
    """Download result with target path."""

    target_path: str
    bytes_written: int

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps(self.__dict__, ensure_ascii=True)
