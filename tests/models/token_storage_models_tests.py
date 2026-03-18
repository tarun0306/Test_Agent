"""Tests for token storage models."""

import pytest

from models.token_storage_models import StoredToken


class TestStoredToken:
    """StoredToken tests."""

    @pytest.mark.timeout(0.5)
    def test_str(self) -> None:
        """Ensure JSON string serialization."""

        token = StoredToken("token", "Bearer", 10, None, None)
        assert "access_token" in str(token)
