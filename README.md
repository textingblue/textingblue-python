# Texting Blue Python SDK

Official Python SDK for the [Texting Blue](https://texting.blue) API -- send and receive iMessages programmatically.

## Installation

```bash
pip install textingblue
```

## Quick Start

```python
from textingblue import TextingBlue

client = TextingBlue("tb_live_xxx")

# Send a message
msg = client.messages.send(
    to="+15551234567",
    from_="+15559876543",
    content="Hello from Texting Blue!",
)
print(msg["id"], msg["status"])

# List recent messages
result = client.messages.list(limit=10)
for m in result["messages"]:
    print(m["id"], m["from"], m["content"])

# Get a single message
msg = client.messages.get("msg_abc123")
```

## Available Resources

| Resource              | Methods                                     |
| --------------------- | ------------------------------------------- |
| `client.messages`     | `send()`, `list()`, `get()`                 |
| `client.numbers`      | `list()`, `get()`, `update()`, `delete()`   |
| `client.webhooks`     | `create()`, `list()`, `get()`, `update()`, `delete()` |

## Webhook Verification

```python
from textingblue.webhook import verify_signature, construct_event

# Verify a signature
is_valid = verify_signature(request_body, signature_header, webhook_secret)

# Verify and parse in one step
event = construct_event(request_body, signature_header, webhook_secret)
print(event["type"])  # e.g. "message.received"
```

## Error Handling

```python
from textingblue import TextingBlue, AuthenticationError, RateLimitError, NotFoundError, ApiError

client = TextingBlue("tb_live_xxx")

try:
    msg = client.messages.get("msg_nonexistent")
except AuthenticationError:
    print("Check your API key")
except NotFoundError:
    print("Message not found")
except RateLimitError as e:
    print(f"Rate limited. Retry after {e.retry_after}s")
except ApiError as e:
    print(f"API error {e.status}: {e.message}")
```

## Context Manager

The client can be used as a context manager to ensure the underlying HTTP connection is closed:

```python
with TextingBlue("tb_live_xxx") as client:
    client.messages.send(to="+15551234567", from_="+15559876543", content="Hi!")
```

## Configuration

```python
client = TextingBlue(
    "tb_live_xxx",
    base_url="https://api.texting.blue/v1",  # default
    timeout=30.0,                             # default, in seconds
)
```

## Other SDKs

- [Node.js](https://github.com/textingblue/textingblue-node) -- `npm install @textingblue/node`
- [PHP](https://github.com/textingblue/textingblue-php) -- `composer require textingblue/textingblue-php`

## Links

- [Homepage](https://texting.blue)
- [API Documentation](https://github.com/textingblue/imessage-api)
- [Full Docs](https://docs.texting.blue)

## License

MIT
