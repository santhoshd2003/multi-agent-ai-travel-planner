
from mcp.server.fastmcp import FastMCP

from .tools import register_tools


# Initialize MCP server
mcp = FastMCP("Weather Server")


# Register Weather tools
register_tools(mcp)


# Start MCP server
if __name__ == "__main__":
    mcp.run()