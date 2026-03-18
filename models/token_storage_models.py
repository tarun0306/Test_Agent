"""Token storage models."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class StoredToken:
    """Stored token representation for file persistence."""

    access_token: str
    token_type: str
    expires_in: int
    scope: Optional[str]
    refresh_token: Optional[str]

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps(self.__dict__, ensure_ascii=True)
