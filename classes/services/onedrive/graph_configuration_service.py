"""Graph configuration service."""

from __future__ import annotations

import json
import os
from typing import List, Optional

from models.graph_configuration import GraphConfiguration, GraphConfigurationInput


class GraphConfigurationService:
    """Builds a Graph configuration from inputs and environment.

    Config: Uses GRAPH_TENANT_ID, GRAPH_CLIENT_ID, GRAPH_CLIENT_SECRET,
    GRAPH_REDIRECT_URI, GRAPH_SCOPES.
    """

    def build_configuration(self, configuration_input: GraphConfigurationInput) -> GraphConfiguration:
        """Build a configuration by merging inputs with environment."""

        tenant_id = configuration_input.tenant_id or self._get_env_value("GRAPH_TENANT_ID")
        client_id = configuration_input.client_id or self._get_env_value("GRAPH_CLIENT_ID")
        client_secret = configuration_input.client_secret or self._get_env_value("GRAPH_CLIENT_SECRET")
        redirect_uri = configuration_input.redirect_uri or self._get_env_value("GRAPH_REDIRECT_URI")
        scopes = configuration_input.scopes or self._get_scopes_from_env()
        return GraphConfiguration(
            tenant_id=tenant_id,
            client_id=client_id,
            client_secret=client_secret,
            redirect_uri=redirect_uri,
            scopes=scopes,
        )

    def _get_env_value(self, key: str) -> str:
        """Return a required environment value or raise ValueError."""

        value = os.environ.get(key)
        if not value:
            raise ValueError(f"Missing required environment variable: {key}")
        return value

    def _get_scopes_from_env(self) -> List[str]:
        """Return scopes parsed from GRAPH_SCOPES env variable."""

        scopes_value = os.environ.get("GRAPH_SCOPES")
        if not scopes_value:
            return ["Files.ReadWrite.All", "offline_access"]
        return [scope.strip() for scope in scopes_value.split(" ") if scope.strip()]

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps({"service": "GraphConfigurationService"}, ensure_ascii=True)
