import requests
from .config import WEATHER_API_KEY, WEATHER_API_URL


def get_weather(location: str, date: str) -> dict:
    try:
        response = requests.get(
            WEATHER_API_URL,
            params={"q": location, "date": date, "appid": WEATHER_API_KEY}
        )
        data = response.json()
        return {"success": True, "data": data}
    except Exception as e:
        return {"success": False, "error": str(e)}
