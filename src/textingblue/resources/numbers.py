from __future__ import annotations

from typing import TYPE_CHECKING, Any, Dict, Optional

if TYPE_CHECKING:
    from textingblue.client import TextingBlue


class Numbers:
    """Interact with the Numbers API.

    Usage::

        numbers = client.numbers.list()
        number = client.numbers.get("num_xxx")
        client.numbers.update("num_xxx", label="Support")
        client.numbers.delete("num_xxx")
    """

    def __init__(self, client: TextingBlue):
        self._client = client

    def list(self) -> Any:
        """List all phone numbers on the account.

        Returns:
            A list of PhoneNumber objects.
        """
        return self._client._request("GET", "/numbers")

    def get(self, number_id: str) -> Any:
        """Retrieve a single phone number by ID.

        Args:
            number_id: The number ID (e.g. ``"num_xxx"``).

        Returns:
            The PhoneNumber object.
        """
        return self._client._request("GET", f"/numbers/{number_id}")

    def update(
        self,
        number_id: str,
        *,
        label: Optional[str] = None,
        status: Optional[str] = None,
    ) -> Any:
        """Update a phone number.

        Args:
            number_id: The number ID to update.
            label: New display label for the number.
            status: New status (``"active"`` or ``"paused"``).

        Returns:
            The updated PhoneNumber object.
        """
        body: Dict[str, Any] = {}
        if label is not None:
            body["label"] = label
        if status is not None:
            body["status"] = status
        return self._client._request(
            "PUT", f"/numbers/{number_id}", json=body
        )

    def delete(self, number_id: str) -> Any:
        """Delete a phone number.

        Args:
            number_id: The number ID to delete.

        Returns:
            Confirmation of deletion.
        """
        return self._client._request(
            "DELETE", f"/numbers/{number_id}"
        )
