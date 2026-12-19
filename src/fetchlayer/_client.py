"""The FetchLayer clients: :class:`FetchLayer` (sync) and :class:`AsyncFetchLayer` (asyncio)."""

from __future__ import annotations

import asyncio
import importlib
import json
import os
import platform as _platform
import random
import time
from typing import (
    Any,
    AsyncIterator,
    Dict,
    Iterator,
    List,
    Mapping,
    Optional,
    Type,
    TypeVar,
    Union,
)
from urllib.parse import parse_qs, urlparse

import httpx

from ._errors import APIConnectionError, APIError, APITimeoutError, FetchLayerError, make_error
from ._models import FetchLayerModel
from ._platform_attrs import _AsyncPlatforms, _SyncPlatforms
from ._platforms import PLATFORMS
from ._version import __version__

__all__ = ["FetchLayer", "AsyncFetchLayer", "DEFAULT_BASE_URL", "DEFAULT_TIMEOUT", "DEFAULT_MAX_RETRIES"]

DEFAULT_BASE_URL = "https://api.fetchlayer.dev"
DEFAULT_TIMEOUT = 180.0
DEFAULT_MAX_RETRIES = 3
MAX_RETRY_WAIT = 60.0
RETRY_STATUSES = frozenset({429, 502, 503, 504})

M = TypeVar("M", bound=FetchLayerModel)
_ATTRS = {p[0]: p for p in PLATFORMS}


def _strip(body: Mapping[str, Any], extra: Optional[Mapping[str, Any]] = None) -> Dict[str, Any]:
    out = {k: v for k, v in body.items() if v is not None}
    if extra:
        out.update(extra)
    return out


def _dig(data: Any, path: List[str]) -> Any:
    for key in path:
        if not isinstance(data, dict):
            return None
        data = data.get(key)
    return data


def next_cursor(data: Any, cursor_param: str, cursor_path: List[str], previous: Optional[str]) -> Optional[str]:
    """The cursor for the next page, or None when the list has ended."""
    if not isinstance(data, dict):
        return None
    partial = data.get("partial") is True
    for flag in ("hasMore", "hasNextPage"):
        if data.get(flag) is False and not partial:
            return None
    value = _dig(data, cursor_path)
    if cursor_path[-1] == "nextPageUrl" and isinstance(value, str):
        found = parse_qs(urlparse(value).query).get(cursor_param)
        value = found[0] if found else None
    if not isinstance(value, str) or not value or value == previous:
        return None
    return value


