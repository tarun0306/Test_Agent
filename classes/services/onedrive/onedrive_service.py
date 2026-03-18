"""OneDrive service for Graph operations."""

from __future__ import annotations

import json
import os
from typing import List, Optional

from classes.utils.collection_iterator import ListIterator
from classes.utils.http_client import GraphHttpClient
from models.download_result import DownloadResult
from models.onedrive_models import ItemListResponse, OneDriveItem, UploadRequest, DownloadRequest


class OneDriveService:
    """Provides OneDrive read/write operations."""

    def __init__(self, http_client: GraphHttpClient) -> None:
        """Initialize with an HTTP client."""

        self._http_client = http_client

    def list_children(self, drive_path: str) -> ItemListResponse:
        """List child items for a given drive path."""

        url = f"https://graph.microsoft.com/v1.0/me/drive/root:{drive_path}:/children"
        response = self._http_client.get(url)
        response_json = json.loads(response.body_text)
        items = self._map_items(response_json.get("value", []))
        return ItemListResponse(items=items)

    def upload_small_file(self, request: UploadRequest) -> OneDriveItem:
        """Upload a small file (<4MB) to a drive path."""

        target_path = f"{request.parent_path}/{request.file_name}".replace("//", "/")
        url = f"https://graph.microsoft.com/v1.0/me/drive/root:{target_path}:/content"
        response = self._http_client.put(url, request.content_bytes, "application/octet-stream")
        response_json = json.loads(response.body_text)
        return self._map_item(response_json)

    def download_file(self, request: DownloadRequest) -> DownloadResult:
        """Download a file by item ID to the target path."""

        url = f"https://graph.microsoft.com/v1.0/me/drive/items/{request.item_id}/content"
        response = self._http_client.get(url)
        os.makedirs(os.path.dirname(request.target_path), exist_ok=True)
        with open(request.target_path, "wb") as file_handle:
            file_handle.write(response.body_bytes)
        return DownloadResult(target_path=request.target_path, bytes_written=len(response.body_bytes))

    def _map_items(self, raw_items: List[object]) -> List[OneDriveItem]:
        """Map response items to OneDrive models."""

        iterator = ListIterator(raw_items)
        items: List[OneDriveItem] = []
        for raw_item in iterator:
            items.append(self._map_item(raw_item))
        return items

    def _map_item(self, raw_item: object) -> OneDriveItem:
        """Map a single item dictionary to model."""

        item_dict = raw_item if isinstance(raw_item, dict) else {}
        folder_data = item_dict.get("folder") if isinstance(item_dict.get("folder"), dict) else None
        file_data = item_dict.get("file") if isinstance(item_dict.get("file"), dict) else None
        return OneDriveItem(
            item_id=str(item_dict.get("id", "")),
            name=str(item_dict.get("name", "")),
            size=int(item_dict.get("size", 0)),
            web_url=str(item_dict.get("webUrl", "")) if item_dict.get("webUrl") else None,
            folder_child_count=int(folder_data.get("childCount", 0)) if folder_data else None,
            file_mime_type=str(file_data.get("mimeType", "")) if file_data else None,
        )

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps({"service": "OneDriveService"}, ensure_ascii=True)
