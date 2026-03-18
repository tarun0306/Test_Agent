"""HTTP session factory."""

from __future__ import annotations

import json
import requests


class HttpSessionFactory:
    """Factory for HTTP sessions."""

    def create_session(self) -> requests.Session:
        """Create and return a new requests session."""

        return requests.Session()

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps({"factory": "HttpSessionFactory"}, ensure_ascii=True)
