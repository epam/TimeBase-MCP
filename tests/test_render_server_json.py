import json
from pathlib import Path

from scripts.render_server_json import render_server_metadata


def test_rendered_remote_package_exposes_shared_resource_auth_settings(
    tmp_path: Path,
) -> None:
    template = tmp_path / "template.json"
    output = tmp_path / "server.json"
    template.write_text(
        json.dumps(
            {
                "version": "__VERSION__",
                "packages": [
                    {"transport": {"type": "stdio"}},
                    {"transport": {"type": "streamable-http"}},
                ],
            }
        )
    )

    render_server_metadata("0.2.7", template_path=template, output_path=output)

    data = json.loads(output.read_text())
    assert data["version"] == "0.2.7"
    local, remote = data["packages"]
    remote_env = {item["name"]: item for item in remote["environmentVariables"]}
    local_names = {item["name"] for item in local["environmentVariables"]}
    shared_resource_settings = {
        "MCP_AUTH_PUBLIC_URL",
        "MCP_AUTH_AUDIENCE",
        "MCP_AUTH_ISSUER_URL",
        "MCP_AUTH_JWKS_URL",
        "MCP_AUTH_REQUIRED_SCOPES",
        "MCP_AUTH_SCOPE_ALIASES",
    }
    assert shared_resource_settings <= remote_env.keys()
    assert shared_resource_settings.isdisjoint(local_names)
    assert remote_env["MCP_AUTH_SCOPE_ALIASES"]["format"] == "string"
    assert len(remote_env) == len(remote["environmentVariables"])

    local_env = {item["name"]: item for item in local["environmentVariables"]}
    assert len(local_env) == len(local["environmentVariables"])
    assert {
        "TIMEBASE_READ_ONLY",
        "TIMEBASE_HTTP_URL",
        "TIMEBASE_OAUTH2_TOKEN_PARAMS",
        "DXAPI_SSL_TERMINATION",
        "DXAPI_SSL_CERT_FILE",
        "DXAPI_SSL_TRUST_ALL",
        "TIMEBASE_WEBADMIN_URL",
        "TIMEBASE_WEBADMIN_AUTH_MODE",
        "MCP_OPERATION_TIMEOUT_SECONDS",
    } <= local_names & remote_env.keys()
    assert {
        "TIMEBASE_WEBADMIN_ISSUER_URL",
        "TIMEBASE_WEBADMIN_REDIRECT_URI",
    } <= local_names
    assert {
        "TIMEBASE_WEBADMIN_ISSUER_URL",
        "TIMEBASE_WEBADMIN_REDIRECT_URI",
    }.isdisjoint(remote_env.keys())
    assert "interactive" in local_env["TIMEBASE_WEBADMIN_AUTH_MODE"]["choices"]
    assert "interactive" not in remote_env["TIMEBASE_WEBADMIN_AUTH_MODE"]["choices"]
    assert {
        "MCP_ALLOWED_HOSTS",
        "MCP_ALLOWED_ORIGINS",
        "MCP_MAX_CONCURRENT_OPS",
        "MCP_MAX_IDLE_CLIENTS",
    } <= remote_env.keys()
    assert {
        "MCP_ALLOWED_HOSTS",
        "MCP_ALLOWED_ORIGINS",
        "MCP_MAX_CONCURRENT_OPS",
        "MCP_MAX_IDLE_CLIENTS",
    }.isdisjoint(local_names)
