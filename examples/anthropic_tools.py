"""Let a Claude model call FetchLayer (needs `pip install anthropic` and ANTHROPIC_API_KEY)."""

import json
from typing import Any

import anthropic

from fetchlayer import FetchLayer
from fetchlayer.tools import anthropic_tools, call_tool

fl, claude = FetchLayer(), anthropic.Anthropic()
messages: list[Any] = [{"role": "user", "content": "Summarise the latest reviews of the Notion app on the App Store."}]
tools = anthropic_tools(platforms=["appstore"])

while True:
    msg = claude.messages.create(model="claude-sonnet-5-5", max_tokens=2000, messages=messages, tools=tools)
    messages.append({"role": "assistant", "content": msg.content})
    if msg.stop_reason != "tool_use":
        print("".join(b.text for b in msg.content if b.type == "text"))
        break
    results = []
    for block in msg.content:
        if block.type == "tool_use":
            out = call_tool(fl, block.name, block.input)
            results.append({"type": "tool_result", "tool_use_id": block.id, "content": json.dumps(out)[:50_000]})
    messages.append({"role": "user", "content": results})
