from __future__ import annotations

from typing import Any


class ClousError(Exception):
    """Base SDK error."""


class ClousAuthError(ClousError):
    """Raised when no usable credential is available."""


class ClousAPIError(ClousError):
    """HTTP/API error with structured response context."""

    def __init__(
        self,
        message: str,
        *,
        status_code: int | None = None,
        payload: Any = None,
        request_id: str | None = None,
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.payload = payload
        self.request_id = request_id
