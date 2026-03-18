"""MSAL client factory."""

from __future__ import annotations

import json
from typing import List

import msal

from models.graph_configuration import GraphConfiguration


class MsalClientFactory:
    """Factory for MSAL clients."""

    def create_confidential_client(self, configuration: GraphConfiguration) -> msal.ConfidentialClientApplication:
        """Create a confidential client for auth code flow."""

        return msal.ConfidentialClientApplication(
            client_id=configuration.client_id,
            client_credential=configuration.client_secret,
            authority=configuration.get_authority_url(),
        )

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps({"factory": "MsalClientFactory"}, ensure_ascii=True)
