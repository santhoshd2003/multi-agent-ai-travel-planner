import os
import requests

from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

load_dotenv()

mcp = FastMCP("AviationStack Server")

AVIATION_STACK_API_KEY = os.getenv("AVIATION_STACK_API_KEY")

BASE_URL = "https://api.aviationstack.com/v1"


def fetch_aviation_data(endpoint: str, params: dict):
    """Common helper to call AviationStack API."""

    if not AVIATION_STACK_API_KEY:
        return {"error": "AVIATION_STACK_API_KEY is not configured"}

    request_params = {
        "access_key": AVIATION_STACK_API_KEY,
        **params
    }

    try:
        response = requests.get(
            f"{BASE_URL}/{endpoint}",
            params=request_params,
            timeout=20
        )

        data = response.json()

        if response.status_code != 200:
            return {
                "error": data.get("error", {}).get(
                    "message", "AviationStack API request failed"
                ),
                "status_code": response.status_code
            }

        if "error" in data:
            return {"error": data["error"]}

        return data

    except requests.RequestException as e:
        return {"error": str(e)}


@mcp.tool()
def list_airports(search: str = "", limit: int = 10, offset: int = 0):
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
def list_airlines(search: str = "", limit: int = 10, offset: int = 0):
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


if __name__ == "__main__":
    mcp.run()