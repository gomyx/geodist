"""MCP entry point: exposes the functions in core.py as tools over stdio."""
from mcp.server.fastmcp import FastMCP
from . import core

mcp = FastMCP("geodist")
mcp.tool()(core.distance)
mcp.tool()(core.bearing)
mcp.tool()(core.midpoint)

def main() -> None:
    mcp.run()

if __name__ == "__main__":
    main()
