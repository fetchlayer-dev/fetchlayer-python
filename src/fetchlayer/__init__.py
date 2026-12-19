"""FetchLayer Python SDK: typed sync and async clients for the FetchLayer public-data API.

    from fetchlayer import FetchLayer
    client = FetchLayer()  # reads FETCHLAYER_API_KEY
    print(client.reddit.search(query="python", limit=3).items)

Docs: https://fetchlayer.dev/documentation
"""

from ._client import DEFAULT_BASE_URL, DEFAULT_MAX_RETRIES, DEFAULT_TIMEOUT, AsyncFetchLayer, FetchLayer
from ._errors import (
    APIConnectionError,
    APIError,
    APITimeoutError,
    AuthenticationError,
    BadRequestError,
    FetchLayerError,
    InsufficientCreditsError,
    InternalServerError,
    NotFoundError,
    PermissionDeniedError,
    RateLimitError,
    ServiceUnavailableError,
)
from ._models import FetchLayerModel, FetchLayerSchemaWarning
from ._platforms import PLATFORMS
from ._version import __version__

__all__ = [
    "FetchLayer",
    "AsyncFetchLayer",
    "FetchLayerModel",
    "FetchLayerSchemaWarning",
    "FetchLayerError",
    "APIError",
    "APIConnectionError",
    "APITimeoutError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "PermissionDeniedError",
    "NotFoundError",
    "RateLimitError",
    "InternalServerError",
    "ServiceUnavailableError",
    "PLATFORMS",
    "DEFAULT_BASE_URL",
    "DEFAULT_TIMEOUT",
    "DEFAULT_MAX_RETRIES",
    "__version__",
]