class _BaseClient:
    def __init__(
        self,
        *,
        api_key: Optional[str],
        base_url: Optional[str],
        timeout: float,
        max_retries: int,
        default_headers: Optional[Mapping[str, str]],
    ) -> None:
        key = api_key if api_key is not None else os.environ.get("FETCHLAYER_API_KEY")
        if not key:
            raise FetchLayerError(
                "No API key: pass api_key=... or set the FETCHLAYER_API_KEY environment variable. "
                "Get a key at https://fetchlayer.dev/signin"
            )
        self.api_key = key
        self.base_url = (base_url or os.environ.get("FETCHLAYER_BASE_URL") or DEFAULT_BASE_URL).rstrip("/")
        self.timeout = timeout
        self.max_retries = max_retries
        self._headers = {
            "Authorization": f"Bearer {key}",
            "Accept": "application/json",
            "User-Agent": f"fetchlayer-python/{__version__} (Python {_platform.python_version()})",
            **(default_headers or {}),
        }
        self._resources: Dict[str, Any] = {}

    def __repr__(self) -> str:
        return f"{type(self).__name__}(base_url={self.base_url!r})"

    def _resource(self, name: str, is_async: bool) -> Any:
        if name not in self._resources:
            spec = _ATTRS.get(name)
            if spec is None:
                raise AttributeError(f"{type(self).__name__!s} has no platform {name!r}")
            mod = importlib.import_module(f"fetchlayer.resources.{spec[0]}")
            cls = getattr(mod, ("Async" if is_async else "") + spec[2])
            self._resources[name] = cls(self)
        return self._resources[name]

    def _http_timeout(self, body: Optional[Mapping[str, Any]], timeout: Optional[float]) -> float:
        if timeout is not None:
            return timeout
        t = self.timeout
        ms = body.get("timeoutMs") if body else None
        if isinstance(ms, (int, float)) and ms > 0:
            # The API answers before timeoutMs runs out; leave room for the network.
            t = max(t, ms / 1000.0 + 10.0)
        return t

    def _retry_wait(self, attempt: int, err: Optional[APIError]) -> Optional[float]:
        """Seconds to wait before retry number ``attempt`` (1-based), or None to give up."""
        if attempt > self.max_retries:
            return None
        if err is not None:
            if err.status not in RETRY_STATUSES or not err.retryable:
                return None
            if err.retry_after is not None:
                return err.retry_after if err.retry_after <= MAX_RETRY_WAIT else None
        return min(8.0, 0.5 * 2 ** (attempt - 1)) * (0.75 + random.random() / 2)

    @staticmethod
    def _decode(resp: httpx.Response) -> Any:
        if not resp.content:
            return None
        try:
            return resp.json()
        except (json.JSONDecodeError, UnicodeDecodeError):
            return resp.text

    def _error(self, resp: httpx.Response) -> APIError:
        return make_error(resp.status_code, self._decode(resp), {k.lower(): v for k, v in resp.headers.items()})

    @staticmethod
    def _parse(cast_to: Type[M], data: Any, resp: httpx.Response) -> M:
        if not isinstance(data, dict):
            raise APIError(
                "Expected a JSON object from the API",
                status=resp.status_code,
                request_id=resp.headers.get("x-request-id"),
                body=data,
            )
        obj = cast_to.model_validate(data)
        obj._request_id = resp.headers.get("x-request-id")
        return obj


