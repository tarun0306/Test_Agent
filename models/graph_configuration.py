"""Graph configuration models."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass(frozen=True)
class GraphConfigurationInput:
    """Input values for building a Graph configuration.

    This is used to combine CLI and environment inputs.
    """

    tenant_id: Optional[str]
    client_id: Optional[str]
    client_secret: Optional[str]
    redirect_uri: Optional[str]
    scopes: Optional[List[str]]

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps(self.__dict__, ensure_ascii=True)


@dataclass(frozen=True)
class GraphConfiguration:
    """Resolved Microsoft Graph configuration.

    Config: Uses the following environment variables via loader class
    when inputs are missing: GRAPH_TENANT_ID, GRAPH_CLIENT_ID,
    GRAPH_CLIENT_SECRET, GRAPH_REDIRECT_URI, GRAPH_SCOPES.
    """

    tenant_id: str
    client_id: str
    client_secret: str
    redirect_uri: str
    scopes: List[str] = field(default_factory=list)

    def get_authority_url(self) -> str:
        """Return the authority URL for the tenant."""

        return f"https://login.microsoftonline.com/{self.tenant_id}"

    def get_scopes(self) -> List[str]:
        """Return a non-empty scopes list."""

        return self.scopes if self.scopes else ["Files.ReadWrite.All", "offline_access"]

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps(
            {
                "tenant_id": self.tenant_id,
                "client_id": self.client_id,
                "client_secret": "***",
                "redirect_uri": self.redirect_uri,
                "scopes": self.scopes,
            },
            ensure_ascii=True,
        )
