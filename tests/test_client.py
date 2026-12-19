from __future__ import annotations

import json
import warnings

import httpx
import pytest
import respx

import fetchlayer
from fetchlayer import FetchLayer, FetchLayerError, FetchLayerSchemaWarning
from fetchlayer.models.twitter import TwitterSearchResponse, TwitterTweet

from .conftest import BASE


def test_requires_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("FETCHLAYER_API_KEY", raising=False)
    with pytest.raises(FetchLayerError, match="FETCHLAYER_API_KEY"):
        FetchLayer()


def test_reads_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("FETCHLAYER_API_KEY", "ss-env")
    monkeypatch.setenv("FETCHLAYER_BASE_URL", "https://example.test/")
    c = FetchLayer()
    assert c.api_key == "ss-env"
    assert c.base_url == "https://example.test"
    assert "ss-env" not in repr(c)


@respx.mock
def test_request_shape_and_parsing(client: FetchLayer) -> None:
    route = respx.post(f"{BASE}/twitter/search").mock(
        return_value=httpx.Response(
            200,
            headers={"X-Request-Id": "req-1"},
            json={
                "listingType": "twitter-search",
                "itemCount": 1,
                "nextCursor": "abc",
                "tweets": [{"id": "1", "text": "hi", "favoriteCount": 3, "brandNewField": {"x": 1}}],
                "newTopLevel": True,
            },
        )
    )
    page = client.twitter.search(query="python", from_="nasa", max_items=5, extra_body={"future": 1})
    sent = route.calls.last.request
    assert sent.headers["authorization"] == "Bearer ss-test-key"
    assert sent.headers["user-agent"].startswith(f"fetchlayer-python/{fetchlayer.__version__}")
    assert json.loads(sent.content) == {"query": "python", "from": "nasa", "maxItems": 5, "future": 1}

    assert isinstance(page, TwitterSearchResponse)
    assert page.request_id == "req-1"
    assert page.next_cursor == "abc"
    assert page.item_count == 1 and isinstance(page.item_count, int)
    tweet = page.tweets[0] if page.tweets else None
    assert isinstance(tweet, TwitterTweet)
    assert tweet.text == "hi"
    # API names work too, and unknown fields are kept.
    assert tweet["favoriteCount"] == 3
    assert tweet["brandNewField"] == {"x": 1}
    assert page.model_extra == {"newTopLevel": True}
    assert page.to_dict()["tweets"][0]["favoriteCount"] == 3


def test_lenient_types() -> None:
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        page = TwitterSearchResponse.model_validate({"itemCount": "many", "tweets": [{"id": 5}]})
    assert page.item_count == "many"  # type: ignore[comparison-overlap]  # kept, not rejected
    assert page.tweets is not None and page.tweets[0].id == 5  # type: ignore[comparison-overlap]
    assert any(issubclass(w.category, FetchLayerSchemaWarning) for w in caught)


@respx.mock
def test_timeout_ms_passes_through_and_extends_http_timeout(client: FetchLayer) -> None:
    route = respx.post(f"{BASE}/twitter/search").mock(return_value=httpx.Response(200, json={}))
    client.twitter.search(query="x", timeout_ms=300_000)
    req = route.calls.last.request
    assert json.loads(req.content)["timeoutMs"] == 300_000
    assert req.extensions["timeout"]["read"] == pytest.approx(310.0)

    client.twitter.search(query="x", timeout=5)
    assert route.calls.last.request.extensions["timeout"]["read"] == 5


@respx.mock
def test_get_endpoint_and_bytes(client: FetchLayer) -> None:
    respx.get(f"{BASE}/fetchlayer/me/credits").mock(return_value=httpx.Response(200, json={"credits": 12450}))
    assert client.account.credits().credits == 12450

    media = respx.get(f"{BASE}/tiktok/media").mock(return_value=httpx.Response(200, content=b"\x00mp4"))
    assert client.tiktok.media(video="123") == b"\x00mp4"
    assert media.calls.last.request.url.params["video"] == "123"


@respx.mock
def test_raw_request_escape_hatch(client: FetchLayer) -> None:
    respx.post(f"{BASE}/newplatform/thing").mock(return_value=httpx.Response(200, json={"ok": True}))
    assert client.request("POST", "/newplatform/thing", body={"a": 1}).json() == {"ok": True}


def test_every_platform_resolves(client: FetchLayer) -> None:
    assert len(fetchlayer.PLATFORMS) >= 40
    for attr, slug, cls, _title, n in fetchlayer.PLATFORMS:
        res = getattr(client, attr)
        assert type(res).__name__ == cls
        assert n > 0, slug
    with pytest.raises(AttributeError):
        client.not_a_platform  # noqa: B018