class FetchLayer(_BaseClient, _SyncPlatforms):
    """Synchronous FetchLayer client.

    Every platform is an attribute: ``client.reddit``, ``client.twitter``,
    ``client.google_maps``... (see ``fetchlayer.PLATFORMS``). Each endpoint is a
    method with typed keyword arguments that returns a typed model.

    Args:
        api_key: Your API key. Defaults to the ``FETCHLAYER_API_KEY`` environment variable.
        base_url: Defaults to ``https://api.fetchlayer.dev`` (or ``FETCHLAYER_BASE_URL``).
        timeout: HTTP timeout in seconds (default 180). A call that sends ``timeout_ms``
            waits at least that long plus 10 seconds.
        max_retries: Retries on 429/503 and network errors, honouring ``Retry-After`` (default 3).
        http_client: Your own ``httpx.Client`` (proxies, transports, event hooks...).
        default_headers: Extra headers sent with every request.

    Example::

        from fetchlayer import FetchLayer

        client = FetchLayer()  # reads FETCHLAYER_API_KEY
        page = client.reddit.search(query="python sdk", limit=5)
        for item in page.items or []:
            print(item.title)
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: Optional[str] = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        http_client: Optional[httpx.Client] = None,
        default_headers: Optional[Mapping[str, str]] = None,
    ) -> None:
        super().__init__(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            default_headers=default_headers,
        )
        self._owns_client = http_client is None
        self._client = http_client or httpx.Client(timeout=timeout, follow_redirects=True)

    def __getattr__(self, name: str) -> Any:
        if name.startswith("_"):
            raise AttributeError(name)
        return self._resource(name, is_async=False)

    def __enter__(self) -> FetchLayer:
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()

    def close(self) -> None:
        """Close the HTTP connection pool (if this client created it)."""
        if self._owns_client:
            self._client.close()

    def request(
        self,
        method: str,
        path: str,
        *,
        body: Optional[Mapping[str, Any]] = None,
        params: Optional[Mapping[str, Any]] = None,
        headers: Optional[Mapping[str, str]] = None,
        timeout: Optional[float] = None,
    ) -> httpx.Response:
        """Send a request with auth and retries; raise :class:`APIError` on an error status.

        Use it for endpoints newer than this SDK: ``client.request("POST", "/reddit/search", body={...}).json()``.
        """
        url = path if path.startswith("http") else f"{self.base_url}/{path.lstrip('/')}"
        hdrs = {**self._headers, **(headers or {})}
        t = self._http_timeout(body, timeout)
        q = {k: v for k, v in (params or {}).items() if v is not None}
        attempt = 0
        while True:
            attempt += 1
            try:
                resp = self._client.request(
                    method, url, json=dict(body) if body is not None else None, params=q, headers=hdrs, timeout=t
                )
            except httpx.TimeoutException as e:
                wait = self._retry_wait(attempt, None)
                if wait is None:
                    raise APITimeoutError(f"Request timed out after {t:g}s: {method} {path}") from e
                time.sleep(wait)
                continue
            except httpx.TransportError as e:
                wait = self._retry_wait(attempt, None)
                if wait is None:
                    raise APIConnectionError(f"Could not reach the FetchLayer API: {e}") from e
                time.sleep(wait)
                continue
            if resp.status_code < 400:
                return resp
            err = self._error(resp)
            wait = self._retry_wait(attempt, err)
            if wait is None:
                raise err
            time.sleep(wait)

    # Used by the generated resources.
    def _post(
        self,
        path: str,
        *,
        body: Mapping[str, Any],
        extra_body: Optional[Mapping[str, Any]],
        cast_to: Type[M],
        timeout: Optional[float],
    ) -> M:
        resp = self.request("POST", path, body=_strip(body, extra_body), timeout=timeout)
        return self._parse(cast_to, self._decode(resp), resp)

    def _get(self, path: str, *, params: Mapping[str, Any], cast_to: Type[M], timeout: Optional[float]) -> M:
        resp = self.request("GET", path, params=params, timeout=timeout)
        return self._parse(cast_to, self._decode(resp), resp)

    def _get_bytes(
        self, path: str, *, params: Mapping[str, Any], headers: Mapping[str, Any], timeout: Optional[float]
    ) -> bytes:
        h = {k: str(v) for k, v in headers.items() if v is not None}
        h["Accept"] = "*/*"
        return self.request("GET", path, params=params, headers=h, timeout=timeout).content

    def _paginate(
        self,
        path: str,
        *,
        body: Mapping[str, Any],
        extra_body: Optional[Mapping[str, Any]],
        cast_to: Type[M],
        cursor_param: str,
        cursor_path: List[str],
        start_cursor: Optional[str],
        max_pages: Optional[int],
        timeout: Optional[float],
    ) -> Iterator[M]:
        cursor = start_cursor
        pages = 0
        while True:
            payload = _strip({**body, cursor_param: cursor}, extra_body)
            resp = self.request("POST", path, body=payload, timeout=timeout)
            data = self._decode(resp)
            yield self._parse(cast_to, data, resp)
            pages += 1
            if max_pages is not None and pages >= max_pages:
                return
            cursor = next_cursor(data, cursor_param, cursor_path, cursor)
            if cursor is None:
                return


class AsyncFetchLayer(_BaseClient, _AsyncPlatforms):
    """Asynchronous (asyncio) FetchLayer client; same API as :class:`FetchLayer`, with ``await``.

    Example::

        import asyncio
        from fetchlayer import AsyncFetchLayer

        async def main() -> None:
            async with AsyncFetchLayer() as client:
                profile = await client.twitter.user_profile_details(username="nasa")
                print(profile)

        asyncio.run(main())
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: Optional[str] = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        http_client: Optional[httpx.AsyncClient] = None,
        default_headers: Optional[Mapping[str, str]] = None,
    ) -> None:
        super().__init__(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            default_headers=default_headers,
        )
        self._owns_client = http_client is None
        self._client = http_client or httpx.AsyncClient(timeout=timeout, follow_redirects=True)

    def __getattr__(self, name: str) -> Any:
        if name.startswith("_"):
            raise AttributeError(name)
        return self._resource(name, is_async=True)

    async def __aenter__(self) -> AsyncFetchLayer:
        return self

    async def __aexit__(self, *exc: Any) -> None:
        await self.close()

    async def close(self) -> None:
        """Close the HTTP connection pool (if this client created it)."""
        if self._owns_client:
            await self._client.aclose()

    async def request(
        self,
        method: str,
        path: str,
        *,
        body: Optional[Mapping[str, Any]] = None,
        params: Optional[Mapping[str, Any]] = None,
        headers: Optional[Mapping[str, str]] = None,
        timeout: Optional[float] = None,
    ) -> httpx.Response:
        """Async version of :meth:`FetchLayer.request`."""
        url = path if path.startswith("http") else f"{self.base_url}/{path.lstrip('/')}"
        hdrs = {**self._headers, **(headers or {})}
        t = self._http_timeout(body, timeout)
        q = {k: v for k, v in (params or {}).items() if v is not None}
        attempt = 0
        while True:
            attempt += 1
            try:
                resp = await self._client.request(
                    method, url, json=dict(body) if body is not None else None, params=q, headers=hdrs, timeout=t
                )
            except httpx.TimeoutException as e:
                wait = self._retry_wait(attempt, None)
                if wait is None:
                    raise APITimeoutError(f"Request timed out after {t:g}s: {method} {path}") from e
                await asyncio.sleep(wait)
                continue
            except httpx.TransportError as e:
                wait = self._retry_wait(attempt, None)
                if wait is None:
                    raise APIConnectionError(f"Could not reach the FetchLayer API: {e}") from e
                await asyncio.sleep(wait)
                continue
            if resp.status_code < 400:
                return resp
            err = self._error(resp)
            wait = self._retry_wait(attempt, err)
            if wait is None:
                raise err
            await asyncio.sleep(wait)

    async def _post(
        self,
        path: str,
        *,
        body: Mapping[str, Any],
        extra_body: Optional[Mapping[str, Any]],
        cast_to: Type[M],
        timeout: Optional[float],
    ) -> M:
        resp = await self.request("POST", path, body=_strip(body, extra_body), timeout=timeout)
        return self._parse(cast_to, self._decode(resp), resp)

    async def _get(self, path: str, *, params: Mapping[str, Any], cast_to: Type[M], timeout: Optional[float]) -> M:
        resp = await self.request("GET", path, params=params, timeout=timeout)
        return self._parse(cast_to, self._decode(resp), resp)

    async def _get_bytes(
        self, path: str, *, params: Mapping[str, Any], headers: Mapping[str, Any], timeout: Optional[float]
    ) -> bytes:
        h = {k: str(v) for k, v in headers.items() if v is not None}
        h["Accept"] = "*/*"
        return (await self.request("GET", path, params=params, headers=h, timeout=timeout)).content

    async def _paginate(
        self,
        path: str,
        *,
        body: Mapping[str, Any],
        extra_body: Optional[Mapping[str, Any]],
        cast_to: Type[M],
        cursor_param: str,
        cursor_path: List[str],
        start_cursor: Optional[str],
        max_pages: Optional[int],
        timeout: Optional[float],
    ) -> AsyncIterator[M]:
        cursor = start_cursor
        pages = 0
        while True:
            payload = _strip({**body, cursor_param: cursor}, extra_body)
            resp = await self.request("POST", path, body=payload, timeout=timeout)
            data = self._decode(resp)
            yield self._parse(cast_to, data, resp)
            pages += 1
            if max_pages is not None and pages >= max_pages:
                return
            cursor = next_cursor(data, cursor_param, cursor_path, cursor)
            if cursor is None:
                return


Client = Union[FetchLayer, AsyncFetchLayer]
