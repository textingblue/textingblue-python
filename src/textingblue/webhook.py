"""Utilities for verifying and parsing incoming webhook events.

Usage::

    from textingblue.webhook import verify_signature, construct_event

    is_valid = verify_signature(payload, signature, secret)
    event = construct_event(payload, signature, secret)
"""

from __future__ import annotations

import hashlib
import hmac
import json
from typing import Any, Dict, Union

from textingblue.errors import SignatureVerificationError


def verify_signature(
    payload: Union[bytes, str],
    signature: str,
    secret: str,
) -> bool:
    """Verify a webhook signature.

    Args:
        payload: The raw request body (bytes or string).
        signature: The ``x-textingblue-signature`` header value.
        secret: Your webhook signing secret.

    Returns:
        ``True`` if the signature is valid, ``False`` otherwise.
    """
    if isinstance(payload, str):
        payload = payload.encode("utf-8")
    expected = "sha256=" + hmac.new(
        secret.encode("utf-8"), payload, hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(signature, expected)


def construct_event(
    payload: Union[bytes, str],
    signature: str,
    secret: str,
) -> Dict[str, Any]:
    """Verify a webhook signature and parse the event payload.

    Args:
        payload: The raw request body (bytes or string).
        signature: The ``x-textingblue-signature`` header value.
        secret: Your webhook signing secret.

    Returns:
        The parsed event payload as a dictionary.

    Raises:
        SignatureVerificationError: If the signature does not match.
    """
    if not verify_signature(payload, signature, secret):
        raise SignatureVerificationError(
            "Webhook signature verification failed"
        )
    if isinstance(payload, bytes):
        payload = payload.decode("utf-8")
    return json.loads(payload)
