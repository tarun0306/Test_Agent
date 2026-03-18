"""Tests for GraphConfigurationService."""

import os

import pytest

from classes.services.onedrive.graph_configuration_service import GraphConfigurationService
from models.graph_configuration import GraphConfigurationInput


class TestGraphConfigurationService:
    """GraphConfigurationService tests."""

    @pytest.mark.timeout(0.5)
    def test_build_configuration_from_env(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Ensure configuration values are read from environment."""

        monkeypatch.setenv("GRAPH_TENANT_ID", "tenant")
        monkeypatch.setenv("GRAPH_CLIENT_ID", "client")
        monkeypatch.setenv("GRAPH_CLIENT_SECRET", "secret")
        monkeypatch.setenv("GRAPH_REDIRECT_URI", "http://localhost")
        monkeypatch.setenv("GRAPH_SCOPES", "Files.ReadWrite.All")
        service = GraphConfigurationService()
        configuration = service.build_configuration(GraphConfigurationInput(None, None, None, None, None))
        assert configuration.tenant_id == "tenant"
