import os

DXAPI_SSL_TERMINATION_ENV = "DXAPI_SSL_TERMINATION"
DXAPI_SSL_CERT_FILE_ENV = "DXAPI_SSL_CERT_FILE"
DXAPI_SSL_TRUST_ALL_ENV = "DXAPI_SSL_TRUST_ALL"
DXAPI_SSL_ENV_VARS: tuple[str, ...] = (
    DXAPI_SSL_TERMINATION_ENV,
    DXAPI_SSL_CERT_FILE_ENV,
    DXAPI_SSL_TRUST_ALL_ENV,
)


def _is_ascii_identifier(name: str) -> bool:
    return bool(name) and name.isascii() and name.isidentifier()


def is_unresolved_env_placeholder(value: object) -> bool:
    """Return True for unresolved host placeholders like ${VAR}, ${env:VAR}, or ${user_config.var}."""
    if not isinstance(value, str):
        return False
    stripped = value.strip()
    if not (stripped.startswith("${") and stripped.endswith("}")):
        return False
    inner = stripped[2:-1]
    if inner.startswith("env:"):
        return _is_ascii_identifier(inner.removeprefix("env:"))
    if inner.startswith("user_config."):
        return _is_ascii_identifier(inner.removeprefix("user_config."))
    return _is_ascii_identifier(inner) and inner.isupper()


def is_unset_env_value(value: object) -> bool:
    if value is None:
        return True
    if isinstance(value, str):
        stripped = value.strip()
        return not stripped or is_unresolved_env_placeholder(stripped)
    return False


def sanitize_dxapi_ssl_env() -> None:
    """Drop empty or unresolved placeholder DXAPI SSL vars before dxapi reads them."""
    for name in DXAPI_SSL_ENV_VARS:
        if name in os.environ and is_unset_env_value(os.environ.get(name)):
            os.environ.pop(name, None)


def env_true(name: str) -> bool:
    return os.environ.get(name, "").casefold() == "true"


def dxapi_ssl_termination_enabled() -> bool:
    return env_true(DXAPI_SSL_TERMINATION_ENV)


def dxapi_ssl_trust_all_enabled() -> bool:
    return env_true(DXAPI_SSL_TRUST_ALL_ENV)


class SettingsEnv:
    TIMEBASE_URL = "TIMEBASE_URL"
    TIMEBASE_USERNAME = "TIMEBASE_USERNAME"
    TIMEBASE_PASSWORD = "TIMEBASE_PASSWORD"
    TIMEBASE_OAUTH2_TOKEN_URL = "TIMEBASE_OAUTH2_TOKEN_URL"
    TIMEBASE_OAUTH2_CLIENT_ID = "TIMEBASE_OAUTH2_CLIENT_ID"
    TIMEBASE_OAUTH2_CLIENT_SECRET = "TIMEBASE_OAUTH2_CLIENT_SECRET"
    TIMEBASE_OAUTH2_SCOPE = "TIMEBASE_OAUTH2_SCOPE"
    TIMEBASE_OAUTH2_TOKEN_PARAMS = "TIMEBASE_OAUTH2_TOKEN_PARAMS"
    TIMEBASE_AUTH_MODE = "TIMEBASE_AUTH_MODE"
    TIMEBASE_HTTP_URL = "TIMEBASE_HTTP_URL"
    TIMEBASE_WEBADMIN_PRIVATE_KEY_FILE = "TIMEBASE_WEBADMIN_PRIVATE_KEY_FILE"
    TIMEBASE_WEBADMIN_SESSION_LOGIN_ROOT = "TIMEBASE_WEBADMIN_SESSION_LOGIN_ROOT"
    TIMEBASE_WEBADMIN_API_KEY = "TIMEBASE_WEBADMIN_API_KEY"
    TIMEBASE_WEBADMIN_API_SECRET = "TIMEBASE_WEBADMIN_API_SECRET"
    TIMEBASE_WEBADMIN_AUTH_MODE = "TIMEBASE_WEBADMIN_AUTH_MODE"
    TIMEBASE_WEBADMIN_ISSUER_URL = "TIMEBASE_WEBADMIN_ISSUER_URL"
    TIMEBASE_WEBADMIN_SCOPE = "TIMEBASE_WEBADMIN_SCOPE"
    TIMEBASE_WEBADMIN_REDIRECT_URI = "TIMEBASE_WEBADMIN_REDIRECT_URI"
    TIMEBASE_WEBADMIN_TOKEN_URL = "TIMEBASE_WEBADMIN_TOKEN_URL"
    TIMEBASE_WEBADMIN_TOKEN_FILE = "TIMEBASE_WEBADMIN_TOKEN_FILE"
    TIMEBASE_WEBADMIN_URL = "TIMEBASE_WEBADMIN_URL"
    TIMEBASE_WEBADMIN_USERNAME = "TIMEBASE_WEBADMIN_USERNAME"
    TIMEBASE_WEBADMIN_PASSWORD = "TIMEBASE_WEBADMIN_PASSWORD"
    TIMEBASE_WEBADMIN_CLIENT_ID = "TIMEBASE_WEBADMIN_CLIENT_ID"
    TIMEBASE_WEBADMIN_CLIENT_SECRET = "TIMEBASE_WEBADMIN_CLIENT_SECRET"
    TIMEBASE_READ_ONLY = "TIMEBASE_READ_ONLY"
    TIMEBASE_SERVERS = "TIMEBASE_SERVERS"
    MCP_TRANSPORT = "MCP_TRANSPORT"
    MCP_HOST = "MCP_HOST"
    MCP_PORT = "MCP_PORT"
    MCP_ALLOWED_HOSTS = "MCP_ALLOWED_HOSTS"
    MCP_ALLOWED_ORIGINS = "MCP_ALLOWED_ORIGINS"
    MCP_LOG_LEVEL = "MCP_LOG_LEVEL"
    MCP_MAX_CONCURRENT_OPS = "MCP_MAX_CONCURRENT_OPS"
    MCP_MAX_IDLE_CLIENTS = "MCP_MAX_IDLE_CLIENTS"
    MCP_OPERATION_TIMEOUT_SECONDS = "MCP_OPERATION_TIMEOUT_SECONDS"
    MCP_AUTH_ISSUER_URL = "MCP_AUTH_ISSUER_URL"
    MCP_AUTH_JWKS_URL = "MCP_AUTH_JWKS_URL"
    MCP_AUTH_AUDIENCE = "MCP_AUTH_AUDIENCE"
    MCP_AUTH_REQUIRED_SCOPES = "MCP_AUTH_REQUIRED_SCOPES"
    MCP_AUTH_SCOPE_ALIASES = "MCP_AUTH_SCOPE_ALIASES"
    MCP_AUTH_PUBLIC_URL = "MCP_AUTH_PUBLIC_URL"
    MCP_AUTH_API_KEYS_FILE = "MCP_AUTH_API_KEYS_FILE"
