from __future__ import annotations

from typing import Optional


class TextingBlueError(Exception):
    """Base error for all Texting Blue SDK errors."""

    pass


class ApiError(TextingBlueError):
    """API returned an error response."""

    def __init__(
        self,
        status: int,
        code: str,
        message: str,
        param: Optional[str] = None,
    ):
        self.status = status
        self.code = code
        self.message = message
        self.param = param
        super().__init__(message)


class AuthenticationError(ApiError):
    """401 Unauthorized."""

    def __init__(self, message: str = "Missing or invalid API key"):
        super().__init__(401, "unauthorized", message)


class RateLimitError(ApiError):
    """429 Too Many Requests."""

    def __init__(
        self, message: str, retry_after: Optional[int] = None
    ):
        super().__init__(429, "rate_limited", message)
        self.retry_after = retry_after


class NotFoundError(ApiError):
    """404 Not Found."""

    def __init__(self, message: str = "Resource not found"):
        super().__init__(404, "not_found", message)


class SignatureVerificationError(TextingBlueError):
    """Webhook signature verification failed."""

    pass
