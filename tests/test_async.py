from __future__ import annotations

import json

import httpx
import pytest
import respx

from fetchlayer import AsyncFetchLayer, ServiceUnavailableError

from .conftest import BASE


@respx.mock
async def test_async_call_and_retry(aclient: AsyncFetchLayer, waits: list[float]) -> None:
    respx.post(f"{BASE}/youtube/video").mock(
        side_effect=[
            httpx.Response(
                503, headers={"Retry-After": "1"}, json={"error": "x", "code": "results_not_ready", "retryable": True}
            ),
            httpx.Response(200, json={"title": "Hello"}),
        ]
    )
    async with aclient:
        video = await aclient.youtube.video(video="dQw4w9WgXcQ")
    assert video["title"] == "Hello"
    assert waits == [1.0]


@respx.mock
async def test_async_errors(aclient: AsyncFetchLayer) -> None:
    respx.post(f"{BASE}/youtube/video").mock(
        return_value=httpx.Response(503, json={"error": "x", "code": "temporarily_unavailable", "retryable": True})
    )
    with pytest.raises(ServiceUnavailableError):
        await aclient.youtube.video(video="x")


@respx.mock
async def test_async_pagination(aclient: AsyncFetchLayer) -> None:
    route = respx.post(f"{BASE}/twitter/followers").mock(
        side_effect=[
            httpx.Response(200, json={"profiles": [{"handle": "a"}], "nextCursor": "c", "hasMore": True}),
            httpx.Response(200, json={"profiles": [{"handle": "b"}], "nextCursor": None, "hasMore": False}),
            httpx.Response(200, json={"profiles": [], "nextCursor": "z", "hasMore": True}),
        ]
    )
    names = [p.handle async for p in aclient.twitter.followers_items(handle="nasa")]
    assert names == ["a", "b"]
    assert json.loads(route.calls[1].request.content)["cursor"] == "c"
    pages = [p async for p in aclient.twitter.followers_pages(handle="nasa", max_pages=1)]
    assert len(pages) == 1
    await aclient.close()
