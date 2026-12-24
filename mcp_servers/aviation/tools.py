
from mcp.server.fastmcp import FastMCP

from .api_client import fetch_aviation_data


def register_aviation_tools(mcp: FastMCP):
    """Register all AviationStack tools."""

    @mcp.tool()
    def list_airports(
        search: str = "",
        limit: int = 10,
        offset: int = 0
    ):
        """
        Retrieve airports from AviationStack.

        Args:
            search: Optional airport name or keyword.
            limit: Number of records to retrieve.
            offset: Pagination offset.
        """

        params = {
            "limit": limit,
            "offset": offset
        }

        if search:
            params["search"] = search

        return fetch_aviation_data("airports", params)

    @mcp.tool()
    def list_airlines(
        search: str = "",
        limit: int = 10,
        offset: int = 0
    ):
        """
        Retrieve airlines from AviationStack.

        Args:
            search: Optional airline name or keyword.
            limit: Number of records to retrieve.
            offset: Pagination offset.
        """

        params = {
            "limit": limit,
            "offset": offset
        }

        if search:
            params["search"] = search

        return fetch_aviation_data("airlines", params)

    @mcp.tool()
    def get_flight_status(flight_iata: str):
        """
        Retrieve flight information using an IATA flight number.

        Example: AI101, AA100.
        """

        params = {
            "flight_iata": flight_iata
        }

        return fetch_aviation_data("flights", params)
