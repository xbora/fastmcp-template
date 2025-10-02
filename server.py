from fastmcp import FastMCP

mcp = FastMCP("Barebones MCP Server")


@mcp.tool
def echo(message: str) -> str:
    """Echo the provided message."""
    return message


if __name__ == "__main__":
    mcp.run(transport="http", port=8000)
