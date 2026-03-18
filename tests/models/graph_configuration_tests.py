"""Tests for graph configuration models."""

import pytest

from models.graph_configuration import GraphConfiguration, GraphConfigurationInput


class TestGraphConfiguration:
    """GraphConfiguration tests."""

    @pytest.mark.timeout(0.5)
    def test_get_authority_url(self) -> None:
        """Ensure authority URL is built correctly."""

        configuration = GraphConfiguration(
            tenant_id="tenant",
            client_id="client",
            client_secret="secret",
            redirect_uri="http://localhost",
            scopes=["Files.ReadWrite.All"],
        )
        assert configuration.get_authority_url().endswith("/tenant")

    @pytest.mark.timeout(0.5)
    def test_get_scopes_default(self) -> None:
        """Ensure default scopes are returned when empty."""

        configuration = GraphConfiguration(
            tenant_id="tenant",
            client_id="client",
            client_secret="secret",
            redirect_uri="http://localhost",
            scopes=[],
        )
        assert "Files.ReadWrite.All" in configuration.get_scopes()

    @pytest.mark.timeout(0.5)
    def test_graph_configuration_input_str(self) -> None:
        """Ensure GraphConfigurationInput serializes to JSON string."""

        input_model = GraphConfigurationInput(None, None, None, None, None)
        assert "tenant_id" in str(input_model)
