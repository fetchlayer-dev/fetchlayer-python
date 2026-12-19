"""Ready-made LLM tool definitions for every FetchLayer endpoint.

Works with OpenAI function calling, Anthropic tool use and LangChain. Tool names
are ``<platform>_<endpoint>`` (``reddit_search``, ``twitter_user_tweets``...) and
the parameters are the API's own JSON fields, so a model's tool call can be sent
as is::

    from fetchlayer import FetchLayer
    from fetchlayer.tools import openai_tools, call_tool

    client = FetchLayer()
    tools = openai_tools(platforms=["reddit", "youtube"])   # pass to chat.completions / responses
    ...
    result = call_tool(client, tool_call.function.name, json.loads(tool_call.function.arguments))

Pick a few platforms: every endpoint at once is several hundred tools.
For agents that speak MCP, the hosted server at https://mcp.fetchlayer.dev exposes
the same endpoints with no code at all.
"""

from __future__ import annotations

import json
from functools import lru_cache
from importlib import resources
from typing import TYPE_CHECKING, Any, Dict, Iterable, List, Mapping, Optional

if TYPE_CHECKING:
    from ._client import AsyncFetchLayer, FetchLayer

__all__ = [
    "ToolSpec",
    "list_tools",
    "openai_tools",
    "openai_response_tools",
    "anthropic_tools",
    "call_tool",
    "acall_tool",
    "langchain_tools",
]

ToolSpec = Dict[str, Any]
_DESC_LIMIT = 1000


@lru_cache(maxsize=1)
def _registry() -> tuple[ToolSpec, ...]:
    text = resources.files("fetchlayer").joinpath("_data/operations.json").read_text(encoding="utf-8")
    return tuple(json.loads(text))


def _normalize(platforms: Optional[Iterable[str]]) -> Optional[set[str]]:
    if platforms is None:
        return None
    if isinstance(platforms, str):
        platforms = [platforms]
    return {p.replace("_", "-").lower() for p in platforms} | {p.replace("-", "_").lower() for p in platforms}


def list_tools(platforms: Optional[Iterable[str]] = None, names: Optional[Iterable[str]] = None) -> List[ToolSpec]:
    """The endpoint registry, filtered by platform slugs (``"google-maps"`` or ``"google_maps"``) and/or tool names.

    Each entry has ``name``, ``platform``, ``method`` (the SDK method), ``http``, ``path``,
    ``summary``, ``description`` and ``parameters`` (a JSON schema).
    """
    plats = _normalize(platforms)
    wanted = set(names) if names is not None else None
    out = []
    for op in _registry():
        if plats is not None and op["platform"] not in plats and op["attr"] not in plats:
            continue
        if wanted is not None and op["name"] not in wanted:
            continue
        out.append(dict(op))
    if wanted:
        unknown = wanted - {o["name"] for o in out}
        if unknown:
            raise KeyError(f"Unknown FetchLayer tool(s): {', '.join(sorted(unknown))}")
    return out


def _description(op: Mapping[str, Any]) -> str:
    text: str = str(op["summary"]).rstrip(".") + "."
    if op["description"] and op["description"] != op["summary"]:
        text += " " + op["description"]
    return text if len(text) <= _DESC_LIMIT else text[: _DESC_LIMIT - 3] + "..."


def openai_tools(platforms: Optional[Iterable[str]] = None, names: Optional[Iterable[str]] = None) -> List[ToolSpec]:
    """Tools for the OpenAI Chat Completions API (``tools=[{"type": "function", "function": {...}}]``)."""
    return [
        {
            "type": "function",
            "function": {"name": op["name"], "description": _description(op), "parameters": op["parameters"]},
        }
        for op in list_tools(platforms, names)
    ]


def openai_response_tools(
    platforms: Optional[Iterable[str]] = None, names: Optional[Iterable[str]] = None
) -> List[ToolSpec]:
    """Tools for the OpenAI Responses API (flat ``{"type": "function", "name": ...}`` form)."""
    return [
        {"type": "function", "name": op["name"], "description": _description(op), "parameters": op["parameters"]}
        for op in list_tools(platforms, names)
    ]


def anthropic_tools(platforms: Optional[Iterable[str]] = None, names: Optional[Iterable[str]] = None) -> List[ToolSpec]:
    """Tools for the Anthropic Messages API (``{"name", "description", "input_schema"}``)."""
    return [
        {"name": op["name"], "description": _description(op), "input_schema": op["parameters"]}
        for op in list_tools(platforms, names)
    ]


def _lookup(name: str) -> ToolSpec:
    for op in _registry():
        if op["name"] == name:
            return op
    raise KeyError(f"Unknown FetchLayer tool: {name}")


def _args(arguments: Any) -> Dict[str, Any]:
    if arguments is None:
        return {}
    if isinstance(arguments, str):
        arguments = json.loads(arguments) if arguments.strip() else {}
    if not isinstance(arguments, Mapping):
        raise TypeError("tool arguments must be a JSON object")
    return {k: v for k, v in arguments.items() if v is not None}


def call_tool(client: FetchLayer, name: str, arguments: Any = None) -> Any:
    """Run a tool call (name + JSON arguments, as a dict or a JSON string) and return the API's JSON.

    API errors raise :class:`fetchlayer.APIError`; to hand them back to the model instead,
    catch it and return ``{"error": e.message, "code": e.code, "retryable": e.retryable}``.
    """
    op = _lookup(name)
    args = _args(arguments)
    if op["http"] == "GET":
        return client.request("GET", op["path"], params=args).json()
    return client.request(op["http"], op["path"], body=args).json()


async def acall_tool(client: AsyncFetchLayer, name: str, arguments: Any = None) -> Any:
    """Async version of :func:`call_tool`."""
    op = _lookup(name)
    args = _args(arguments)
    if op["http"] == "GET":
        return (await client.request("GET", op["path"], params=args)).json()
    return (await client.request(op["http"], op["path"], body=args)).json()


def langchain_tools(
    client: FetchLayer,
    platforms: Optional[Iterable[str]] = None,
    names: Optional[Iterable[str]] = None,
    async_client: Optional[AsyncFetchLayer] = None,
) -> List[Any]:
    """LangChain ``StructuredTool`` objects (needs ``pip install "fetchlayer[langchain]"``).

    Each tool returns the API's JSON; API errors come back to the model as
    ``{"error", "code", "retryable"}`` so it can adjust its call.
    """
    try:
        from langchain_core.tools import StructuredTool
    except ImportError as e:  # pragma: no cover - depends on the optional extra
        raise ImportError('langchain_tools() needs langchain-core: pip install "fetchlayer[langchain]"') from e

    from ._errors import APIError

    tools = []
    for op in list_tools(platforms, names):

        def run(_name: str = op["name"], **kwargs: Any) -> Any:
            try:
                return call_tool(client, _name, kwargs)
            except APIError as e:
                return {"error": e.message, "code": e.code, "retryable": e.retryable}

        async def arun(_name: str = op["name"], **kwargs: Any) -> Any:
            if async_client is None:
                return run(_name, **kwargs)
            try:
                return await acall_tool(async_client, _name, kwargs)
            except APIError as e:
                return {"error": e.message, "code": e.code, "retryable": e.retryable}

        tools.append(
            StructuredTool(
                name=op["name"],
                description=_description(op),
                args_schema=op["parameters"],
                func=run,
                coroutine=arun,
            )
        )
    return tools
