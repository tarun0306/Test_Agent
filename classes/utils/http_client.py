"""HTTP client wrapper for Microsoft Graph."""

from __future__ import annotations

import json
from typing import Dict, Optional

import requests

from models.http_models import HttpResponse


class GraphHttpClient:
    """HTTP client for Microsoft Graph."""

    def __init__(self, session: requests.Session, access_token: str) -> None:
        """Initialize the HTTP client with a session and access token."""

        self._session = session
        self._access_token = access_token

    def get(self, url: str) -> HttpResponse:
        """Perform a GET request."""

        response = self._session.get(url, headers=self._build_headers())
        return self._to_http_response(response)

    def put(self, url: str, body: bytes, content_type: Optional[str]) -> HttpResponse:
        """Perform a PUT request with bytes payload."""

        headers = self._build_headers()
        if content_type:
            headers["Content-Type"] = content_type
        response = self._session.put(url, data=body, headers=headers)
        return self._to_http_response(response)

    def _build_headers(self) -> Dict[str, str]:
        """Build request headers."""

        return {"Authorization": f"Bearer {self._access_token}"}

    def _to_http_response(self, response: requests.Response) -> HttpResponse:
        """Convert a requests response to HttpResponse."""

        content_type = response.headers.get("Content-Type")
        return HttpResponse(
            status_code=response.status_code,
            body_text=response.text,
            body_bytes=response.content,
            content_type=content_type,
        )

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps({"client": "GraphHttpClient"}, ensure_ascii=True)
