"""Tests for HTTP session factory."""

import pytest
import requests

from classes.utils.http_session_factory import HttpSessionFactory


class TestHttpSessionFactory:
    """HttpSessionFactory tests."""

    @pytest.mark.timeout(0.5)
    def test_create_session(self) -> None:
        """Ensure a requests session is created."""

        factory = HttpSessionFactory()
        session = factory.create_session()
        assert isinstance(session, requests.Session)
