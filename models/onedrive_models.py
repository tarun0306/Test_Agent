"""OneDrive data models."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import List, Optional


@dataclass(frozen=True)
class OneDriveItem:
    """Represents a OneDrive file or folder."""

    item_id: str
    name: str
    size: int
    web_url: Optional[str]
    folder_child_count: Optional[int]
    file_mime_type: Optional[str]

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps(self.__dict__, ensure_ascii=True)


@dataclass(frozen=True)
class ItemListResponse:
    """List response for OneDrive items."""

    items: List[OneDriveItem]

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps({"items": [item.__dict__ for item in self.items]}, ensure_ascii=True)


@dataclass(frozen=True)
class UploadRequest:
    """Small file upload request."""

    parent_path: str
    file_name: str
    content_bytes: bytes

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps(
            {"parent_path": self.parent_path, "file_name": self.file_name, "content_bytes": "<bytes>"},
            ensure_ascii=True,
        )


@dataclass(frozen=True)
class DownloadRequest:
    """Download request for a OneDrive item."""

    item_id: str
    target_path: str

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps(self.__dict__, ensure_ascii=True)
