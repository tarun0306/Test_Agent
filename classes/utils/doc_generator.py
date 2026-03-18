"""Documentation generator."""

from __future__ import annotations

import json
import os
from typing import List, Optional

from classes.utils.collection_iterator import ListIterator


class DocGenerator:
    """Generates documentation files under /docs."""

    def __init__(self, root_path: str) -> None:
        """Initialize the generator with the project root path."""

        self._root_path = root_path
        self._docs_path = os.path.join(root_path, "docs")

    def generate(self) -> None:
        """Generate docs for classes, models, and bin scripts."""

        targets = ["classes", "models", "bin"]
        self._ensure_docs_root()
        for target in ListIterator(targets):
            self._generate_for_target(os.path.join(self._root_path, target))
        self._generate_root_readme()
        self._generate_docs_readme()
        self._generate_activate_doc()

    def _generate_for_target(self, target_path: str) -> None:
        """Generate documentation for a target directory."""

        if not os.path.exists(target_path):
            return
        for root, directories, files in os.walk(target_path):
            self._generate_directory_docs(root, directories, files)

    def _generate_directory_docs(self, root: str, directories: List[str], files: List[str]) -> None:
        """Generate README and file docs for a directory."""

        relative_root = os.path.relpath(root, self._root_path)
        docs_directory = os.path.join(self._docs_path, relative_root)
        os.makedirs(docs_directory, exist_ok=True)
        self._generate_directory_readme(docs_directory, directories, files)
        for file_name in ListIterator(files):
            if file_name.endswith(".py") or "/bin/" in root:
                self._generate_file_doc(docs_directory, file_name, relative_root)

    def _generate_directory_readme(self, docs_directory: str, directories: List[str], files: List[str]) -> None:
        """Generate a README.md for the directory."""

        folder_title = os.path.basename(docs_directory) or "Documentation"
        parent_title = self._get_parent_title(docs_directory)
        parent_link = "../README.md"
        readme_path = os.path.join(docs_directory, "README.md")
        lines = [
            f"# {folder_title} Documentation",
            "",
            "Purpose: Generated documentation index for this folder.",
            "",
            "Usage: Browse files and subfolders listed below.",
            "",
            "Index:",
        ]
        for directory_name in ListIterator(sorted(directories)):
            lines.append(f"- [{directory_name}](./{directory_name}/README.md)")
        for file_name in ListIterator(sorted(files)):
            if file_name.endswith(".py"):
                doc_name = file_name.replace(".py", ".md")
                lines.append(f"- [{doc_name}](./{doc_name})")
        content = self._wrap_with_navigation(
            current_title=f"{folder_title} Documentation",
            parent_title=parent_title,
            parent_link=parent_link,
            home_title="Project Documentation",
            home_link=self._get_home_link(docs_directory),
            previous_title="None",
            previous_link="#",
            next_title="None",
            next_link="#",
            lines=lines,
        )
        self._write_file(readme_path, content)

    def _generate_file_doc(self, docs_directory: str, file_name: str, relative_root: str) -> None:
        """Generate a documentation file for a source file."""

        title = file_name.replace(".py", "")
        doc_path = os.path.join(docs_directory, f"{title}.md")
        lines = [f"# {title}", "", f"Source: {relative_root}/{file_name}"]
        parent_title = self._get_parent_title(docs_directory)
        content = self._wrap_with_navigation(
            current_title=title,
            parent_title=parent_title,
            parent_link="README.md",
            home_title="Project Documentation",
            home_link=self._get_home_link(docs_directory),
            previous_title="None",
            previous_link="#",
            next_title="None",
            next_link="#",
            lines=lines,
        )
        self._write_file(doc_path, content)

    def _wrap_with_navigation(
        self,
        current_title: str,
        parent_title: str,
        parent_link: str,
        home_title: str,
        home_link: str,
        previous_title: str,
        previous_link: str,
        next_title: str,
        next_link: str,
        lines: List[str],
    ) -> str:
        """Wrap content with navigation tables."""

        navigation = [
            f"| [⬅️ {previous_title}]({previous_link}) | [⬆️ {parent_title}]({parent_link}) ᐧ [🏠 {home_title}]({home_link}) | [{next_title} ➡️]({next_link}) |",
            "| :--- | :---: | ---: |",
            "",
        ]
        bottom_navigation = [
            "",
            f"| [⬅️ {previous_title}]({previous_link}) | [⬆️ {parent_title}]({parent_link}) ᐧ [🏠 {home_title}]({home_link}) | [{next_title} ➡️]({next_link}) |",
            "| :--- | :---: | ---: |",
        ]
        return "\n".join(navigation + lines + bottom_navigation)

    def _ensure_docs_root(self) -> None:
        """Ensure docs root exists."""

        os.makedirs(self._docs_path, exist_ok=True)

    def _generate_docs_readme(self) -> None:
        """Generate docs/README.md."""

        readme_path = os.path.join(self._docs_path, "README.md")
        lines = [
            "# Project Documentation",
            "",
            "Purpose: Central documentation hub.",
            "",
            "Usage: Browse the sections below.",
            "",
            "Index:",
            "- [classes](./classes/README.md)",
            "- [models](./models/README.md)",
            "- [bin](./bin/README.md)",
            "- [activate](./activate.md)",
        ]
        content = self._wrap_with_navigation(
            current_title="Project Documentation",
            parent_title="Project Documentation",
            parent_link="README.md",
            home_title="Project Documentation",
            home_link="README.md",
            previous_title="None",
            previous_link="#",
            next_title="None",
            next_link="#",
            lines=lines,
        )
        self._write_file(readme_path, content)

    def _generate_root_readme(self) -> None:
        """Generate root README.md."""

        readme_path = os.path.join(self._root_path, "README.md")
        lines = [
            "# OneDrive Graph CLI",
            "",
            "Installation:",
            "- Create and activate a virtual environment.",
            "- Install dependencies from requirements.txt.",
            "",
            "Usage:",
            "- See [Project Documentation](docs/README.md).",
            "- [Activate](docs/activate.md) to set environment and completions.",
            "- [CLI Docs](docs/bin/onedrive-cli.md) for commands.",
            "- [Doc Generator](docs/bin/generate-docs.md) for documentation updates.",
        ]
        content = self._wrap_with_navigation(
            current_title="OneDrive Graph CLI",
            parent_title="Project Documentation",
            parent_link="docs/README.md",
            home_title="Project Documentation",
            home_link="docs/README.md",
            previous_title="None",
            previous_link="#",
            next_title="None",
            next_link="#",
            lines=lines,
        )
        self._write_file(readme_path, content)

    def _generate_activate_doc(self) -> None:
        """Generate docs/activate.md."""

        activate_path = os.path.join(self._docs_path, "activate.md")
        lines = [
            "# activate",
            "",
            "Purpose: Environment activation and shell integration.",
            "",
            "Config: Uses VENV_DIR to select a virtual environment if set.",
            "",
            "Usage:",
            "- source ./activate (macOS/Linux)",
            "- .\\activate.ps1 (PowerShell)",
            "- activate.bat (CMD)",
            "",
            "Completions:",
            "- See [Completions](bin/completions/README.md).",
        ]
        content = self._wrap_with_navigation(
            current_title="activate",
            parent_title="Project Documentation",
            parent_link="README.md",
            home_title="Project Documentation",
            home_link="README.md",
            previous_title="None",
            previous_link="#",
            next_title="None",
            next_link="#",
            lines=lines,
        )
        self._write_file(activate_path, content)

    def _get_parent_title(self, docs_directory: str) -> str:
        """Return parent folder documentation title."""

        relative_path = os.path.relpath(docs_directory, self._docs_path)
        parts = relative_path.split(os.sep)
        if len(parts) <= 1:
            return "Project Documentation"
        return f"{parts[-2]} Documentation"

    def _get_home_link(self, docs_directory: str) -> str:
        """Return relative link to docs root README."""

        relative_path = os.path.relpath(self._docs_path, docs_directory)
        return os.path.join(relative_path, "README.md").replace(os.sep, "/")

    def _write_file(self, file_path: str, content: str) -> None:
        """Write file content."""

        with open(file_path, "w", encoding="utf-8") as file_handle:
            file_handle.write(content)

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps({"utility": "DocGenerator"}, ensure_ascii=True)
