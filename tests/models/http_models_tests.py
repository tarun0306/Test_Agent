"""Tests for HTTP models."""

import pytest

from models.http_models import HttpResponse


class TestHttpResponse:
    """HttpResponse tests."""

    @pytest.mark.timeout(0.5)
    def test_str(self) -> None:
        """Ensure JSON string serialization."""

        response = HttpResponse(200, "ok", b"ok", "text/plain")
        assert "status_code" in str(response)
