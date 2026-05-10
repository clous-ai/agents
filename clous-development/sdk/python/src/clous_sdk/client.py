from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Mapping

from .errors import ClousAPIError, ClousAuthError

DEFAULT_BASE_URL = os.getenv("CLOUS_API_BASE_URL", "https://api.clous.app/v1").rstrip("/")
DEFAULT_TIMEOUT = float(os.getenv("CLOUS_API_TIMEOUT", "30"))


class ClousClient:
    """Synchronous Clous API v1 client."""

    def __init__(
        self,
        *,
        base_url: str | None = None,
        api_key: str | None = None,
        access_token: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        headers: Mapping[str, str] | None = None,
    ) -> None:
        self.base_url = (base_url or DEFAULT_BASE_URL).rstrip("/")
        self.api_key = api_key or os.getenv("CLOUS_API_KEY")
        self.access_token = access_token or os.getenv("CLOUS_ACCESS_TOKEN")
        self.timeout = timeout
        self.headers = dict(headers or {})

    def request(
        self,
        method: str,
        path: str,
        *,
        json_body: Any | None = None,
        query: Mapping[str, Any] | None = None,
        auth_required: bool = True,
    ) -> Any:
        url = self._url(path, query)
        body = None if json_body is None else json.dumps(json_body).encode("utf-8")
        headers = {
            "Accept": "application/json",
            "User-Agent": "clous-sdk-python/0.1.0",
            **self.headers,
        }
        if body is not None:
            headers["Content-Type"] = "application/json"
        if auth_required:
            token = self.access_token or self.api_key
            if not token:
                raise ClousAuthError("Set CLOUS_API_KEY, CLOUS_ACCESS_TOKEN, or pass a credential.")
            headers["Authorization"] = f"Bearer {token}"

        req = urllib.request.Request(url, data=body, headers=headers, method=method.upper())
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return self._decode_response(resp.status, dict(resp.headers), resp.read())
        except urllib.error.HTTPError as exc:
            payload = self._decode_error_payload(exc)
            request_id = exc.headers.get("X-Request-ID") if exc.headers else None
            message = self._error_message(payload) or f"Clous API returned HTTP {exc.code}"
            raise ClousAPIError(
                message,
                status_code=exc.code,
                payload=payload,
                request_id=request_id,
            ) from exc
        except urllib.error.URLError as exc:
            raise ClousAPIError(f"Could not reach Clous API: {exc.reason}") from exc

    def info(self) -> Any:
        return self.request("GET", "/info/", auth_required=False)

    def list_object_types(self) -> Any:
        return self.request("GET", "/objects/types/")

    def list_objects(self, object_type: str, *, params: Mapping[str, Any] | None = None) -> Any:
        return self.request("GET", f"/objects/{object_type}/", query=params)

    def get_object(self, object_type: str, object_id: str) -> Any:
        return self.request("GET", f"/objects/{object_type}/{object_id}/")

    def create_object(self, object_type: str, data: Mapping[str, Any]) -> Any:
        return self.request("POST", f"/objects/{object_type}/", json_body=data)

    def update_object(self, object_type: str, object_id: str, data: Mapping[str, Any]) -> Any:
        return self.request("PATCH", f"/objects/{object_type}/{object_id}/", json_body=data)

    def delete_object(self, object_type: str, object_id: str) -> Any:
        return self.request("DELETE", f"/objects/{object_type}/{object_id}/")

    def list_responses(self, *, params: Mapping[str, Any] | None = None) -> Any:
        return self.request("GET", "/responses/", query=params)

    def create_response(self, data: Mapping[str, Any]) -> Any:
        return self.request("POST", "/responses/", json_body=data)

    def get_response(self, run_id: str) -> Any:
        return self.request("GET", f"/responses/{run_id}/")

    def wait_response(self, run_id: str, *, timeout: float = 120, interval: float = 2) -> Any:
        deadline = time.time() + timeout
        while True:
            payload = self.get_response(run_id)
            status = str(payload.get("status", "")).lower() if isinstance(payload, dict) else ""
            if status in {"completed", "succeeded", "failed", "cancelled", "canceled", "error"}:
                return payload
            if time.time() >= deadline:
                raise TimeoutError(f"Timed out waiting for response run {run_id}")
            time.sleep(interval)

    def list_webhook_events(self) -> Any:
        return self.request("GET", "/webhooks/events/")

    def list_webhooks(self) -> Any:
        return self.request("GET", "/webhooks/")

    def create_webhook(self, data: Mapping[str, Any]) -> Any:
        return self.request("POST", "/webhooks/", json_body=data)

    def retrieve_tool(self, tool_slug: str, data: Mapping[str, Any]) -> Any:
        return self.request("POST", f"/tools/{tool_slug}/", json_body=data)

    def _url(self, path: str, query: Mapping[str, Any] | None = None) -> str:
        suffix = path if path.startswith("/") else f"/{path}"
        url = f"{self.base_url}{suffix}"
        if query:
            clean = {k: v for k, v in query.items() if v is not None}
            if clean:
                url = f"{url}?{urllib.parse.urlencode(clean, doseq=True)}"
        return url

    def _decode_response(self, status: int, headers: Mapping[str, str], body: bytes) -> Any:
        if status == 204 or not body:
            return None
        content_type = headers.get("Content-Type", "")
        if "json" in content_type:
            return json.loads(body.decode("utf-8"))
        try:
            return json.loads(body.decode("utf-8"))
        except json.JSONDecodeError:
            return body.decode("utf-8")

    def _decode_error_payload(self, exc: urllib.error.HTTPError) -> Any:
        raw = exc.read()
        if not raw:
            return None
        try:
            return json.loads(raw.decode("utf-8"))
        except json.JSONDecodeError:
            return raw.decode("utf-8", errors="replace")

    def _error_message(self, payload: Any) -> str | None:
        if isinstance(payload, dict):
            for key in ("error", "detail", "message"):
                value = payload.get(key)
                if isinstance(value, str):
                    return value
        if isinstance(payload, str):
            return payload
        return None
