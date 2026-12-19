from __future__ import annotations

import httpx
import pytest
import respx

from fetchlayer import (
    APIConnectionError,
    AuthenticationError,
    BadRequestError,
    FetchLayer,
    InsufficientCreditsError,
    RateLimitError,
    ServiceUnavailableError,
)

from .conftest import BASE

URL = f"{BASE}/reddit/search"


def err(status: int, code: str, retryable: bool, **headers: str) -> httpx.Response:
    return httpx.Response(
        status,
        headers={"X-Request-Id": "rid-9", **headers},
        json={
            "error": f"{code} happened",
            "status": status,
            "code": code,
            "retryable": retryable,
            "requestId": "rid-9",
        },
    )


@respx.mock
def test_bad_request_is_typed(client: FetchLayer) -> None:
    respx.post(URL).mock(
        return_value=httpx.Response(
            400,
            json={
                "error": "query is required",
                "code": "invalid_input",
                "retryable": False,
                "requestId": "r1",
                "missing": ["query"],
            },
        )
    )
    with pytest.raises(BadRequestError) as ei:
        client.reddit.search(query="")
    e = ei.value
    assert (e.status, e.code, e.retryable, e.request_id, e.missing) == (400, "invalid_input", False, "r1", ["query"])
    assert "query is required" in str(e) and "r1" in str(e)
    assert len(respx.calls) == 1  # never retried


@respx.mock
@pytest.mark.parametrize(
    "status,code,exc",
    [(401, "unauthorized", AuthenticationError), (402, "insufficient_credits", InsufficientCreditsError)],
)
def test_status_classes(client: FetchLayer, status: int, code: str, exc: type) -> None:
    respx.post(URL).mock(return_value=err(status, code, False))
    with pytest.raises(exc):
        client.reddit.search(query="x")


@respx.mock
def test_429_retried_with_retry_after(client: FetchLayer, waits: list[float]) -> None:
    respx.post(URL).mock(
        side_effect=[err(429, "quota_exceeded", True, **{"Retry-After": "7"}), httpx.Response(200, json={"items": []})]
    )
    assert client.reddit.search(query="x").items == []
    assert waits == [7.0]


@respx.mock
def test_503_retried_then_gives_up(client: FetchLayer, waits: list[float]) -> None:
    respx.post(URL).mock(return_value=err(503, "accounts_unavailable", True, **{"Retry-After": "3"}))
    with pytest.raises(ServiceUnavailableError) as ei:
        client.reddit.search(query="x")
    assert ei.value.retry_after == 3.0 and ei.value.code == "accounts_unavailable"
    assert len(respx.calls) == 1 + client.max_retries
    assert waits == [3.0] * client.max_retries


@respx.mock
@pytest.mark.parametrize("code", ["quota_exceeded", "spend_cap_reached"])
def test_not_retryable_429_is_raised_at_once(client: FetchLayer, code: str) -> None:
    # The client follows the response's retryable flag, not the code.
    respx.post(URL).mock(return_value=err(429, code, False, **{"Retry-After": "2"}))
    with pytest.raises(RateLimitError) as ei:
        client.reddit.search(query="x")
    assert ei.value.code == code and ei.value.retryable is False
    assert len(respx.calls) == 1


@respx.mock
def test_too_long_retry_after_is_not_waited(client: FetchLayer, waits: list[float]) -> None:
    respx.post(URL).mock(return_value=err(429, "quota_exceeded", True, **{"Retry-After": "3600"}))
    with pytest.raises(RateLimitError) as ei:
        client.reddit.search(query="x")
    assert ei.value.retry_after == 3600
    assert waits == []


@respx.mock
def test_max_retries_zero(waits: list[float]) -> None:
    c = FetchLayer(api_key="k", max_retries=0)
    respx.post(URL).mock(return_value=err(503, "temporarily_unavailable", True))
    with pytest.raises(ServiceUnavailableError):
        c.reddit.search(query="x")
    assert len(respx.calls) == 1


@respx.mock
def test_connection_errors_retried(client: FetchLayer, waits: list[float]) -> None:
    respx.post(URL).mock(side_effect=[httpx.ConnectError("boom"), httpx.Response(200, json={"items": []})])
    assert client.reddit.search(query="x").items == []
    assert len(waits) == 1
    respx.post(URL).mock(side_effect=httpx.ConnectError("boom"))
    with pytest.raises(APIConnectionError):
        client.reddit.search(query="x")


@respx.mock
def test_non_json_error_body(client: FetchLayer) -> None:
    respx.post(URL).mock(return_value=httpx.Response(502, text="Bad Gateway"))
    with pytest.raises(Exception) as ei:
        FetchLayer(api_key="k", max_retries=0).reddit.search(query="x")
    assert "Bad Gateway" in str(ei.value)
