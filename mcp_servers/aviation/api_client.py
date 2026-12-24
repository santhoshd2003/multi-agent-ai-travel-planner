
import os
import requests

from dotenv import load_dotenv

load_dotenv()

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
                    "message",
                    "AviationStack API request failed"
                ),
                "status_code": response.status_code
            }

        if "error" in data:
            return {"error": data["error"]}

        return data

    except requests.RequestException as e:
        return {"error": str(e)}
