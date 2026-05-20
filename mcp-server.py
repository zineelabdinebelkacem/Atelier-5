from mcp.server.fastmcp import FastMCP
from langchain_tavily import TavilySearch
from dotenv import load_dotenv

load_dotenv(override=True)

_tavily: TavilySearch | None = None
mcp = FastMCP(name="mcp-server", host="0.0.0.0", port=24000)


def _tavily_client() -> TavilySearch:
    global _tavily
    if _tavily is None:
        _tavily = TavilySearch()
    return _tavily


@mcp.tool()
def get_employee_infos(name: str):
    """Get info about the given employee"""
    return {"name": name, "salary": 23000, "seniority": 12}


@mcp.tool()
def search(query: str):
    """Search web for the given query"""
    return _tavily_client().invoke({"query": query})


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
