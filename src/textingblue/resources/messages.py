from __future__ import annotations

from typing import TYPE_CHECKING, Any, Dict, Optional

if TYPE_CHECKING:
    from textingblue.client import TextingBlue


class Messages:
    """Interact with the Messages API.

    Usage::

        msg = client.messages.send(to="+1...", from_="+1...", content="Hi")
        messages = client.messages.list(limit=10)
        single = client.messages.get("msg_xxx")
    """

    def __init__(self, client: TextingBlue):
        self._client = client

    def send(
        self,
        *,
        to: str,
        from_: str,
        content: str,
        media_url: Optional[str] = None,
    ) -> Any:
        """Send a message.

        Args:
            to: Recipient phone number in E.164 format.
            from_: Sender phone number in E.164 format.
            content: Message text content.
            media_url: Optional URL of media to attach.

        Returns:
            The created Message object.
        """
        body: Dict[str, Any] = {
            "to": to,
            "from": from_,
            "content": content,
        }
        if media_url is not None:
            body["media_url"] = media_url
        return self._client._request("POST", "/messages/send", json=body)

    def list(
        self,
        *,
        from_: Optional[str] = None,
        to: Optional[str] = None,
        status: Optional[str] = None,
        direction: Optional[str] = None,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> Any:
        """List messages with optional filters.

        Args:
            from_: Filter by sender number.
            to: Filter by recipient number.
            status: Filter by message status.
            direction: Filter by direction (inbound/outbound).
            limit: Maximum number of messages to return.
            cursor: Pagination cursor from a previous response.

        Returns:
            A MessageList object with messages, cursor, and has_more.
        """
        params: Dict[str, Any] = {}
        if from_ is not None:
            params["from"] = from_
        if to is not None:
            params["to"] = to
        if status is not None:
            params["status"] = status
        if direction is not None:
            params["direction"] = direction
        if limit is not None:
            params["limit"] = limit
        if cursor is not None:
            params["cursor"] = cursor
        return self._client._request("GET", "/messages", params=params)

    def get(self, message_id: str) -> Any:
        """Retrieve a single message by ID.

        Args:
            message_id: The message ID (e.g. ``"msg_xxx"``).

        Returns:
            The Message object.
        """
        return self._client._request("GET", f"/messages/{message_id}")
