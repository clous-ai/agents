import json
from unittest.mock import patch

from clous_sdk import A2AClient, ClousClient, build_mcp_config, build_pkce_pair


class _Resp:
    status = 200
    headers = {"Content-Type": "application/json"}

    def __init__(self, payload):
        self.payload = payload

    def read(self):
        return json.dumps(self.payload).encode()

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False


def test_client_info_uses_discovery_without_auth():
    with patch("urllib.request.urlopen", return_value=_Resp({"version": "v1"})) as opener:
        assert ClousClient(base_url="https://api.example/v1").info() == {"version": "v1"}
    req = opener.call_args[0][0]
    assert req.full_url == "https://api.example/v1/info/"
    assert "Authorization" not in req.headers


def test_mcp_config_defaults():
    config = build_mcp_config(platform_url="https://mcp.example")
    assert config["mcpServers"]["clous-platform"]["url"] == "https://mcp.example/"
    assert config["mcpServers"]["clous-hr"]["url"] == "https://mcp.example/hr"


def test_pkce_pair_has_distinct_values():
    verifier, challenge = build_pkce_pair()
    assert verifier
    assert challenge
    assert verifier != challenge


def test_a2a_stream_url():
    client = A2AClient(base_url="https://api.example")
    assert client.stream_url("abc") == "https://api.example/a2a/streams/abc/"
