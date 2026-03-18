"""Doc generator CLI entry."""

from __future__ import annotations

import json
import sys
from typing import List, Optional

from classes.utils.doc_generator import DocGenerator


class DocGeneratorCommandLineInterface:
    """Command line interface for documentation generation."""

    def run(self, arguments: Optional[List[str]] = None) -> int:
        """Run documentation generation from CLI arguments."""

        argument_list = arguments if arguments is not None else sys.argv[1:]
        root_path = argument_list[0] if argument_list else "."
        DocGenerator(root_path).generate()
        return 0

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps({"cli": "DocGeneratorCommandLineInterface"}, ensure_ascii=True)


if __name__ == "__main__":
    raise SystemExit(DocGeneratorCommandLineInterface().run())
