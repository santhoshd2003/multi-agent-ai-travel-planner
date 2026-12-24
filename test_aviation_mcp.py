import asyncio

from mcp_client import get_tools, call_tool


async def main():

    # Discover tools from all connected MCP servers
    tools = await get_tools()

    print("\nAvailable Aviation tools:")

    for tool in tools:
        if tool.name in [
            "list_airports",
            "list_airlines",
            "get_flight_status"
        ]:
            print("-", tool.name)

    # Test 1: Airports
    print("\n========== AIRPORTS ==========")

    airports = await call_tool(
        "list_airports",
        {
            "limit": 5,
            "offset": 0
        }
    )

    print(airports)

    # Test 2: Airlines
    print("\n========== AIRLINES ==========")

    airlines = await call_tool(
        "list_airlines",
        {
            "limit": 5,
            "offset": 0
        }
    )

    print(airlines)

    # Test 3: Flight status
    print("\n========== FLIGHT STATUS ==========")

    flight = await call_tool(
        "get_flight_status",
        {
            "flight_iata": "AA100"
        }
    )

    print(flight)


if __name__ == "__main__":
    asyncio.run(main())