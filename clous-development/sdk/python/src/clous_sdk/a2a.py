from __future__ import annotations

import hashlib
import hmac
import json
import os
from typing import Any, Mapping

from .client import ClousClient


class A2AClient:
    """Client for Clous A2A endpoints."""

    def __init__(
        self,
        *,
        base_url: str | None = None,
        api_key: str | None = None,
        access_token: str | None = None,
        hmac_secret: str | None = None,
        timeout: float = 30,
    ) -> None:
        api_base = (base_url or os.getenv("CLOUS_API_ORIGIN") or "https://api.clous.app").rstrip("/")
        self.hmac_secret = hmac_secret or os.getenv("CLOUS_A2A_HMAC_SECRET")
        self.client = ClousClient(
            base_url=f"{api_base}/a2a",
            api_key=api_key,
            access_token=access_token,
            timeout=timeout,
        )

    def manifest(self) -> Any:
        return self.client.request("GET", "/manifest/", auth_required=False)

    def run(self, payload: Mapping[str, Any]) -> Any:
        body = dict(payload)
        headers = {}
        if self.hmac_secret:
            encoded = json.dumps(body, separators=(",", ":"), sort_keys=True).encode("utf-8")
            headers["X-A2A-Signature"] = hmac.new(
                self.hmac_secret.encode("utf-8"),
                encoded,
                hashlib.sha256,
            ).hexdigest()
        if headers:
            self.client.headers.update(headers)
        return self.client.request("POST", "/runs/", json_body=body)

    def status(self, call_id: str) -> Any:
        return self.client.request("GET", f"/status/{call_id}/")

    def stream_url(self, call_id: str) -> str:
        return f"{self.client.base_url}/streams/{call_id}/"
