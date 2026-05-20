"""Agent LangGraph utilisant les outils du serveur MCP (transport streamable HTTP)."""

import asyncio

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

load_dotenv(override=True)

MCP_URL = "http://localhost:24000/mcp"

mcp_client = MultiServerMCPClient(
    {
        "mcp_server": {
            "transport": "streamable_http",
            "url": MCP_URL,
        }
    }
)


async def main() -> None:
    tools = await mcp_client.get_tools()
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    agent = create_react_agent(llm, tools=tools)
    while True:
        user_query = input("Question: ")
        if user_query.strip().lower() in ("exit", "quit"):
            break
        state = await agent.ainvoke({"messages": [HumanMessage(user_query)]})
        last = state["messages"][-1]
        print(getattr(last, "content", last))


if __name__ == "__main__":
    asyncio.run(main())
