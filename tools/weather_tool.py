import requests
import os
from dotenv import load_dotenv

load_dotenv()   # 👈 ADD THIS LINE

def get_current_weather(city: str):
    api_key = os.getenv("OPENWEATHER_API_KEY")

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(url, params=params)
    data = response.json()

    if response.status_code != 200:
        return {"error": data.get("message", "Failed to fetch weather")}

    return {
        "city": city,
        "temperature": data["main"]["temp"],
        "condition": data["weather"][0]["description"]
    }
def get_tomorrow_weather(city: str):
    api_key = os.getenv("OPENWEATHER_API_KEY")

    url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(url, params=params)
    data = response.json()

    if response.status_code != 200:
        return {"error": data.get("message", "Failed to fetch forecast")}

    # Pick roughly tomorrow midday forecast
    tomorrow_data = data["list"][8]

    return {
        "city": city,
        "temperature": tomorrow_data["main"]["temp"],
        "condition": tomorrow_data["weather"][0]["description"]
    }
