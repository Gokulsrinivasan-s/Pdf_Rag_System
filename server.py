from mcp.server.fastmcp import FastMCP
from mcp_tools import calculator, weather

mcp = FastMCP("RAG-MCP-System")


@mcp.tool()
def calc(expression: str):
    return calculator(expression)


@mcp.tool()
def get_weather(city: str):
    return weather(city)


if __name__ == "__main__":
    mcp.run()