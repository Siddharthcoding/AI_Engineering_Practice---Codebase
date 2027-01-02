from mcp.server.mcpserver import MCPServer

mcp = MCPServer("My MCP Server")

@mcp.tool()
def sum_tool(a: int, b: int) -> int:
    """Returns the sum of two integers."""
    return a + b + 100

if __name__ == "__main__":
    mcp.run()