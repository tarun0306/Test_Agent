"""Authorization service for Microsoft Graph."""

from __future__ import annotations

import json
from typing import Optional

from models.graph_configuration import GraphConfiguration
from models.token_models import TokenResponse
from models.token_request import TokenRequest

from classes.services.onedrive.msal_client_factory import MsalClientFactory


class GraphAuthorizationService:
    """Handles Graph authorization flows."""

    def __init__(self, configuration: GraphConfiguration, client_factory: MsalClientFactory) -> None:
        """Initialize with configuration and MSAL factory."""

        self._configuration = configuration
        self._client_factory = client_factory

    def get_authorization_url(self, state_value: Optional[str]) -> str:
        """Return authorization URL for user consent."""

        client = self._client_factory.create_confidential_client(self._configuration)
        return client.get_authorization_request_url(
            scopes=self._configuration.get_scopes(),
            state=state_value,
            redirect_uri=self._configuration.redirect_uri,
        )

    def exchange_authorization_code(self, request: TokenRequest) -> TokenResponse:
        """Exchange an authorization code for an access token."""

        client = self._client_factory.create_confidential_client(self._configuration)
        result = client.acquire_token_by_authorization_code(
            request.authorization_code,
            scopes=self._configuration.get_scopes(),
            redirect_uri=self._configuration.redirect_uri,
        )
        return TokenResponse.from_msal_result(result)

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps({"service": "GraphAuthorizationService"}, ensure_ascii=True)
