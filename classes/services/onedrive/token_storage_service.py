"""Token storage service."""

from __future__ import annotations

import json
from typing import Optional

from models.token_models import TokenResponse
from models.token_storage_models import StoredToken


class TokenStorageService:
    """Stores and loads token data from disk."""

    def save_token(self, token: TokenResponse, token_file_path: str) -> None:
        """Save token to a JSON file."""

        stored = StoredToken(
            access_token=token.access_token,
            token_type=token.token_type,
            expires_in=token.expires_in,
            scope=token.scope,
            refresh_token=token.refresh_token,
        )
        with open(token_file_path, "w", encoding="utf-8") as file_handle:
            file_handle.write(str(stored))

    def load_token(self, token_file_path: str) -> StoredToken:
        """Load token from a JSON file."""

        with open(token_file_path, "r", encoding="utf-8") as file_handle:
            data = json.loads(file_handle.read())
        return StoredToken(
            access_token=str(data.get("access_token", "")),
            token_type=str(data.get("token_type", "Bearer")),
            expires_in=int(data.get("expires_in", 0)),
            scope=str(data.get("scope", "")) if data.get("scope") else None,
            refresh_token=str(data.get("refresh_token", "")) if data.get("refresh_token") else None,
        )

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps({"service": "TokenStorageService"}, ensure_ascii=True)
