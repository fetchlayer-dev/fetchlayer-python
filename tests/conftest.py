from __future__ import annotations

from collections.abc import Iterator

import pytest

from fetchlayer import AsyncFetchLayer, FetchLayer

BASE = "https://api.fetchlayer.dev"


@pytest.fixture(autouse=True)
def _no_sleep(monkeypatch: pytest.MonkeyPatch) -> list[float]:
    """Record retry waits instead of sleeping."""
    waits: list[float] = []

    async def fake_async_sleep(s: float) -> None:
        waits.append(s)

    monkeypatch.setattr("fetchlayer._client.time.sleep", waits.append)
    monkeypatch.setattr("fetchlayer._client.asyncio.sleep", fake_async_sleep)
    return waits


@pytest.fixture
def waits(_no_sleep: list[float]) -> list[float]:
    return _no_sleep


@pytest.fixture
def client() -> Iterator[FetchLayer]:
    with FetchLayer(api_key="ss-test-key") as c:
        yield c


@pytest.fixture
def aclient() -> AsyncFetchLayer:
    return AsyncFetchLayer(api_key="ss-test-key")
