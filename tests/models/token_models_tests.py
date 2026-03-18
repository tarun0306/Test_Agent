"""Tests for token models."""

import pytest

from models.token_models import TokenResponse


class TestTokenResponse:
    """TokenResponse tests."""

    @pytest.mark.timeout(0.5)
    def test_from_msal_result(self) -> None:
        """Ensure MSAL result mapping works."""

        token = TokenResponse.from_msal_result(
            {"access_token": "token", "token_type": "Bearer", "expires_in": 3600}
        )
        assert token.access_token == "token"

    @pytest.mark.timeout(0.5)
    def test_str(self) -> None:
        """Ensure JSON string is returned."""

        token = TokenResponse("token", "Bearer", 10, None, None)
        assert "access_token" in str(token)
