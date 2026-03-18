"""Token request model."""

from __future__ import annotations

import json
from dataclasses import dataclass


@dataclass(frozen=True)
class TokenRequest:
    """Token request with authorization code."""

    authorization_code: str

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps(self.__dict__, ensure_ascii=True)
