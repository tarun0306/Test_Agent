"""Tests for OneDrive models."""

import pytest

from models.onedrive_models import DownloadRequest, ItemListResponse, OneDriveItem, UploadRequest


class TestOneDriveModels:
    """OneDrive model tests."""

    @pytest.mark.timeout(0.5)
    def test_item_str(self) -> None:
        """Ensure item JSON serialization."""

        item = OneDriveItem("id", "name", 1, None, None, None)
        assert "name" in str(item)

    @pytest.mark.timeout(0.5)
    def test_list_response_str(self) -> None:
        """Ensure list response JSON serialization."""

        response = ItemListResponse(items=[OneDriveItem("id", "name", 1, None, None, None)])
        assert "items" in str(response)

    @pytest.mark.timeout(0.5)
    def test_upload_request_str(self) -> None:
        """Ensure upload request JSON serialization."""

        request = UploadRequest("/", "file.txt", b"data")
        assert "file_name" in str(request)

    @pytest.mark.timeout(0.5)
    def test_download_request_str(self) -> None:
        """Ensure download request JSON serialization."""

        request = DownloadRequest("id", "/tmp/file")
        assert "item_id" in str(request)
