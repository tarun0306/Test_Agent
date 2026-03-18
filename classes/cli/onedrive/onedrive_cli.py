"""OneDrive CLI entry point."""

from __future__ import annotations

import argparse
import json
import os
from typing import List, Optional

from classes.services.onedrive.graph_authorization_service import GraphAuthorizationService
from classes.services.onedrive.graph_configuration_service import GraphConfigurationService
from classes.services.onedrive.msal_client_factory import MsalClientFactory
from classes.services.onedrive.onedrive_service import OneDriveService
from classes.services.onedrive.token_storage_service import TokenStorageService
from classes.utils.http_client import GraphHttpClient
from classes.utils.http_session_factory import HttpSessionFactory
from models.graph_configuration import GraphConfigurationInput
from models.onedrive_models import UploadRequest, DownloadRequest
from models.token_request import TokenRequest


class OneDriveCommandLineInterface:
    """Command line interface for OneDrive Graph operations."""

    def __init__(self) -> None:
        """Initialize CLI dependencies."""

        self._configuration_service = GraphConfigurationService()
        self._token_storage = TokenStorageService()
        self._session_factory = HttpSessionFactory()

    def run(self, arguments: Optional[List[str]] = None) -> int:
        """Run the CLI command dispatcher."""

        parser = self._build_parser()
        parsed = parser.parse_args(arguments)
        command = parsed.command
        if command == "authorize":
            return self._handle_authorize(parsed)
        if command == "exchange":
            return self._handle_exchange(parsed)
        if command == "list":
            return self._handle_list(parsed)
        if command == "upload":
            return self._handle_upload(parsed)
        if command == "download":
            return self._handle_download(parsed)
        parser.print_help()
        return 1

    def _build_parser(self) -> argparse.ArgumentParser:
        """Build the CLI argument parser."""

        parser = argparse.ArgumentParser(prog="onedrive-cli", description="OneDrive CLI")
        parser.prefix_chars = "-/"
        subparsers = parser.add_subparsers(dest="command")
        self._add_auth_parser(subparsers)
        self._add_exchange_parser(subparsers)
        self._add_list_parser(subparsers)
        self._add_upload_parser(subparsers)
        self._add_download_parser(subparsers)
        return parser

    def _add_auth_parser(self, subparsers: argparse._SubParsersAction) -> None:
        """Add authorization URL command."""

        parser = subparsers.add_parser("authorize", help="Get authorization URL")
        self._add_configuration_arguments(parser)
        parser.add_argument("--state", "-s", "/s", dest="state")

    def _add_exchange_parser(self, subparsers: argparse._SubParsersAction) -> None:
        """Add authorization code exchange command."""

        parser = subparsers.add_parser("exchange", help="Exchange code for token")
        self._add_configuration_arguments(parser)
        parser.add_argument("--code", "-c", "/c", required=True, dest="code")
        parser.add_argument("--token-file", "-f", "/f", dest="token_file", default=".graph-token.json")

    def _add_list_parser(self, subparsers: argparse._SubParsersAction) -> None:
        """Add list children command."""

        parser = subparsers.add_parser("list", help="List drive items")
        parser.add_argument("--path", "-p", "/p", required=True, dest="path")
        parser.add_argument("--token-file", "-f", "/f", dest="token_file", default=".graph-token.json")

    def _add_upload_parser(self, subparsers: argparse._SubParsersAction) -> None:
        """Add upload command."""

        parser = subparsers.add_parser("upload", help="Upload file")
        parser.add_argument("--path", "-p", "/p", required=True, dest="path")
        parser.add_argument("--file", "-f", "/f", required=True, dest="file")
        parser.add_argument("--token-file", "-t", "/t", dest="token_file", default=".graph-token.json")

    def _add_download_parser(self, subparsers: argparse._SubParsersAction) -> None:
        """Add download command."""

        parser = subparsers.add_parser("download", help="Download file")
        parser.add_argument("--item-id", "-i", "/i", required=True, dest="item_id")
        parser.add_argument("--target", "-t", "/t", required=True, dest="target")
        parser.add_argument("--token-file", "-f", "/f", dest="token_file", default=".graph-token.json")

    def _add_configuration_arguments(self, parser: argparse.ArgumentParser) -> None:
        """Add Graph configuration arguments."""

        parser.add_argument("--tenant-id", "-t", "/t", dest="tenant_id")
        parser.add_argument("--client-id", "-i", "/i", dest="client_id")
        parser.add_argument("--client-secret", "-s", "/s", dest="client_secret")
        parser.add_argument("--redirect-uri", "-r", "/r", dest="redirect_uri")
        parser.add_argument("--scopes", "-c", "/c", dest="scopes")

    def _handle_authorize(self, parsed: argparse.Namespace) -> int:
        """Handle authorization URL command."""

        configuration = self._build_configuration(parsed)
        service = GraphAuthorizationService(configuration, MsalClientFactory())
        url = service.get_authorization_url(parsed.state)
        print(url)
        return 0

    def _handle_exchange(self, parsed: argparse.Namespace) -> int:
        """Handle authorization code exchange."""

        configuration = self._build_configuration(parsed)
        service = GraphAuthorizationService(configuration, MsalClientFactory())
        token = service.exchange_authorization_code(TokenRequest(authorization_code=parsed.code))
        self._token_storage.save_token(token, parsed.token_file)
        print(str(token))
        return 0

    def _handle_list(self, parsed: argparse.Namespace) -> int:
        """Handle list operation."""

        token = self._token_storage.load_token(parsed.token_file)
        client = self._build_graph_client(token.access_token)
        service = OneDriveService(client)
        response = service.list_children(parsed.path)
        print(str(response))
        return 0

    def _handle_upload(self, parsed: argparse.Namespace) -> int:
        """Handle upload operation."""

        token = self._token_storage.load_token(parsed.token_file)
        client = self._build_graph_client(token.access_token)
        service = OneDriveService(client)
        with open(parsed.file, "rb") as file_handle:
            content_bytes = file_handle.read()
        file_name = os.path.basename(parsed.file)
        response = service.upload_small_file(
            UploadRequest(parent_path=parsed.path, file_name=file_name, content_bytes=content_bytes)
        )
        print(str(response))
        return 0

    def _handle_download(self, parsed: argparse.Namespace) -> int:
        """Handle download operation."""

        token = self._token_storage.load_token(parsed.token_file)
        client = self._build_graph_client(token.access_token)
        service = OneDriveService(client)
        response = service.download_file(DownloadRequest(item_id=parsed.item_id, target_path=parsed.target))
        print(str(response))
        return 0

    def _build_graph_client(self, access_token: str) -> GraphHttpClient:
        """Build the Graph HTTP client."""

        session = self._session_factory.create_session()
        return GraphHttpClient(session=session, access_token=access_token)

    def _build_configuration(self, parsed: argparse.Namespace):
        """Build configuration from CLI inputs."""

        scopes = self._parse_scopes(parsed.scopes)
        configuration_input = GraphConfigurationInput(
            tenant_id=parsed.tenant_id,
            client_id=parsed.client_id,
            client_secret=parsed.client_secret,
            redirect_uri=parsed.redirect_uri,
            scopes=scopes,
        )
        return self._configuration_service.build_configuration(configuration_input)

    def _parse_scopes(self, scopes: Optional[str]) -> Optional[List[str]]:
        """Parse scopes from string input."""

        if not scopes:
            return None
        return [scope.strip() for scope in scopes.split(" ") if scope.strip()]

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps({"cli": "OneDriveCommandLineInterface"}, ensure_ascii=True)


class OneDriveCommandLineEntryPoint:
    """Entry point wrapper for CLI execution."""

    def run(self, arguments: Optional[List[str]] = None) -> int:
        """Run the CLI and return an exit status."""

        return OneDriveCommandLineInterface().run(arguments)

    def __str__(self) -> str:
        """Return JSON string representation."""

        return json.dumps({"cli": "OneDriveCommandLineEntryPoint"}, ensure_ascii=True)


if __name__ == "__main__":
    raise SystemExit(OneDriveCommandLineEntryPoint().run())
