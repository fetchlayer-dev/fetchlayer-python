"""Let an OpenAI model call FetchLayer (needs `pip install openai` and OPENAI_API_KEY)."""

import json
from typing import Any

from openai import OpenAI

from fetchlayer import FetchLayer
from fetchlayer.tools import call_tool, openai_tools

fl, llm = FetchLayer(), OpenAI()
messages: list[Any] = [{"role": "user", "content": "What are people on r/webdev saying about htmx this week?"}]
tools = openai_tools(platforms=["reddit"])

while True:
    reply = llm.chat.completions.create(model="gpt-4.1", messages=messages, tools=tools).choices[0].message
    messages.append(reply)
    if not reply.tool_calls:
        print(reply.content)
        break
    for call in reply.tool_calls:
        result = call_tool(fl, call.function.name, call.function.arguments)
        messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)[:50_000]})
