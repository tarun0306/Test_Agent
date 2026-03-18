"""Tests for DocGenerator."""

import os
import tempfile

import pytest

from classes.utils.doc_generator import DocGenerator


class TestDocGenerator:
    """DocGenerator tests."""

    @pytest.mark.timeout(0.5)
    def test_generate_creates_docs(self) -> None:
        """Ensure docs are generated."""

        with tempfile.TemporaryDirectory() as temp_dir:
            classes_dir = os.path.join(temp_dir, "classes")
            os.makedirs(classes_dir, exist_ok=True)
            with open(os.path.join(classes_dir, "sample.py"), "w", encoding="utf-8") as file_handle:
                file_handle.write("class Sample: pass")
            generator = DocGenerator(temp_dir)
            generator.generate()
            docs_readme = os.path.join(temp_dir, "docs", "classes", "README.md")
            assert os.path.exists(docs_readme)
