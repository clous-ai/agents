from __future__ import annotations

import os
from typing import Any


def build_mcp_config(
    *,
    platform_url: str | None = None,
    hr_url: str | None = None,
    employee_url: str | None = None,
) -> dict[str, Any]:
    """Build MCP client config for Clous remote MCP servers."""

    base = (platform_url or os.getenv("CLOUS_MCP_URL") or "https://mcp.clous.app/").rstrip("/")
    return {
        "mcpServers": {
            "clous-platform": {"type": "http", "url": f"{base}/"},
            "clous-hr": {"type": "http", "url": hr_url or f"{base}/hr"},
            "clous-employee": {"type": "http", "url": employee_url or f"{base}/employee"},
        }
    }
