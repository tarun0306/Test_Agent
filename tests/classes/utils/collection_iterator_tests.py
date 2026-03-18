"""Tests for collection iterator."""

import pytest

from classes.utils.collection_iterator import ListIterator


class TestListIterator:
    """ListIterator tests."""

    @pytest.mark.timeout(0.5)
    def test_iteration(self) -> None:
        """Ensure iterator yields items."""

        iterator = ListIterator(["a", "b"])
        assert next(iterator) == "a"
        assert next(iterator) == "b"

    @pytest.mark.timeout(0.5)
    def test_str(self) -> None:
        """Ensure JSON string serialization."""

        iterator = ListIterator(["a"])
        assert "size" in str(iterator)
