"""Base classes of the generated platform resources."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, AsyncIterator, Iterator, List, Mapping, Optional, Type, TypeVar

from ._models import FetchLayerModel

if TYPE_CHECKING:
    from ._client import AsyncFetchLayer, FetchLayer

M = TypeVar("M", bound=FetchLayerModel)


class SyncResource:
    def __init__(self, client: FetchLayer) -> None:
        self._client = client

    def __repr__(self) -> str:
        return f"<{type(self).__name__} endpoints>"

    def _post(
        self,
        path: str,
        *,
        body: Mapping[str, Any],
        extra_body: Optional[Mapping[str, Any]],
        cast_to: Type[M],
        timeout: Optional[float],
    ) -> M:
        return self._client._post(path, body=body, extra_body=extra_body, cast_to=cast_to, timeout=timeout)

    def _get(self, path: str, *, params: Mapping[str, Any], cast_to: Type[M], timeout: Optional[float]) -> M:
        return self._client._get(path, params=params, cast_to=cast_to, timeout=timeout)

    def _get_bytes(
        self, path: str, *, params: Mapping[str, Any], headers: Mapping[str, Any], timeout: Optional[float]
    ) -> bytes:
        return self._client._get_bytes(path, params=params, headers=headers, timeout=timeout)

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
        return self._client._paginate(
            path,
            body=body,
            extra_body=extra_body,
            cast_to=cast_to,
            cursor_param=cursor_param,
            cursor_path=cursor_path,
            start_cursor=start_cursor,
            max_pages=max_pages,
            timeout=timeout,
        )


class AsyncResource:
    def __init__(self, client: AsyncFetchLayer) -> None:
        self._client = client

    def __repr__(self) -> str:
        return f"<{type(self).__name__} endpoints>"

    async def _post(
        self,
        path: str,
        *,
        body: Mapping[str, Any],
        extra_body: Optional[Mapping[str, Any]],
        cast_to: Type[M],
        timeout: Optional[float],
    ) -> M:
        return await self._client._post(path, body=body, extra_body=extra_body, cast_to=cast_to, timeout=timeout)

    async def _get(self, path: str, *, params: Mapping[str, Any], cast_to: Type[M], timeout: Optional[float]) -> M:
        return await self._client._get(path, params=params, cast_to=cast_to, timeout=timeout)

    async def _get_bytes(
        self, path: str, *, params: Mapping[str, Any], headers: Mapping[str, Any], timeout: Optional[float]
    ) -> bytes:
        return await self._client._get_bytes(path, params=params, headers=headers, timeout=timeout)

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
    ) -> AsyncIterator[M]:
        return self._client._paginate(
            path,
            body=body,
            extra_body=extra_body,
            cast_to=cast_to,
            cursor_param=cursor_param,
            cursor_path=cursor_path,
            start_cursor=start_cursor,
            max_pages=max_pages,
            timeout=timeout,
        )
