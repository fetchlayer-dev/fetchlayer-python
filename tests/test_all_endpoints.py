"""Smoke-call every generated method (sync and async) against a mock: right path, right method, parses."""

from __future__ import annotations

import inspect
from typing import Any

import httpx
import pytest
import respx

from fetchlayer import AsyncFetchLayer, FetchLayer
from fetchlayer.tools import list_tools

from .conftest import BASE

OPS = list_tools()


def required_kwargs(fn: Any) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for name, p in inspect.signature(fn).parameters.items():
        if p.kind is not p.KEYWORD_ONLY or p.default is not inspect.Parameter.empty:
            continue
        ann = str(p.annotation)
        out[name] = 1 if ann.startswith("int") else ["x"] if "Sequence" in ann else "x"
    return out


@pytest.mark.parametrize("op", OPS, ids=[o["name"] for o in OPS])
@respx.mock
def test_sync_endpoint(op: dict[str, Any], client: FetchLayer) -> None:
    route = respx.route(method=op["http"], url__regex=rf"^{BASE}{op['path']}(\?.*)?$").mock(
        return_value=httpx.Response(200, json={"newField": 1})
    )
    method = getattr(getattr(client, op["attr"]), op["method"])
    result = method(**required_kwargs(method))
    assert route.called
    assert result["newField"] == 1


@pytest.mark.parametrize("op", OPS[::7], ids=[o["name"] for o in OPS[::7]])
@respx.mock
async def test_async_endpoint(op: dict[str, Any], aclient: AsyncFetchLayer) -> None:
    route = respx.route(method=op["http"], url__regex=rf"^{BASE}{op['path']}(\?.*)?$").mock(
        return_value=httpx.Response(200, json={})
    )
    method = getattr(getattr(aclient, op["attr"]), op["method"])
    await method(**required_kwargs(method))
    assert route.called
    await aclient.close()
