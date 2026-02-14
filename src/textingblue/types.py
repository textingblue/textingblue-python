from __future__ import annotations

from typing import List, Optional

from typing_extensions import Literal, TypedDict

MessageStatus = Literal[
    "queued", "polling", "sent", "delivered", "failed", "received"
]

MessageDirection = Literal["inbound", "outbound"]

NumberStatus = Literal["active", "paused"]

WebhookEvent = Literal[
    "message.received",
    "message.sent",
    "message.delivered",
    "message.failed",
]

# Use functional form for TypedDict because "from" is a Python keyword.

Message = TypedDict(
    "Message",
    {
        "id": str,
        "to": str,
        "from": str,
        "content": str,
        "media_url": Optional[str],
        "status": MessageStatus,
        "direction": MessageDirection,
        "error_code": Optional[str],
        "error_message": Optional[str],
        "created_at": str,
        "delivered_at": Optional[str],
    },
)

MessageList = TypedDict(
    "MessageList",
    {
        "messages": List[Message],
        "cursor": Optional[str],
        "has_more": bool,
    },
)

PhoneNumber = TypedDict(
    "PhoneNumber",
    {
        "id": str,
        "phone_number": str,
        "label": Optional[str],
        "status": NumberStatus,
        "verified": bool,
        "device_name": Optional[str],
        "last_seen_at": Optional[str],
        "messages_today": int,
        "created_at": str,
    },
)

Webhook = TypedDict(
    "Webhook",
    {
        "id": str,
        "url": str,
        "events": List[WebhookEvent],
        "phone_number": Optional[str],
        "active": bool,
        "failure_count": int,
        "last_triggered_at": Optional[str],
        "created_at": str,
    },
)


WebhookWithSecret = TypedDict(
    "WebhookWithSecret",
    {
        "id": str,
        "url": str,
        "events": List[WebhookEvent],
        "phone_number": Optional[str],
        "active": bool,
        "failure_count": int,
        "last_triggered_at": Optional[str],
        "created_at": str,
        "secret": str,
    },
)


WebhookEventPayload = TypedDict(
    "WebhookEventPayload",
    {
        "id": str,
        "type": str,
        "timestamp": str,
        "data": dict,
    },
)
