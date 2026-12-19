"""Typed exceptions. Every API error carries the API's ``code``, ``retryable`` flag and request id."""

from __future__ import annotations

from typing import Any, Dict, List, Optional

__all__ = [
    "FetchLayerError",
    "APIConnectionError",
    "APITimeoutError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "PermissionDeniedError",
    "NotFoundError",
    "RateLimitError",
    "InternalServerError",
    "ServiceUnavailableError",
]


class FetchLayerError(Exception):
    """Base class of every exception this SDK raises."""


class APIConnectionError(FetchLayerError):
    """The API could not be reached (DNS, TLS, connection reset...)."""


class APITimeoutError(APIConnectionError):
    """The HTTP request timed out before the API answered."""


class APIError(FetchLayerError):
    """The API answered with an error status.

    Attributes:
        status: HTTP status code.
        code: Stable error kind, e.g. ``invalid_input``, ``insufficient_credits``,
            ``quota_exceeded``, ``accounts_unavailable``. Branch on this, not on the text.
        message: What went wrong, in words.
        retryable: Whether asking again can succeed.
        retry_after: Seconds the API asked you to wait (``Retry-After`` header), if any.
        request_id: The request's id (``X-Request-Id``); quote it when reporting a problem.
        missing: With ``invalid_input``: the parameters that were missing.
        body: The parsed error body (or raw text).
    """

    def __init__(
        self,
        message: str,
        *,
        status: int,
        code: Optional[str] = None,
        retryable: Optional[bool] = None,
        retry_after: Optional[float] = None,
        request_id: Optional[str] = None,
        missing: Optional[List[str]] = None,
        body: Any = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status = status
        self.code = code
        self.retryable = bool(retryable) if retryable is not None else status in (429, 500, 502, 503, 504)
        self.retry_after = retry_after
        self.request_id = request_id
        self.missing = missing or []
        self.body = body
        self.headers = headers or {}

    @property
    def status_code(self) -> int:
        """Alias of :attr:`status`."""
        return self.status

    def __str__(self) -> str:
        bits = [f"{self.status}"]
        if self.code:
            bits.append(self.code)
        s = f"[{' '.join(bits)}] {self.message}"
        if self.retry_after is not None:
            s += f" (retry after {self.retry_after:g}s)"
        if self.request_id:
            s += f" (request id {self.request_id})"
        return s

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(status={self.status!r}, code={self.code!r}, "
            f"retryable={self.retryable!r}, request_id={self.request_id!r})"
        )


class BadRequestError(APIError):
    """400: the request needs fixing; ``message`` names the field (``code`` is usually ``invalid_input``)."""


class AuthenticationError(APIError):
    """401: the API key is missing or not valid."""


class InsufficientCreditsError(APIError):
    """402: no credits, trial or monthly allowance left."""


class PermissionDeniedError(APIError):
    """403: this key or account is not allowed this request."""


class NotFoundError(APIError):
    """404: the requested item does not exist or is not public."""


class RateLimitError(APIError):
    """429: ``quota_exceeded`` (your account's quota) or ``spend_cap_reached`` (a team spending limit). Check ``retryable``."""


class InternalServerError(APIError):
    """5xx other than 503."""


class ServiceUnavailableError(APIError):
    """503: temporarily unavailable, time limit reached, or results not ready yet. Usually retryable."""


_BY_STATUS = {
    400: BadRequestError,
    401: AuthenticationError,
    402: InsufficientCreditsError,
    403: PermissionDeniedError,
    404: NotFoundError,
    429: RateLimitError,
    503: ServiceUnavailableError,
}


def parse_retry_after(value: Optional[str]) -> Optional[float]:
    if not value:
        return None
    try:
        return max(0.0, float(value))
    except ValueError:
        pass
    try:
        import datetime as _dt
        from email.utils import parsedate_to_datetime

        when = parsedate_to_datetime(value)
        return max(0.0, (when - _dt.datetime.now(when.tzinfo)).total_seconds())
    except (TypeError, ValueError, IndexError):
        return None


def make_error(status: int, body: Any, headers: Dict[str, str]) -> APIError:
    data = body if isinstance(body, dict) else {}
    message = data.get("error") or data.get("message") or (body if isinstance(body, str) and body else None)
    if not isinstance(message, str):
        message = f"HTTP {status}"
    cls = _BY_STATUS.get(status) or (InternalServerError if status >= 500 else APIError)
    retryable = data.get("retryable")
    return cls(
        message,
        status=status,
        code=data.get("code"),
        retryable=retryable if isinstance(retryable, bool) else None,
        retry_after=parse_retry_after(headers.get("retry-after")),
        request_id=data.get("requestId") or headers.get("x-request-id"),
        missing=data.get("missing") if isinstance(data.get("missing"), list) else None,
        body=body,
        headers=headers,
    )
