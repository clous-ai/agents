from __future__ import annotations

import base64
import hashlib
import os
import secrets
import urllib.parse
from typing import Any, Mapping

from .client import ClousClient


def build_pkce_pair() -> tuple[str, str]:
    verifier = base64.urlsafe_b64encode(secrets.token_bytes(32)).decode("ascii").rstrip("=")
    digest = hashlib.sha256(verifier.encode("ascii")).digest()
    challenge = base64.urlsafe_b64encode(digest).decode("ascii").rstrip("=")
    return verifier, challenge


class OAuthClient:
    """OAuth 2.1 / OIDC helper for Clous clients."""

    def __init__(self, *, origin: str | None = None, timeout: float = 30) -> None:
        self.origin = (origin or os.getenv("CLOUS_API_ORIGIN") or "https://api.clous.app").rstrip("/")
        self.http = ClousClient(base_url=self.origin, timeout=timeout)

    def openid_configuration(self) -> Any:
        return self.http.request(
            "GET",
            "/.well-known/openid-configuration",
            auth_required=False,
        )

    def protected_resource(self) -> Any:
        return self.http.request(
            "GET",
            "/.well-known/oauth-protected-resource",
            auth_required=False,
        )

    def authorization_url(
        self,
        *,
        client_id: str,
        redirect_uri: str,
        scope: str,
        state: str,
        code_challenge: str,
    ) -> str:
        query = urllib.parse.urlencode(
            {
                "response_type": "code",
                "client_id": client_id,
                "redirect_uri": redirect_uri,
                "scope": scope,
                "state": state,
                "code_challenge": code_challenge,
                "code_challenge_method": "S256",
            }
        )
        return f"{self.origin}/oauth/authorize/?{query}"

    def exchange_code(
        self,
        *,
        client_id: str,
        code: str,
        redirect_uri: str,
        code_verifier: str,
    ) -> Any:
        return self._form(
            "/oauth/token/",
            {
                "grant_type": "authorization_code",
                "client_id": client_id,
                "code": code,
                "redirect_uri": redirect_uri,
                "code_verifier": code_verifier,
            },
        )

    def refresh_token(self, *, client_id: str, refresh_token: str) -> Any:
        return self._form(
            "/oauth/token/",
            {
                "grant_type": "refresh_token",
                "client_id": client_id,
                "refresh_token": refresh_token,
            },
        )

    def _form(self, path: str, data: Mapping[str, str]) -> Any:
        import json
        import urllib.error
        import urllib.request

        body = urllib.parse.urlencode(data).encode("utf-8")
        req = urllib.request.Request(
            f"{self.origin}{path}",
            data=body,
            headers={
                "Accept": "application/json",
                "Content-Type": "application/x-www-form-urlencoded",
                "User-Agent": "clous-sdk-python/0.1.0",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.http.timeout) as resp:
            raw = resp.read()
        return json.loads(raw.decode("utf-8")) if raw else None
