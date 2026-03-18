"""Iterator utilities."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Generic, Iterator, List, TypeVar


ItemType = TypeVar("ItemType")


@dataclass
class ListIterator(Generic[ItemType]):
    """Iterator for list-based collections."""

    items: List[ItemType]
    index: int = 0

    def __iter__(self) -> Iterator[ItemType]:
        """Return iterator instance."""

        return self

    def __next__(self) -> ItemType:
        """Return next item or raise StopIteration."""

        if self.index >= len(self.items):
            raise StopIteration
        item = self.items[self.index]
        self.index += 1
        return item

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps({"size": len(self.items), "index": self.index}, ensure_ascii=True)
