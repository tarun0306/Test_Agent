"""Token response models."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Mapping, Optional


@dataclass(frozen=True)
class TokenResponse:
    """Token response from Microsoft Graph auth flow."""

    access_token: str
    token_type: str
    expires_in: int
    scope: Optional[str]
    refresh_token: Optional[str]

    @classmethod
    def from_msal_result(cls, result: Mapping[str, object]) -> TokenResponse:
        """Build a token response from MSAL result data."""

        return cls(
            access_token=str(result.get("access_token", "")),
            token_type=str(result.get("token_type", "Bearer")),
            expires_in=int(result.get("expires_in", 0)),
            scope=str(result.get("scope", "")) if result.get("scope") else None,
            refresh_token=str(result.get("refresh_token", "")) if result.get("refresh_token") else None,
        )

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps(self.__dict__, ensure_ascii=True)
