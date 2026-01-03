import re
from agents.weather_agent import weather_agent
from agents.meeting_agent import meeting_agent
from agents.document_agent import document_agent

def reasoning_agent(user_query: str, document_path: str = None):
    query = user_query.lower()

    # -------- MEETING / DATABASE INTENT (HIGH PRIORITY) --------
    if any(word in query for word in ["meeting", "schedule"]):
        return meeting_agent(user_query)

    # -------- WEATHER INTENT --------
    if "weather" in query:
        city_match = re.search(
            r"weather.*in\s+([a-zA-Z ]+?)(?:\s+today|\s+tomorrow|\s+yesterday|\?|$)",
            query
        )

        if not city_match:
            return "City not found"

        city = city_match.group(1).strip()

        if "tomorrow" in query:
            day = "tomorrow"
        elif "yesterday" in query:
            day = "yesterday"
        else:
            day = "today"

        return weather_agent(city, day)

    # -------- DOCUMENT INTENT --------
    if document_path:
        return document_agent(user_query, document_path)

    # -------- NO DOCUMENT --------
    return "No document uploaded yet."
