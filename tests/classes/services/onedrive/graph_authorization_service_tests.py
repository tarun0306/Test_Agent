"""Tests for GraphAuthorizationService."""

import pytest

from classes.services.onedrive.graph_authorization_service import GraphAuthorizationService
from classes.services.onedrive.msal_client_factory import MsalClientFactory
from models.graph_configuration import GraphConfiguration
from models.token_request import TokenRequest


class FakeClient:
    """Fake MSAL client."""

    def get_authorization_request_url(self, scopes, state, redirect_uri):
        return "https://login.example.com"

    def acquire_token_by_authorization_code(self, code, scopes, redirect_uri):
        return {"access_token": "token", "token_type": "Bearer", "expires_in": 3600}


class FakeFactory(MsalClientFactory):
    """Fake factory for MSAL client."""

    def create_confidential_client(self, configuration: GraphConfiguration):
        return FakeClient()


class TestGraphAuthorizationService:
    """GraphAuthorizationService tests."""

    @pytest.mark.timeout(0.5)
    def test_get_authorization_url(self) -> None:
        """Ensure authorization URL is returned."""

        configuration = GraphConfiguration("tenant", "client", "secret", "http://localhost", ["scope"])
        service = GraphAuthorizationService(configuration, FakeFactory())
        assert service.get_authorization_url(None).startswith("https://")

    @pytest.mark.timeout(0.5)
    def test_exchange_authorization_code(self) -> None:
        """Ensure token is returned for auth code."""

        configuration = GraphConfiguration("tenant", "client", "secret", "http://localhost", ["scope"])
        service = GraphAuthorizationService(configuration, FakeFactory())
        token = service.exchange_authorization_code(TokenRequest("code"))
        assert token.access_token == "token"
