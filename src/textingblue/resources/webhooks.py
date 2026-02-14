from __future__ import annotations

from typing import TYPE_CHECKING, Any, Dict, List, Optional

if TYPE_CHECKING:
    from textingblue.client import TextingBlue


class Webhooks:
    """Interact with the Webhooks API.

    Usage::

        wh = client.webhooks.create(url="https://...", events=["message.received"])
        webhooks = client.webhooks.list()
        single = client.webhooks.get("wh_xxx")
        client.webhooks.update("wh_xxx", active=False)
        client.webhooks.delete("wh_xxx")
    """

    def __init__(self, client: TextingBlue):
        self._client = client

    def create(
        self,
        *,
        url: str,
        events: List[str],
        phone_number: Optional[str] = None,
    ) -> Any:
        """Create a webhook endpoint.

        Args:
            url: The URL to receive webhook events.
            events: List of event types to subscribe to.
            phone_number: Optional phone number to scope events to.

        Returns:
            The created WebhookWithSecret object (includes the signing secret).
        """
        body: Dict[str, Any] = {"url": url, "events": events}
        if phone_number is not None:
            body["phone_number"] = phone_number
        return self._client._request("POST", "/webhooks", json=body)

    def list(self) -> Any:
        """List all webhooks on the account.

        Returns:
            A list of Webhook objects.
        """
        return self._client._request("GET", "/webhooks")

    def get(self, webhook_id: str) -> Any:
        """Retrieve a single webhook by ID.

        Args:
            webhook_id: The webhook ID (e.g. ``"wh_xxx"``).

        Returns:
            The Webhook object.
        """
        return self._client._request("GET", f"/webhooks/{webhook_id}")

    def update(
        self,
        webhook_id: str,
        *,
        url: Optional[str] = None,
        events: Optional[List[str]] = None,
        active: Optional[bool] = None,
    ) -> Any:
        """Update a webhook endpoint.

        Args:
            webhook_id: The webhook ID to update.
            url: New URL for the webhook.
            events: New list of event types.
            active: Enable or disable the webhook.

        Returns:
            The updated Webhook object.
        """
        body: Dict[str, Any] = {}
        if url is not None:
            body["url"] = url
        if events is not None:
            body["events"] = events
        if active is not None:
            body["active"] = active
        return self._client._request(
            "PUT", f"/webhooks/{webhook_id}", json=body
        )

    def delete(self, webhook_id: str) -> Any:
        """Delete a webhook endpoint.

        Args:
            webhook_id: The webhook ID to delete.

        Returns:
            Confirmation of deletion.
        """
        return self._client._request(
            "DELETE", f"/webhooks/{webhook_id}"
        )
