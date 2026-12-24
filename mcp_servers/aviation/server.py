
from mcp.server.fastmcp import FastMCP

from .tools import register_aviation_tools


mcp = FastMCP("AviationStack Server")

register_aviation_tools(mcp)


if __name__ == "__main__":
    mcp.run()
