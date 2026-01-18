<div align="center">

# KiroGate

**OpenAI & Anthropic Compatible Kiro IDE API Proxy Gateway**

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)

*Use Claude models through any tool that supports OpenAI or Anthropic API*

[Features](#-features) • [Quick Start](#-quick-start) • [Configuration](#%EF%B8%8F-configuration) • [API Reference](#-api-reference) • [License](#-license)

</div>

---

> **Acknowledgments**: This project is based on [kiro-openai-gateway](https://github.com/Jwadow/kiro-openai-gateway) by [@Jwadow](https://github.com/jwadow)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **OpenAI Compatible API** | Works out of the box with any OpenAI client |
| **Anthropic Compatible API** | Supports Claude Code CLI and Anthropic SDK |
| **Full Message History** | Passes complete conversation context |
| **Tool Calling** | Supports Function Calling in both OpenAI and Anthropic formats |
| **Streaming** | Full SSE streaming support |
| **Auto Retry** | Automatic retry on errors (403, 429, 5xx) |
| **Multi-Model Support** | Supports multiple Claude model versions |
| **Smart Token Management** | Automatically refreshes credentials before expiration |
| **User System** | Supports LinuxDo/GitHub OAuth2 login |
| **Token Donation** | Users can donate tokens for shared use |
| **API Key Generation** | Generate sk-xxx format API keys |
| **Admin Dashboard** | User management, token pool management, IP blacklist, etc. |
| **Logging System** | Complete log output with timestamps and user info |
| **Data Persistence** | Supports Docker volumes and Fly.io persistent volumes |
| **Modular Architecture** | Easy to extend with new providers |

---

## 🚀 Quick Start

### Requirements

- Python 3.10+
- [Kiro IDE](https://kiro.dev/) with a logged-in account

### Installation

```bash
# Clone the repository
git clone https://github.com/aliom-v/KiroGate.git
cd KiroGate

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
cp .env.example .env
# Edit .env and fill in your credentials

# Start the server
python main.py
```

The server will start at `http://localhost:8000`

### Docker Deployment

```bash
# Option 1: Use pre-built image (recommended)
docker run -d -p 8000:8000 \
  -e PROXY_API_KEY="your-password" \
  -v kirogate_data:/app/data \
  --name kirogate \
  ghcr.io/dext7r/kirogate:main

# Option 2: Use docker-compose
cp .env.example .env
# Edit .env and fill in your credentials
docker-compose up -d

# Option 3: Build and run locally
docker build -t kirogate .
docker run -d -p 8000:8000 \
  -e PROXY_API_KEY="your-password" \
  -v kirogate_data:/app/data \
  --name kirogate kirogate

# View logs
docker logs -f kirogate
```

**Image Tags:**
| Tag | Description |
|-----|-------------|
| `ghcr.io/dext7r/kirogate:main` | Latest main branch build |
| `ghcr.io/dext7r/kirogate:v1.0.0` | Specific version (recommended for production) |
| `ghcr.io/dext7r/kirogate:<sha>` | Specific commit build |

### Fly.io Deployment

```bash
# 1. Install Fly CLI
curl -L https://fly.io/install.sh | sh

# 2. Login
fly auth login

# 3. Create app (first time)
fly apps create kirogate

# 4. Create persistent volume (important! ensures data is not lost)
fly volumes create kirogate_data --region nrt --size 1

# 5. Set Secrets (environment variables)
fly secrets set PROXY_API_KEY="your-password"
fly secrets set ADMIN_PASSWORD="your-admin-password"
fly secrets set ADMIN_SECRET_KEY="your-random-secret"

# Recommended: Disable static assets proxy (direct CDN is faster for overseas servers)
fly secrets set STATIC_ASSETS_PROXY_ENABLED=false

# Optional: OAuth2 configuration
fly secrets set OAUTH_CLIENT_ID="..."
fly secrets set OAUTH_CLIENT_SECRET="..."

# 6. Deploy
fly deploy

# 7. Check status
fly status
fly logs
```

### Data Persistence

**⚠️ Important**: User data (database) requires persistent storage, otherwise data will be lost on each deployment.

#### Docker Compose (pre-configured)

`docker-compose.yml` uses Docker named volumes by default:

```yaml
volumes:
  - kirogate_data:/app/data   # User database persistence
```

**Notes:**
- ✅ `docker-compose down` — preserves data
- ❌ `docker-compose down -v` — deletes volumes (data loss)

#### Fly.io (requires manual volume creation)

`fly.toml` has mount points configured, but you need to create the volume first:

```bash
# List existing volumes
fly volumes list

# Create volume (if it doesn't exist)
fly volumes create kirogate_data --region nrt --size 1
```

#### Manual Docker Run

```bash
docker run -d -p 8000:8000 \
  -v kirogate_data:/app/data \  # Key: mount data volume
  -e PROXY_API_KEY="your-password" \
  --name kirogate kirogate
```

---

## ⚙️ Configuration

### Option 1: JSON Credentials File (Recommended)

Specify the credentials file path or remote URL in `.env`:

```env
# Local file
KIRO_CREDS_FILE="~/.aws/sso/cache/kiro-auth-token.json"

# Or remote URL
KIRO_CREDS_FILE="https://example.com/kiro-credentials.json"

# Password to protect your proxy server (set a secure string)
# Use this password as api_key when connecting to the gateway
PROXY_API_KEY="my-super-secret-password-123"
```

<details>
<summary>📄 JSON File Format</summary>

```json
{
  "accessToken": "eyJ...",
  "refreshToken": "eyJ...",
  "expiresAt": "2025-01-12T23:00:00.000Z",
  "profileArn": "arn:aws:codewhisperer:us-east-1:...",
  "region": "us-east-1"
}
```

</details>

### Option 2: Environment Variables

Create a `.env` file in the project root:

```env
# Required: Proxy server password (for authenticating client requests)
PROXY_API_KEY="my-super-secret-password-123"

# Optional: Global REFRESH_TOKEN (only needed for simple mode)
# If using combined mode (PROXY_API_KEY:REFRESH_TOKEN), this is not required
REFRESH_TOKEN="your_kiro_refresh_token"

# Optional: Other configuration
PROFILE_ARN="arn:aws:codewhisperer:us-east-1:..."
KIRO_REGION="us-east-1"
```

**Configuration Notes:**
- **Simple Mode**: Must configure `REFRESH_TOKEN` environment variable
- **Combined Mode**: No need to configure `REFRESH_TOKEN`, users pass it directly in requests

### Timeout Configuration

For slower models like `claude-opus-4-5`, you can adjust timeout settings:

```env
# First token timeout (seconds) - time to wait for model to start responding
# For slow models like Opus, recommend 60-120 seconds
FIRST_TOKEN_TIMEOUT="60"

# First token timeout retry count
FIRST_TOKEN_MAX_RETRIES="5"

# Stream read timeout (seconds) - max wait time for each chunk in stream
# For slow models like Opus, recommend 120-300 seconds
STREAM_READ_TIMEOUT="120"

# Non-streaming request timeout (seconds) - max wait time for complete response
# For complex requests, recommend 300-600 seconds
NON_STREAM_TIMEOUT="600"
```

### Static Assets Proxy Configuration

KiroGate uses a proxy server by default to load frontend static assets (Tailwind, ECharts, etc.), suitable for servers in China.

```env
# Enable static assets proxy (default: true)
# Recommended for servers in China to accelerate CDN access
# For overseas servers (like Fly.io), disable proxy for faster direct CDN access
STATIC_ASSETS_PROXY_ENABLED=true

# Static assets proxy server address (default: https://proxy.jhun.edu.kg)
# Only effective when STATIC_ASSETS_PROXY_ENABLED=true
STATIC_ASSETS_PROXY_BASE="https://proxy.jhun.edu.kg"
```

**Use Cases:**
- ✅ **Servers in China**: Keep `STATIC_ASSETS_PROXY_ENABLED=true` (default)
- ✅ **Overseas servers/Fly.io**: Set `STATIC_ASSETS_PROXY_ENABLED=false`
- ✅ **Custom proxy**: Modify `STATIC_ASSETS_PROXY_BASE` address

### Getting Refresh Token

#### Recommended: Use Kiro Account Manager ✨

Use [Kiro Account Manager](https://github.com/chaogei/Kiro-account-manager) to easily manage and obtain Refresh Tokens without manual packet capture.

#### Manual Method: Packet Capture

You can obtain the refresh token by intercepting Kiro IDE traffic. Look for requests to:
- `prod.us-east-1.auth.desktop.kiro.dev/refreshToken`

---

## 📡 API Reference

### Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check |
| `/health` | GET | Detailed health check |
| `/v1/models` | GET | Get available models list |
| `/v1/chat/completions` | POST | OpenAI compatible chat completions |
| `/v1/messages` | POST | Anthropic compatible messages API |

### Authentication

Two authentication modes are supported, each compatible with both OpenAI and Anthropic formats:

#### Mode 1: Simple Mode (using server-configured REFRESH_TOKEN)

| API Format | Header | Format |
|------------|--------|--------|
| OpenAI | `Authorization` | `Bearer {PROXY_API_KEY}` |
| Anthropic | `x-api-key` | `{PROXY_API_KEY}` |

#### Mode 2: Combined Mode (user provides REFRESH_TOKEN) ✨ Recommended

| API Format | Header | Format |
|------------|--------|--------|
| OpenAI | `Authorization` | `Bearer {PROXY_API_KEY}:{REFRESH_TOKEN}` |
| Anthropic | `x-api-key` | `{PROXY_API_KEY}:{REFRESH_TOKEN}` |

**Key Advantages:**
- 🚀 **No environment variable configuration needed**: REFRESH_TOKEN is passed directly in requests, server doesn't need `REFRESH_TOKEN` environment variable
- 👥 **Multi-tenant support**: Each user uses their own REFRESH_TOKEN, multiple users share the same gateway instance
- 🔒 **Security isolation**: Each user's authentication info is managed independently
- ⚡ **Cache optimization**: Authentication info is automatically cached (Python/Deno: up to 100 users), improving performance

**Priority:**
- ✅ **Combined mode takes priority**: If API Key contains colon `:`, automatically recognized as `PROXY_API_KEY:REFRESH_TOKEN` format
- ✅ **Falls back to simple mode**: If no colon, uses server-configured global REFRESH_TOKEN

### Available Models

| Model | Description |
|-------|-------------|
| `claude-opus-4-5` | Top-tier model |
| `claude-opus-4-5-20251101` | Top-tier model (versioned) |
| `claude-sonnet-4-5` | Enhanced model |
| `claude-sonnet-4-5-20250929` | Enhanced model (versioned) |
| `claude-sonnet-4` | Balanced model |
| `claude-sonnet-4-20250514` | Balanced model (versioned) |
| `claude-haiku-4-5` | Fast model |
| `claude-3-7-sonnet-20250219` | Legacy model |

---

## 💡 Usage Examples

### OpenAI API Format

<details>
<summary>🔹 cURL Request (Simple Mode)</summary>

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Authorization: Bearer my-super-secret-password-123" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-4-5",
    "messages": [{"role": "user", "content": "Hello!"}],
    "stream": true
  }'
```

</details>

<details>
<summary>🔹 cURL Request (Combined Mode - Recommended)</summary>

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Authorization: Bearer my-proxy-key:eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-4-5",
    "messages": [{"role": "user", "content": "Hello!"}],
    "stream": true
  }'
```

</details>

<details>
<summary>🐍 Python OpenAI SDK (Simple Mode)</summary>

```python
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:8000/v1",
    api_key="my-super-secret-password-123"  # Your PROXY_API_KEY
)

response = client.chat.completions.create(
    model="claude-sonnet-4-5",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello!"}
    ],
    stream=True
)

for chunk in response:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
```

</details>

<details>
<summary>🐍 Python OpenAI SDK (Combined Mode - Recommended)</summary>

```python
from openai import OpenAI

# Combined mode: PROXY_API_KEY:REFRESH_TOKEN
client = OpenAI(
    base_url="http://localhost:8000/v1",
    api_key="my-proxy-key:eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
)

response = client.chat.completions.create(
    model="claude-sonnet-4-5",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello!"}
    ],
    stream=True
)

for chunk in response:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
```

</details>

<details>
<summary>🦜 LangChain</summary>

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    base_url="http://localhost:8000/v1",
    api_key="my-super-secret-password-123",
    model="claude-sonnet-4-5"
)

response = llm.invoke("Hello, how are you today?")
print(response.content)
```

</details>

### Anthropic API Format

<details>
<summary>🤖 Claude Code CLI (Simple Mode)</summary>

Configure Claude Code CLI to use your gateway:

```bash
# Set environment variables
export ANTHROPIC_BASE_URL="http://localhost:8000"
export ANTHROPIC_API_KEY="my-super-secret-password-123"  # Your PROXY_API_KEY

# Or configure in Claude Code settings
claude config set --global apiBaseUrl "http://localhost:8000"
```

</details>

<details>
<summary>🤖 Claude Code CLI (Combined Mode - Recommended)</summary>

Configure Claude Code CLI to use your gateway (multi-tenant mode):

```bash
# Set environment variables (combined format)
export ANTHROPIC_BASE_URL="http://localhost:8000"
export ANTHROPIC_API_KEY="my-proxy-key:eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."

# Or configure in Claude Code settings
claude config set --global apiBaseUrl "http://localhost:8000"
claude config set --global apiKey "my-proxy-key:eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Advantages:**
- ✅ No need to configure REFRESH_TOKEN on server
- ✅ Each user uses their own REFRESH_TOKEN
- ✅ Supports multiple users sharing the same gateway instance

</details>

<details>
<summary>🐍 Anthropic Python SDK (Simple Mode)</summary>

```python
from anthropic import Anthropic

client = Anthropic(
    base_url="http://localhost:8000",
    api_key="my-super-secret-password-123"  # Your PROXY_API_KEY
)

# Non-streaming
message = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Hello, Claude!"}
    ]
)
print(message.content[0].text)

# Streaming
with client.messages.stream(
    model="claude-sonnet-4-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}]
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
```

</details>

<details>
<summary>🐍 Anthropic Python SDK (Combined Mode - Recommended)</summary>

```python
from anthropic import Anthropic

# Combined mode: PROXY_API_KEY:REFRESH_TOKEN
client = Anthropic(
    base_url="http://localhost:8000",
    api_key="my-proxy-key:eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
)

# Non-streaming
message = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Hello, Claude!"}
    ]
)
print(message.content[0].text)

# Streaming
with client.messages.stream(
    model="claude-sonnet-4-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}]
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
```

</details>

<details>
<summary>🔹 Anthropic cURL Request (Simple Mode)</summary>

```bash
curl http://localhost:8000/v1/messages \
  -H "x-api-key: my-super-secret-password-123" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-4-5",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

</details>

<details>
<summary>🔹 Anthropic cURL Request (Combined Mode - Recommended)</summary>

```bash
curl http://localhost:8000/v1/messages \
  -H "x-api-key: my-proxy-key:eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-4-5",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

</details>

---

## 📁 Project Structure

```
kiro-bridge/
├── main.py                    # Entry point, FastAPI application
├── requirements.txt           # Python dependencies
├── .env.example               # Environment configuration example
│
├── kiro_gateway/              # Main package
│   ├── __init__.py            # Package exports
│   ├── config.py              # Configuration and constants
│   ├── models.py              # Pydantic models (OpenAI & Anthropic API)
│   ├── auth.py                # KiroAuthManager - Token management
│   ├── cache.py               # ModelInfoCache - Model caching
│   ├── utils.py               # Utility functions
│   ├── converters.py          # OpenAI/Anthropic <-> Kiro format conversion
│   ├── parsers.py             # AWS SSE stream parser
│   ├── streaming.py           # Response stream processing logic
│   ├── http_client.py         # HTTP client (with retry logic)
│   ├── debug_logger.py        # Debug logging (optional)
│   ├── routes.py              # FastAPI routes
│   ├── pages.py               # HTML page rendering
│   ├── database.py            # User system database
│   ├── user_manager.py        # User management and OAuth2
│   ├── token_allocator.py     # Smart token allocation
│   └── health_checker.py      # Token health checking
│
├── data/                      # Data directory (auto-created)
│   └── users.db               # User database
│
├── tests/                     # Tests
│   ├── unit/                  # Unit tests
│   └── integration/           # Integration tests
│
└── debug_logs/                # Debug logs (generated when enabled)
```

---

## 🛡️ Admin Dashboard

KiroGate provides a hidden admin dashboard for monitoring and managing the service.

### Access

```
/admin/login  → Login page
/admin        → Admin panel (requires login)
/admin/logout → Logout
```

> **Note**: Admin pages are not shown in navigation menus or Swagger documentation.

### Features

| Feature | Description |
|---------|-------------|
| 📊 **Overview Panel** | Site status, token status, total requests, success rate, average latency |
| 👥 **User Management** | View all users, search/sort/paginate, ban/unban users |
| 🎁 **Token Pool Management** | Manage donated tokens, toggle visibility, view success rate |
| 🌐 **IP Statistics** | Request source IPs, request counts, last access time |
| 🚫 **Blacklist Management** | Ban/unban IP addresses |
| 🔑 **Cache Management** | View and clear cached user tokens |
| ⚙️ **System Control** | Site toggle, refresh tokens, clear cache |

### Configuration

Configure in `.env` file:

```env
# Admin password (please set a strong password in production!)
ADMIN_PASSWORD="your-secure-password"

# Session signing key (please use a random string)
ADMIN_SECRET_KEY="your-random-secret-key"

# Session validity period (seconds), default 24 hours
ADMIN_SESSION_MAX_AGE=86400
```

### Docker Deployment

```bash
docker run -d -p 8000:8000 \
  -e PROXY_API_KEY="your-password" \
  -e ADMIN_PASSWORD="your-admin-password" \
  -e ADMIN_SECRET_KEY="your-random-secret" \
  -v kirogate_data:/app/data \
  --name kirogate kirogate
```

---

## 👥 User System

KiroGate supports user registration and login. Users can donate tokens and generate their own API keys.

### Login Methods

Two OAuth2 login methods are supported:

| Provider | Configuration | URL |
|----------|---------------|-----|
| **LinuxDo** | `OAUTH_CLIENT_ID`, `OAUTH_CLIENT_SECRET` | https://connect.linux.do |
| **GitHub** | `GITHUB_CLIENT_ID`, `GITHUB_CLIENT_SECRET` | https://github.com/settings/developers |

### Features

| Feature | Description |
|---------|-------------|
| 🔐 **Multiple Login Methods** | Supports LinuxDo and GitHub OAuth2 login |
| 🎁 **Token Donation** | Users can donate Refresh Tokens, choose public or private |
| 🔑 **API Key Generation** | Generate `sk-xxx` format API keys |
| 📊 **Usage Statistics** | View token success rate and usage count |
| 🌐 **Public Token Pool** | Public tokens available for all users to share |

### Configuration Example

```env
# LinuxDo OAuth2
OAUTH_CLIENT_ID="your-linuxdo-client-id"
OAUTH_CLIENT_SECRET="your-linuxdo-client-secret"
OAUTH_REDIRECT_URI="https://your-domain.com/oauth2/callback"

# GitHub OAuth2
GITHUB_CLIENT_ID="your-github-client-id"
GITHUB_CLIENT_SECRET="your-github-client-secret"
GITHUB_REDIRECT_URI="https://your-domain.com/oauth2/github/callback"

# User system security configuration
USER_SESSION_SECRET="your-random-secret-key"
TOKEN_ENCRYPT_KEY="your-32-byte-encrypt-key-here!!"
```

### User Endpoints

| Endpoint | Description |
|----------|-------------|
| `/login` | Login selection page |
| `/user` | User center (token management, API key management) |
| `/tokens` | Public token pool |
| `/oauth2/logout` | Logout |

### Using API Keys

User-generated `sk-xxx` format API keys can be used directly for API calls:

```bash
# OpenAI format
curl http://localhost:8000/v1/chat/completions \
  -H "Authorization: Bearer sk-your-api-key" \
  -H "Content-Type: application/json" \
  -d '{"model": "claude-sonnet-4-5", "messages": [{"role": "user", "content": "Hello"}]}'

# Anthropic format
curl http://localhost:8000/v1/messages \
  -H "x-api-key: sk-your-api-key" \
  -H "Content-Type: application/json" \
  -d '{"model": "claude-sonnet-4-5", "max_tokens": 1024, "messages": [{"role": "user", "content": "Hello"}]}'
```

---

## 🔧 Debugging

Debug logging is **disabled** by default. To enable, add to `.env`:

```env
# Debug log mode:
# - off: Disabled (default)
# - errors: Only save logs for failed requests (4xx, 5xx) - recommended for troubleshooting
# - all: Save logs for all requests (overwrites on each request)
DEBUG_MODE=errors
```

### Debug Modes

| Mode | Description | Use Case |
|------|-------------|----------|
| `off` | Disabled (default) | Production |
| `errors` | Only save failed request logs | **Recommended for troubleshooting** |
| `all` | Save all request logs | Development/debugging |

### Debug Files

When enabled, request logs are saved in `debug_logs/` folder:

| File | Description |
|------|-------------|
| `request_body.json` | Client request (OpenAI format) |
| `kiro_request_body.json` | Request sent to Kiro API |
| `response_stream_raw.txt` | Raw response stream from Kiro |
| `response_stream_modified.txt` | Converted response stream |
| `app_logs.txt` | Application logs |
| `error_info.json` | Error details (only on errors) |

---

## 🧪 Testing

```bash
# Run all tests
pytest

# Run only unit tests
pytest tests/unit/

# Run with coverage
pytest --cov=kiro_gateway
```

---

## 📜 License

This project is licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)**.

This means:
- ✅ You can use, modify, and distribute this software
- ✅ You can use it for commercial purposes
- ⚠️ You **must disclose source code** when distributing the software
- ⚠️ **Network use counts as distribution** — if you run a modified version of the server and let others interact with it, you must provide them with the source code
- ⚠️ Modified versions must use the same license

See the [LICENSE](LICENSE) file for the full license text.

---

## 🙏 Acknowledgments

This project is based on [kiro-openai-gateway](https://github.com/Jwadow/kiro-openai-gateway). Thanks to the original author [@Jwadow](https://github.com/jwadow) for their contribution.

---

## ⚠️ Disclaimer

This project is not affiliated with, endorsed by, or sponsored by Amazon Web Services (AWS), Anthropic, or Kiro IDE. Use at your own risk and comply with the terms of service of the relevant APIs.

---

<div align="center">

**[⬆ Back to Top](#kirogate)**

</div>
