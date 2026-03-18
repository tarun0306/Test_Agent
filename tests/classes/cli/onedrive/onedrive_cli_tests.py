"""Tests for OneDrive CLI."""

import pytest

from classes.cli.onedrive.onedrive_cli import OneDriveCommandLineInterface


class TestOneDriveCommandLineInterface:
    """OneDriveCommandLineInterface tests."""

    @pytest.mark.timeout(0.5)
    def test_parse_scopes_none(self) -> None:
        """Ensure no scopes returns None."""

        cli = OneDriveCommandLineInterface()
        assert cli._parse_scopes(None) is None

    @pytest.mark.timeout(0.5)
    def test_parse_scopes_values(self) -> None:
        """Ensure scopes are parsed correctly."""

        cli = OneDriveCommandLineInterface()
        parsed = cli._parse_scopes("Files.ReadWrite.All offline_access")
        assert parsed == ["Files.ReadWrite.All", "offline_access"]

    @pytest.mark.timeout(0.5)
    def test_run_unknown_command(self) -> None:
        """Ensure unknown commands return error status."""

        cli = OneDriveCommandLineInterface()
        status = cli.run(["unknown"])
        assert status == 1
