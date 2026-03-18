"""Tests for AIContextLoader."""

import os
import tempfile

import pytest

from classes.utils.ai_context_loader import AIContextLoader


class TestAIContextLoader:
    """AIContextLoader tests."""

    @pytest.mark.timeout(0.5)
    def test_load_context(self) -> None:
        """Ensure context file can be loaded."""

        with tempfile.TemporaryDirectory() as temp_dir:
            context_dir = os.path.join(temp_dir, "docs", "context")
            os.makedirs(context_dir, exist_ok=True)
            context_path = os.path.join(context_dir, "sample.md")
            with open(context_path, "w", encoding="utf-8") as file_handle:
                file_handle.write("# ROLE\nSample")
            loader = AIContextLoader(temp_dir)
            content = loader.load_context("sample.md")
            assert "ROLE" in content

    @pytest.mark.timeout(0.5)
    def test_replace_headers(self) -> None:
        """Ensure headers are replaced."""

        loader = AIContextLoader("/tmp")
        updated = loader.replace_headers("# ROLE", {"# ROLE": "# OUTPUT"})
        assert "OUTPUT" in updated
