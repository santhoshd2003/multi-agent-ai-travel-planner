
from .api_client import (
    fetch_current_weather,
    fetch_forecast
)


def register_tools(mcp):
    """
    Register all Weather MCP tools.
    """

    # -----------------------------------------
    # TOOL 1: Current Weather
    # -----------------------------------------

    @mcp.tool()
    def get_current_weather(city: str):
        """
        Get current weather information for a city.

        Args:
            city: Name of the city.

        Returns:
            Current weather details.
        """

        data = fetch_current_weather(city)

        if "error" in data:
            return data

        return {
            "city": data["name"],
            "temperature_c": data["main"]["temp"],
            "feels_like_c": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "condition": data["weather"][0]["description"],
            "wind_speed": data["wind"]["speed"]
        }


    # -----------------------------------------
    # TOOL 2: Weather Forecast
    # -----------------------------------------

    @mcp.tool()
    def get_forecast(city: str):
        """
        Get weather forecast information for a city.

        Args:
            city: Name of the city.

        Returns:
            First five forecast entries.
        """

        data = fetch_forecast(city)

        if "error" in data:
            return data

        forecast_data = []

        # Return first 5 forecast entries
        for item in data["list"][:5]:

            forecast_data.append(
                {
                    "datetime": item["dt_txt"],
                    "temperature": item["main"]["temp"],
                    "weather": item["weather"][0]["description"]
                }
            )

        return {
            "city": city,
            "forecast": forecast_data
        }
