
import asyncio

from mcp_client import get_tools, call_tool


async def main():

    # Step 1: Discover tools from the Weather MCP server
    tools = await get_tools()

    print("\n========== AVAILABLE WEATHER TOOLS ==========")

    for tool in tools:
        if tool.name in ["get_current_weather", "get_forecast"]:
            print(f"Tool: {tool.name}")

    # Step 2: Test current weather
    print("\n========== CURRENT WEATHER ==========")

    result = await call_tool(
        "get_current_weather",
        {"city": "Chennai"}
    )

    print(result)

    # Step 3: Test weather forecast
    print("\n========== WEATHER FORECAST ==========")

    result = await call_tool(
        "get_forecast",
        {"city": "Chennai"}
    )

    print(result)


if __name__ == "__main__":
    asyncio.run(main())
