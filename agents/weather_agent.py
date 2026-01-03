from tools.weather_tool import get_current_weather, get_tomorrow_weather

def weather_agent(city: str, day: str = "today"):
    day = day.lower()

    if day == "today":
        weather = get_current_weather(city)

        if "error" in weather:
            return weather["error"]

        return (
            f"The weather in {weather['city']} today is "
            f"{weather['condition']} with a temperature of "
            f"{weather['temperature']}°C."
        )

    elif day == "tomorrow":
        weather = get_tomorrow_weather(city)

        if "error" in weather:
            return weather["error"]

        return (
            f"The weather in {weather['city']} tomorrow is expected to be "
            f"{weather['condition']} with a temperature of "
            f"{weather['temperature']}°C."
        )

    elif day == "yesterday":
        return (
            "I’m unable to fetch yesterday’s weather because "
            "historical weather data requires a paid API plan. "
            "However, I can provide today’s or tomorrow’s weather."
        )

    else:
        return "Please specify the day as today, tomorrow, or yesterday."
