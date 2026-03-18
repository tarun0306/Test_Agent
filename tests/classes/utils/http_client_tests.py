"""Tests for Graph HTTP client."""

import pytest

from classes.utils.http_client import GraphHttpClient
from models.http_models import HttpResponse


class FakeResponse:
    """Fake response object for testing."""

    def __init__(self) -> None:
        self.status_code = 200
        self.text = "ok"
        self.content = b"ok"
        self.headers = {"Content-Type": "text/plain"}


class FakeSession:
    """Fake HTTP session."""

    def get(self, url: str, headers: dict) -> FakeResponse:
        return FakeResponse()

    def put(self, url: str, data: bytes, headers: dict) -> FakeResponse:
        return FakeResponse()


class TestGraphHttpClient:
    """GraphHttpClient tests."""

    @pytest.mark.timeout(0.5)
    def test_get(self) -> None:
        """Ensure GET returns HttpResponse."""

        client = GraphHttpClient(FakeSession(), "token")
        response = client.get("https://example.com")
        assert isinstance(response, HttpResponse)

    @pytest.mark.timeout(0.5)
    def test_put(self) -> None:
        """Ensure PUT returns HttpResponse."""

        client = GraphHttpClient(FakeSession(), "token")
        response = client.put("https://example.com", b"data", "text/plain")
        assert response.status_code == 200
