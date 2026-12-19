"""A few real API calls (billed). Run with: FETCHLAYER_LIVE=1 pytest -m live"""

from __future__ import annotations

import os
import warnings

import pytest

from fetchlayer import AsyncFetchLayer, BadRequestError, FetchLayer, FetchLayerSchemaWarning

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(
        not (os.environ.get("FETCHLAYER_LIVE") and os.environ.get("FETCHLAYER_API_KEY")),
        reason="set FETCHLAYER_LIVE=1 and FETCHLAYER_API_KEY",
    ),
]


@pytest.fixture(autouse=True)
def strict_schema() -> None:
    warnings.simplefilter("error", FetchLayerSchemaWarning)


def test_credits() -> None:
    assert (FetchLayer().account.credits().credits or 0) >= 0


def test_reddit_search_two_pages() -> None:
    pages = list(FetchLayer().reddit.search_pages(query="python", limit=5, max_pages=2))
    assert len(pages) == 2
    assert pages[0].items and pages[0].items[0].title


def test_youtube_video() -> None:
    v = FetchLayer().youtube.video(video="dQw4w9WgXcQ")
    assert v.to_dict()


def test_bad_request() -> None:
    with pytest.raises(BadRequestError) as ei:
        FetchLayer().reddit.search(query="")
    assert ei.value.code and ei.value.request_id


async def test_async_twitter_profile() -> None:
    async with AsyncFetchLayer() as c:
        p = await c.twitter.user_profile_details(handle="nasa")
    assert p.to_dict()
