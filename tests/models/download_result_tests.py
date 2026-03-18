"""Tests for download result model."""

import pytest

from models.download_result import DownloadResult


class TestDownloadResult:
    """DownloadResult tests."""

    @pytest.mark.timeout(0.5)
    def test_str(self) -> None:
        """Ensure JSON string serialization."""

        result = DownloadResult("/tmp/file", 10)
        assert "bytes_written" in str(result)
