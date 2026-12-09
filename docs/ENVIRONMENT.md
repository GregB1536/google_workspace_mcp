# Environment variables

Every environment variable the server's Python code reads, in alphabetical order. Tests are not covered.

`main.py` and `fastmcp_server.py` also load a `.env` file from the repository root with `python-dotenv`; variables already set in the process environment win over the file.

## Required for OAuth

| Variable | When |
| --- | --- |
| `GOOGLE_OAUTH_CLIENT_ID` | Always (or provide it in the client secrets file). |
| `GOOGLE_OAUTH_CLIENT_SECRET` | Confidential clients, as in the README Quick Start (or provide it in the client secrets file). |
| `GOOGLE_CLIENT_SECRET_PATH` | Alternative to the two above: a `client_secret.json` that holds both. Environment variables take precedence. |

For OAuth 2.1 the [README Quick Start](../README.md#quick-start) additionally sets `MCP_ENABLE_OAUTH21=true`, `WORKSPACE_MCP_PORT`, `GOOGLE_OAUTH_REDIRECT_URI` and, for local plain-HTTP testing, `OAUTHLIB_INSECURE_TRANSPORT=1`. Service account mode uses a `GOOGLE_SERVICE_ACCOUNT_KEY_*` variable plus `USER_GOOGLE_EMAIL` instead of an OAuth client.

## All variables

"none" means the code has no default. Line numbers are as of the last update to this file.

| Variable | Default | What it controls | Read at |
| --- | --- | --- | --- |
| `ALLOWED_FILE_DIRS` | none (the attachment directory is always allowed) | Extra directories local file reads are allowed from, separated by the OS path separator (`:` on macOS and Linux). | `core/utils.py:239` |
| `DWD_ALLOWED_DOMAINS` | empty (no domain restriction) | Comma-separated domains a service account may impersonate; used only in service account mode. | `auth/oauth_config.py:250` |
| `EXTERNAL_OAUTH21_PROVIDER` | `false` | Accept bearer tokens issued by an external OAuth 2.1 provider; requires `MCP_ENABLE_OAUTH21=true`. | `auth/oauth_config.py:108` |
| `FASTMCP_HOME` | none (`~/.fastmcp`) | Base directory for the OAuth proxy disk store (`<value>/oauth-proxy`) when no disk directory is set. | `core/server.py:681` |
| `FASTMCP_SERVER_AUTH_GOOGLE_JWT_SIGNING_KEY` | none (derived from the client secret) | Signing key for OAuth proxy tokens and for encrypting Valkey and disk storage. | `core/server.py:613` |
| `GATEWAY_IDENTITY_ALGORITHMS` | `ES256` | Comma-separated signing algorithms accepted on the gateway identity assertion. | `auth/oauth_config.py:151` |
| `GATEWAY_IDENTITY_AUDIENCE` | none | Expected audience of the gateway assertion; required when `TRUST_GATEWAY_IDENTITY=true`. | `auth/oauth_config.py:160` |
| `GATEWAY_IDENTITY_HEADER` | `x-pomerium-jwt-assertion` | HTTP header that carries the signed gateway assertion. | `auth/oauth_config.py:143` |
| `GATEWAY_IDENTITY_ISSUER` | none (not checked) | Expected issuer of the gateway assertion. | `auth/oauth_config.py:157` |
| `GATEWAY_IDENTITY_JWKS_URL` | none | JWKS endpoint used to verify the gateway assertion; required when `TRUST_GATEWAY_IDENTITY=true`. | `auth/oauth_config.py:138` |
| `GOOGLE_CLIENT_SECRETS` | none | Legacy alias of `GOOGLE_CLIENT_SECRET_PATH`, used only when that one is unset. | `auth/client_secrets.py:29`, `auth/oauth_config.py:282` |
| `GOOGLE_CLIENT_SECRET_PATH` | none (`client_secret.json` in the repo root) | Path to the Google OAuth client secrets JSON file. | `auth/client_secrets.py:29`, `auth/oauth_config.py:282` |
| `GOOGLE_MCP_CREDENTIALS_DIR` | none | Backward-compatible alias of `WORKSPACE_MCP_CREDENTIALS_DIR`, used only when that one is unset. | `auth/credential_store.py:95`, `auth/google_auth.py:78`, `auth/oauth21_session_store.py:51` |
| `GOOGLE_OAUTH_CLIENT_ID` | none (client secrets file) | Google OAuth client ID. | `auth/google_auth.py:291`, `auth/health.py:38`, `auth/oauth_config.py:83` |
| `GOOGLE_OAUTH_CLIENT_SECRET` | none (client secrets file) | Google OAuth client secret. | `auth/google_auth.py:292`, `auth/health.py:24`, `auth/health.py:39`, `auth/oauth_config.py:84` |
| `GOOGLE_OAUTH_REDIRECT_URI` | none (`<base URL>/oauth2callback`) | OAuth redirect URI. | `auth/google_auth.py:293`, `auth/oauth_config.py:329` |
| `GOOGLE_PSE_API_KEY` | none | API key for the Custom Search tools; those tools fail without it. | `gsearch/search_tools.py:70`, `gsearch/search_tools.py:201` |
| `GOOGLE_PSE_ENGINE_ID` | none | Programmable Search Engine ID for the Custom Search tools; those tools fail without it. | `gsearch/search_tools.py:76`, `gsearch/search_tools.py:207` |
| `GOOGLE_SERVICE_ACCOUNT_KEY_FILE` | none | Path to a service account key; turns on domain-wide delegation mode. | `auth/oauth_config.py:231` |
| `GOOGLE_SERVICE_ACCOUNT_KEY_JSON` | none | Service account key as inline JSON; set this or the key file, not both. | `auth/oauth_config.py:232` |
| `MCP_ENABLE_OAUTH21` | `false` | Turn on OAuth 2.1 multi-user authentication (forced to `true` by `fastmcp_server.py`). | `auth/credential_store.py:568`, `auth/oauth_config.py:96`, `fastmcp_server.py:53`, `main.py:860` |
| `MCP_SINGLE_USER_MODE` | none (off) | `1` uses any stored credential without session mapping; `--single-user` sets it, `fastmcp_server.py` forces `false`. | `auth/google_auth.py:789`, `auth/google_auth.py:1136`, `auth/oauth21_session_store.py:631`, `auth/oauth_callback_server.py:102`, `fastmcp_server.py:60`, `main.py:438`, `main.py:884` |
| `NO_COLOR` | none | Any value disables colour on the startup screen. | `core/startup_ui.py:75` |
| `OAUTHLIB_INSECURE_TRANSPORT` | none (the server sets `1` for localhost or HTTP redirect URIs in some flows) | Allows OAuth over plain HTTP; any non-empty value enables it, `false` included. For development only. | `auth/google_auth.py:589`, `auth/google_auth.py:595`, `auth/google_auth.py:766`, `auth/google_auth.py:770`, `main.py:444` |
| `OAUTHLIB_RELAX_TOKEN_SCOPE` | none (the server sets `1` during the OAuth callback) | Lets oauthlib accept a granted scope set that differs from the requested one. | `auth/google_auth.py:775`, `auth/google_auth.py:776` |
| `OAUTH_ALLOWED_ORIGINS` | none | Comma-separated origins added to the built-in CORS and origin allowlist. | `auth/oauth_config.py:391` |
| `OAUTH_CUSTOM_REDIRECT_URIS` | none | Comma-separated redirect URIs added to the primary one. | `auth/oauth_config.py:362` |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | none (tracing off) | OTLP collector endpoint; setting it turns tracing on. | `core/telemetry.py:61` |
| `OTEL_EXPORTER_OTLP_PROTOCOL` | `grpc` | OTLP protocol, `grpc` or `http/protobuf`. | `core/telemetry.py:75` |
| `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` | none (tracing off) | Traces-only OTLP endpoint; also turns tracing on. | `core/telemetry.py:62` |
| `OTEL_EXPORTER_OTLP_TRACES_PROTOCOL` | none (`OTEL_EXPORTER_OTLP_PROTOCOL`) | Traces-only override of the OTLP protocol. | `core/telemetry.py:74` |
| `PORT` | `WORKSPACE_MCP_PORT`, else `8000` | HTTP server port; takes precedence over `WORKSPACE_MCP_PORT` until the port is resolved. | `auth/oauth_config.py:72`, `auth/oauth_config.py:74`, `auth/port_resolver.py:87`, `auth/port_resolver.py:93`, `core/config.py:37`, `core/config.py:38`, `main.py:694`, `main.py:696` |
| `SESSION_TIME` | `3600` | External-provider session lifetime in seconds, clamped to 1-86400. | `auth/external_oauth_provider.py:56` |
| `TERM` | none | `dumb` disables colour on the startup screen. | `core/startup_ui.py:76` |
| `TRUST_GATEWAY_IDENTITY` | `false` | Trust a signed identity assertion from a reverse proxy; incompatible with OAuth 2.1. | `auth/oauth_config.py:135` |
| `USER_GOOGLE_EMAIL` | none | Default Google account for tool calls (ignored with OAuth 2.1); required in service account mode. | `auth/service_decorator.py:104`, `core/config.py:44`, `main.py:889` |
| `WORKSPACE_ATTACHMENT_DIR` | `~/.workspace-mcp/attachments` | Directory where downloaded attachments are stored. | `core/attachment_storage.py:29` |
| `WORKSPACE_EXTERNAL_URL` | none (`<base URI>:<port>`) | Public URL of the server behind a reverse proxy. | `auth/oauth_config.py:78`, `core/attachment_storage.py:442`, `core/config.py:28`, `main.py:699` |
| `WORKSPACE_MCP_ALLOWED_CLIENT_REDIRECT_URIS` | none (no allowlist) | Restricts which redirect URIs dynamically registered OAuth 2.1 clients may use. | `core/server.py:765` |
| `WORKSPACE_MCP_ALLOW_NULL_ORIGIN_CONSENT` | off | Accept `Origin: null` on the `/consent` form (reverse proxy workaround). | `core/server.py:209` |
| `WORKSPACE_MCP_BASE_URI` | `http://localhost` | Base URI, without port, used to build server URLs. | `auth/oauth_config.py:70`, `core/config.py:27`, `main.py:697` |
| `WORKSPACE_MCP_BRAND_ICON_URL` | none | Icon URL for server branding. | `auth/oauth_config.py:91` |
| `WORKSPACE_MCP_BRAND_NAME` | none | Display name for server branding. | `auth/oauth_config.py:90` |
| `WORKSPACE_MCP_BRAND_WEBSITE_URL` | none | Website URL for server branding. | `auth/oauth_config.py:92` |
| `WORKSPACE_MCP_COMMENTS_MAX` | `100` | Maximum comments returned by the comment-reading tools. | `core/comments.py:274` |
| `WORKSPACE_MCP_CREDENTIALS_DIR` | `~/.google_workspace_mcp/credentials` | Directory for stored user credentials. | `auth/credential_store.py:94`, `auth/google_auth.py:69`, `auth/oauth21_session_store.py:47` |
| `WORKSPACE_MCP_CREDENTIAL_STORE_BACKEND` | `local_directory` | Credential store backend: `local_directory` or `gcs` (`gcs` requires OAuth 2.1). | `auth/credential_store.py:540` |
| `WORKSPACE_MCP_DISABLED_TOOLS` | empty | Comma-separated tool names to remove; `--disabled-tools` takes precedence. | `core/tool_registry.py:62` |
| `WORKSPACE_MCP_DISABLE_LOCAL_FILES` | off | `true` stops tools reading files from the server's disk. | `core/utils.py:183` |
| `WORKSPACE_MCP_FILES_GCS_BUCKET` | none | Google Cloud Storage bucket for staging attachments; ignored with stdio. | `core/gcs_attachment_storage.py:51`, `core/gcs_attachment_storage.py:69` |
| `WORKSPACE_MCP_FILES_GCS_PREFIX` | `attachments` | Object prefix inside the attachment bucket. | `core/gcs_attachment_storage.py:70` |
| `WORKSPACE_MCP_GCS_BUCKET` | none | Bucket for the `gcs` credential store; required by that backend. | `auth/credential_store.py:333` |
| `WORKSPACE_MCP_GCS_PREFIX` | empty | Object prefix for the `gcs` credential store. | `auth/credential_store.py:342` |
| `WORKSPACE_MCP_GCS_REQUIRE_CMEK` | off | Require a customer-managed encryption key on the credential bucket. | `auth/credential_store.py:350` |
| `WORKSPACE_MCP_GOOGLE_API_TIMEOUT_SECONDS` | `60` | Socket timeout for Google API requests. | `auth/google_auth.py:112` |
| `WORKSPACE_MCP_GOOGLE_API_WORKERS` | none (asyncio default) | Size of the thread pool for Google API calls. | `core/server.py:318` |
| `WORKSPACE_MCP_HOST` | `0.0.0.0` (`127.0.0.1` for HTTP without OAuth 2.1) | Host the HTTP server binds to. | `auth/port_resolver.py:108`, `main.py:191` |
| `WORKSPACE_MCP_HTTP_PORT` | none | Port for an extra loopback HTTP listener (for `workspace-cli`) alongside stdio; ignored with `streamable-http`. | `main.py:657` |
| `WORKSPACE_MCP_LOG_DIR` | `~/.google_workspace_mcp/logs` | Directory for the debug log file. | `core/log_formatter.py:190` |
| `WORKSPACE_MCP_LOG_LEVEL` | `INFO` | Log level. | `main.py:112` |
| `WORKSPACE_MCP_MAX_FILE_BYTES` | none (uncapped; `0` also) | Largest download held in memory, in bytes. | `core/file_limits.py:76` |
| `WORKSPACE_MCP_MAX_OFFICE_XML_BYTES` | `26214400` (25 MiB; `0` disables) | Cap on XML expanded and text extracted from one Office file. | `core/file_limits.py:89` |
| `WORKSPACE_MCP_OAUTH_PROXY_ACCESS_TOKEN_EXPIRY_SECONDS` | none (FastMCP default) | Lifetime of OAuth proxy access tokens, up to 30 days. | `auth/oauth_proxy_config.py:58` |
| `WORKSPACE_MCP_OAUTH_PROXY_DISK_DIRECTORY` | `$FASTMCP_HOME/oauth-proxy`, else `~/.fastmcp/oauth-proxy` | Directory for the disk storage backend. | `core/server.py:676` |
| `WORKSPACE_MCP_OAUTH_PROXY_REFRESH_TOKEN_EXPIRY_SECONDS` | none (FastMCP default) | Fallback lifetime of refresh tokens, up to 365 days. | `auth/oauth_proxy_config.py:63` |
| `WORKSPACE_MCP_OAUTH_PROXY_STORAGE_BACKEND` | empty (FastMCP default storage) | OAuth proxy client storage: `valkey`, `disk` or `memory`. | `core/server.py:617` |
| `WORKSPACE_MCP_OAUTH_PROXY_TOKEN_EXPIRY_THRESHOLD_SECONDS` | none (FastMCP default) | Token expiry threshold passed to FastMCP, up to 300 seconds. | `auth/oauth_proxy_config.py:53` |
| `WORKSPACE_MCP_OAUTH_PROXY_VALKEY_CONNECTION_TIMEOUT_MS` | `10000` for remote or TLS hosts, else glide default | Valkey connection timeout. | `core/valkey_storage.py:94` |
| `WORKSPACE_MCP_OAUTH_PROXY_VALKEY_DB` | `0` | Valkey database number. | `core/valkey_storage.py:111` |
| `WORKSPACE_MCP_OAUTH_PROXY_VALKEY_HOST` | `localhost` | Valkey host; setting it selects the Valkey backend. | `core/server.py:621`, `core/valkey_storage.py:83` |
| `WORKSPACE_MCP_OAUTH_PROXY_VALKEY_PASSWORD` | none | Valkey password. | `core/valkey_storage.py:102` |
| `WORKSPACE_MCP_OAUTH_PROXY_VALKEY_PORT` | `6379` | Valkey port. | `core/valkey_storage.py:84` |
| `WORKSPACE_MCP_OAUTH_PROXY_VALKEY_REQUEST_TIMEOUT_MS` | `5000` for remote or TLS hosts, else glide default | Valkey request timeout. | `core/valkey_storage.py:88` |
| `WORKSPACE_MCP_OAUTH_PROXY_VALKEY_USERNAME` | none | Valkey user name; used only with a password. | `core/valkey_storage.py:101` |
| `WORKSPACE_MCP_OAUTH_PROXY_VALKEY_USE_TLS` | on when the port is `6380`, else off | Connect to Valkey over TLS. | `core/valkey_storage.py:85` |
| `WORKSPACE_MCP_OTEL_USER_EMAIL` | off | Record the signed-in user's email on trace spans (personal data). | `core/telemetry.py:34` |
| `WORKSPACE_MCP_PERMISSIONS` | empty | Space-separated `service:level` permissions; the `--permissions` flag takes precedence. | `main.py:626`, `main.py:629` |
| `WORKSPACE_MCP_PORT` | `8000` | HTTP server port; the server overwrites it with the port it actually bound. | `auth/oauth_config.py:72`, `auth/oauth_config.py:74`, `auth/port_resolver.py:88`, `auth/port_resolver.py:124`, `core/config.py:37`, `core/config.py:38`, `main.py:694`, `main.py:696` |
| `WORKSPACE_MCP_PORT_FALLBACK_COUNT` | `4` | How many further ports to try when the preferred one is busy. | `auth/port_resolver.py:98` |
| `WORKSPACE_MCP_READINESS_TIMEOUT_SECONDS` | `1.0` | Timeout of the readiness probe's dependency check. | `core/server.py:865` |
| `WORKSPACE_MCP_READ_ONLY` | off | `true`, `1` or `yes` requests read-only scopes and tools only. | `main.py:613`, `main.py:621` |
| `WORKSPACE_MCP_RESOLVED_PORT` | none | Internal marker the server sets after choosing a port; do not set it. | `auth/oauth_config.py:71`, `auth/port_resolver.py:125`, `core/config.py:36`, `main.py:174`, `main.py:693` |
| `WORKSPACE_MCP_SESSION_IDLE_TIMEOUT` | `3660` | Idle HTTP session timeout in seconds; `0` leaves it to FastMCP. | `core/server.py:291` |
| `WORKSPACE_MCP_STATELESS_INLINE_MAX_BYTES` | `10485760` (10 MiB; `0` inlines nothing) | Largest file returned inline in stateless mode; also limited by `WORKSPACE_MCP_MAX_FILE_BYTES`. | `core/file_limits.py:107` |
| `WORKSPACE_MCP_STATELESS_MODE` | `false` | No disk writes; requires OAuth 2.1 (forced to `true` by `fastmcp_server.py`). | `auth/oauth_config.py:223`, `core/log_formatter.py:214`, `fastmcp_server.py:53` |
| `WORKSPACE_MCP_TOKEN_VALIDATION_CACHE_TTL` | `0` (off) | Seconds to cache external-provider token validation, at most 300. | `auth/external_oauth_provider.py:104` |
| `WORKSPACE_MCP_TOKEN_VALIDATION_WORKERS` | `4` | Threads for external-provider token validation. | `auth/external_oauth_provider.py:84` |
| `WORKSPACE_MCP_TOOLS` | empty (all services) | Comma-separated services to enable; the `--tools` flag takes precedence. | `main.py:586`, `main.py:597` |
| `WORKSPACE_MCP_TOOL_TIER` | empty | `core`, `extended` or `complete`; the `--tool-tier` flag takes precedence. | `main.py:602` |
| `WORKSPACE_MCP_TRANSPORT` | `stdio` | `stdio` or `streamable-http`; the `--transport` flag takes precedence. | `main.py:645` |
| `WORKSPACE_MCP_URL` | `http://localhost:8000/mcp` | Server URL the `workspace-cli` client connects to. | `core/cli.py:136` |

## How this list was produced

Run from the repository root:

```bash
git grep -nE 'os\.getenv\(|os\.environ|dotenv' -- '*.py' ':!tests'
```

Several reads pass the name through a constant, a helper argument or a prefix, so the grep line does not show it. Those were followed to the name by hand:

- Module constants named `*_ENV`, `_ENV_*` or `*_ENV_NAME`, for example in `core/server.py`, `auth/client_secrets.py` and `core/gcs_attachment_storage.py`.
- `core/valkey_storage.py`: `ENV_PREFIX` (`WORKSPACE_MCP_OAUTH_PROXY_VALKEY_`) plus the suffix passed to `_env_str`, `_env_bool` and `_env_int`.
- `core/file_limits.py` and `auth/oauth_proxy_config.py`: the names passed to `_byte_count_from_env` and `_parse_expiry_seconds_env`.
- `fastmcp_server.py`: the keys of the `required` and `defaults` dictionaries.

Libraries the server uses (FastMCP, the OpenTelemetry SDK, Google client libraries) read further variables of their own that do not appear in this code and are not listed.
