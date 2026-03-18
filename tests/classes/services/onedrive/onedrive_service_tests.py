"""Tests for OneDriveService."""

import json
import os
import tempfile

import pytest

from classes.services.onedrive.onedrive_service import OneDriveService
from models.http_models import HttpResponse
from models.onedrive_models import UploadRequest, DownloadRequest


class FakeHttpClient:
    """Fake HTTP client for OneDriveService."""

    def __init__(self, body_text: str, body_bytes: bytes) -> None:
        self._body_text = body_text
        self._body_bytes = body_bytes

    def get(self, url: str) -> HttpResponse:
        return HttpResponse(200, self._body_text, self._body_bytes, "application/json")

    def put(self, url: str, body: bytes, content_type: str) -> HttpResponse:
        return HttpResponse(200, self._body_text, self._body_bytes, "application/json")


class TestOneDriveService:
    """OneDriveService tests."""

    @pytest.mark.timeout(0.5)
    def test_list_children(self) -> None:
        """Ensure list children maps items."""

        body = json.dumps({"value": [{"id": "1", "name": "File", "size": 1}]})
        service = OneDriveService(FakeHttpClient(body, b""))
        response = service.list_children("/")
        assert len(response.items) == 1

    @pytest.mark.timeout(0.5)
    def test_upload_small_file(self) -> None:
        """Ensure upload maps item."""

        body = json.dumps({"id": "1", "name": "File", "size": 1})
        service = OneDriveService(FakeHttpClient(body, b""))
        response = service.upload_small_file(UploadRequest("/", "file.txt", b"data"))
        assert response.item_id == "1"

    @pytest.mark.timeout(0.5)
    def test_download_file(self) -> None:
        """Ensure download writes bytes to disk."""

        body = json.dumps({"id": "1"})
        service = OneDriveService(FakeHttpClient(body, b"content"))
        with tempfile.TemporaryDirectory() as temp_dir:
            target_path = os.path.join(temp_dir, "file.bin")
            result = service.download_file(DownloadRequest("item", target_path))
            assert result.bytes_written == len(b"content")
