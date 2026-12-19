from __future__ import annotations

import json
import re

import httpx
import pytest
import respx

from fetchlayer import FetchLayer
from fetchlayer.tools import anthropic_tools, call_tool, list_tools, openai_response_tools, openai_tools

from .conftest import BASE


def test_registry_covers_every_json_endpoint(client: FetchLayer) -> None:
    tools = list_tools()
    assert len(tools) > 250
    names = [t["name"] for t in tools]
    assert len(names) == len(set(names))
    for t in tools:
        assert re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", t["name"]), t["name"]
        assert t["parameters"]["type"] == "object"
        # every tool maps onto a real SDK method
        assert callable(getattr(getattr(client, t["attr"]), t["method"]))


def test_filters_and_formats() -> None:
    oa = openai_tools(platforms=["google_maps"])
    assert oa and all(t["function"]["name"].startswith("google_maps_") for t in oa)
    assert all(len(t["function"]["description"]) <= 1000 for t in oa)
    assert openai_response_tools(names=["reddit_search"])[0]["name"] == "reddit_search"
    an = anthropic_tools(names=["reddit_search"])
    assert an[0]["input_schema"]["properties"]["query"]["type"] == "string"
    with pytest.raises(KeyError):
        list_tools(names=["nope"])


@respx.mock
def test_call_tool(client: FetchLayer) -> None:
    route = respx.post(f"{BASE}/reddit/search").mock(return_value=httpx.Response(200, json={"items": []}))
    assert call_tool(client, "reddit_search", '{"query": "rust", "limit": null}') == {"items": []}
    assert json.loads(route.calls.last.request.content) == {"query": "rust"}
    respx.get(f"{BASE}/fetchlayer/me/credits").mock(return_value=httpx.Response(200, json={"credits": 1}))
    assert call_tool(client, "account_credits") == {"credits": 1}


@respx.mock
def test_langchain_tools(client: FetchLayer) -> None:
    pytest.importorskip("langchain_core")
    from fetchlayer.tools import langchain_tools

    respx.post(f"{BASE}/reddit/search").mock(
        return_value=httpx.Response(
            400, json={"error": "bad", "code": "invalid_input", "retryable": False, "requestId": "r"}
        )
    )
    (tool,) = langchain_tools(client, names=["reddit_search"])
    assert tool.name == "reddit_search"
    assert tool.invoke({"query": "x"}) == {"error": "bad", "code": "invalid_input", "retryable": False}
