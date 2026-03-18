"""Tests for TokenStorageService."""

import os
import tempfile

import pytest

from classes.services.onedrive.token_storage_service import TokenStorageService
from models.token_models import TokenResponse


class TestTokenStorageService:
    """TokenStorageService tests."""

    @pytest.mark.timeout(0.5)
    def test_save_and_load(self) -> None:
        """Ensure tokens can be saved and loaded."""

        service = TokenStorageService()
        token = TokenResponse("token", "Bearer", 10, None, None)
        with tempfile.TemporaryDirectory() as temp_dir:
            token_path = os.path.join(temp_dir, "token.json")
            service.save_token(token, token_path)
            stored = service.load_token(token_path)
            assert stored.access_token == "token"
