"""HTTP response models."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class HttpResponse:
    """HTTP response data model."""

    status_code: int
    body_text: str
    body_bytes: bytes
    content_type: Optional[str]

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps(
            {
                "status_code": self.status_code,
                "body_text": self.body_text,
                "content_type": self.content_type,
            },
            ensure_ascii=True,
        )
