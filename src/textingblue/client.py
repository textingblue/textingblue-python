from __future__ import annotations

from typing import Any, Dict, Optional

import httpx

from textingblue.errors import (
    ApiError,
    AuthenticationError,
    NotFoundError,
    RateLimitError,
)
from textingblue.resources.messages import Messages
from textingblue.resources.numbers import Numbers
from textingblue.resources.webhooks import Webhooks


class TextingBlue:
    """Official Python client for the Texting Blue API.

    Usage::

        from textingblue import TextingBlue

        client = TextingBlue("tb_live_xxx")
        msg = client.messages.send(to="+1...", from_="+1...", content="Hello")
    """

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str = "https://api.texting.blue/v1",
        timeout: float = 30.0,
    ):
        self._api_key = api_key
        self._base_url = base_url.rstrip("/")
        self._client = httpx.Client(
            base_url=self._base_url,
            headers={"x-api-key": self._api_key},
            timeout=timeout,
        )

        self.messages = Messages(self)
        self.numbers = Numbers(self)
        self.webhooks = Webhooks(self)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _request(
        self,
        method: str,
        path: str,
        *,
        json: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
    ) -> Any:
        response = self._client.request(
            method, path, json=json, params=params
        )
        if not response.is_success:
            self._handle_error(response)
        return response.json()

    def _handle_error(self, response: httpx.Response) -> None:
        try:
            body = response.json()
            error = body.get("error", {})
            code: str = error.get("code", "unknown")
            message: str = error.get("message", "Unknown error")
            param: Optional[str] = error.get("param")
        except Exception:
            raise ApiError(response.status_code, "unknown", response.text)

        if response.status_code == 401:
            raise AuthenticationError(message)
        if response.status_code == 429:
            retry_after_raw = response.headers.get("retry-after")
            retry_after = (
                int(retry_after_raw) if retry_after_raw else None
            )
            raise RateLimitError(message, retry_after)
        if response.status_code == 404:
            raise NotFoundError(message)
        raise ApiError(response.status_code, code, message, param)

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def close(self) -> None:
        """Close the underlying HTTP client."""
        self._client.close()

    def __enter__(self) -> "TextingBlue":
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()
