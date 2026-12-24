
import requests

from config import OPENWEATHER_API_KEY


BASE_URL = "https://api.openweathermap.org/data/2.5"

REQUEST_TIMEOUT = 15


def _make_request(endpoint: str, city: str) -> dict:
    """
    Common function to communicate with OpenWeather API.

    Args:
        endpoint: API endpoint.
        city: City name.

    Returns:
        JSON response from OpenWeather.
    """

    if not OPENWEATHER_API_KEY:
        return {
            "error": "OPENWEATHER_API_KEY is not configured."
        }

    url = f"{BASE_URL}/{endpoint}"

    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=REQUEST_TIMEOUT
        )

        data = response.json()

        if response.status_code != 200:
            return data

        return data

    except requests.Timeout:
        return {
            "error": "OpenWeather API request timed out."
        }

    except requests.RequestException as exc:
        return {
            "error": f"OpenWeather API request failed: {str(exc)}"
        }

    except ValueError:
        return {
            "error": "OpenWeather returned an invalid JSON response."
        }


def fetch_current_weather(city: str) -> dict:
    """
    Fetch current weather information for a city.
    """

    return _make_request(
        endpoint="weather",
        city=city
    )


def fetch_forecast(city: str) -> dict:
    """
    Fetch weather forecast information for a city.
    """

    return _make_request(
        endpoint="forecast",
        city=city
    )
