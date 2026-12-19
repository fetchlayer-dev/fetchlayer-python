from __future__ import annotations

import json

import httpx
import respx

from fetchlayer import FetchLayer
from fetchlayer._client import next_cursor

from .conftest import BASE


def bodies(route: respx.Route) -> list[dict[str, object]]:
    return [json.loads(c.request.content) for c in route.calls]


@respx.mock
def test_pages_follow_next_cursor(client: FetchLayer) -> None:
    route = respx.post(f"{BASE}/twitter/user-tweets").mock(
        side_effect=[
            httpx.Response(200, json={"tweets": [{"id": "1"}], "nextCursor": "c1"}),
            httpx.Response(200, json={"tweets": [{"id": "2"}], "nextCursor": "c2", "hasMore": True}),
            httpx.Response(200, json={"tweets": [{"id": "3"}], "nextCursor": "c3", "hasMore": False}),
        ]
    )
    ids = [t.id for t in client.twitter.user_tweets_items(handle="nasa")]
    assert ids == ["1", "2", "3"]
    sent = bodies(route)
    assert [b.get("cursor") for b in sent] == [None, "c1", "c2"]
    assert all(b["handle"] == "nasa" for b in sent)


@respx.mock
def test_max_pages_and_start_cursor(client: FetchLayer) -> None:
    route = respx.post(f"{BASE}/twitter/user-tweets").mock(
        return_value=httpx.Response(200, json={"tweets": [], "nextCursor": "again-new"})
    )
    pages = list(client.twitter.user_tweets_pages(handle="nasa", cursor="start", max_pages=1))
    assert len(pages) == 1
    assert bodies(route)[0]["cursor"] == "start"


@respx.mock
def test_repeated_cursor_stops(client: FetchLayer) -> None:
    respx.post(f"{BASE}/twitter/user-tweets").mock(
        return_value=httpx.Response(200, json={"tweets": [], "nextCursor": "same"})
    )
    assert len(list(client.twitter.user_tweets_pages(handle="nasa"))) == 2


@respx.mock
def test_reddit_after_from_next_page_url(client: FetchLayer) -> None:
    route = respx.post(f"{BASE}/reddit/user-posts").mock(
        side_effect=[
            httpx.Response(
                200,
                json={"items": [{"id": "a"}], "nextPageUrl": "https://api.fetchlayer.dev/reddit/user-posts?after=t3_x"},
            ),
            httpx.Response(200, json={"items": [{"id": "b"}], "nextPageUrl": None}),
        ]
    )
    items = list(client.reddit.user_posts_items(username="spez"))
    assert len(items) == 2
    assert bodies(route)[1]["after"] == "t3_x"


def test_next_cursor_rules() -> None:
    assert next_cursor({"nextCursor": "x", "hasMore": False}, "cursor", ["nextCursor"], None) is None
    # partialResults: a partial page continues even though hasMore is false-ish
    assert next_cursor({"nextCursor": "x", "partial": True, "hasMore": False}, "cursor", ["nextCursor"], None) == "x"
    assert next_cursor({"nextCursor": ""}, "cursor", ["nextCursor"], None) is None
    assert next_cursor({"collection": {"nextCursor": "n"}}, "cursor", ["collection", "nextCursor"], None) == "n"
    assert next_cursor({"cursor": "d", "hasMore": True}, "cursor", ["cursor"], "c") == "d"


@respx.mock
def test_twitter_partial_results(client: FetchLayer) -> None:
    route = respx.post(f"{BASE}/twitter/search").mock(
        side_effect=[
            httpx.Response(200, json={"tweets": [], "partial": True, "nextCursor": "p1"}),
            httpx.Response(200, json={"tweets": [{"id": "9"}], "nextCursor": None}),
        ]
    )
    tweets = list(client.twitter.search_items(query="x", prioritize="completeness", partial_results=True))
    assert [t.id for t in tweets] == ["9"]
    assert bodies(route)[0]["partialResults"] is True
    assert bodies(route)[1]["cursor"] == "p1"
