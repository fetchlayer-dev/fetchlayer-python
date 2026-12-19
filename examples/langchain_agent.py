"""LangChain tools (needs `pip install "fetchlayer[langchain]" langchain-openai langgraph`)."""

from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

from fetchlayer import FetchLayer
from fetchlayer.tools import langchain_tools

tools = langchain_tools(FetchLayer(), platforms=["youtube", "reddit"])
agent = create_react_agent(ChatOpenAI(model="gpt-4.1"), tools)
result = agent.invoke({"messages": [("user", "Find a popular Rust tutorial on YouTube and what Reddit thinks of it.")]})
print(result["messages"][-1].content)
