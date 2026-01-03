from datetime import date, timedelta
from tools.db_tool import get_meetings_by_date, create_meeting
from agents.weather_agent import weather_agent

DEFAULT_CITY = "chennai"

def meeting_agent(user_query: str):
    query = user_query.lower()
    today = date.today()

    # Decide meeting date
    if "tomorrow" in query:
        meeting_date = today + timedelta(days=1)
        weather_day = "tomorrow"
    else:
        meeting_date = today
        weather_day = "today"

    # Weather-based scheduling
    if "schedule" in query and "weather" in query:
        weather_response = weather_agent(DEFAULT_CITY, weather_day)

        # Simple bad weather check
        if any(word in weather_response.lower() for word in ["rain", "storm", "thunder"]):
            return "Weather is not good. Meeting not scheduled."

        meetings = get_meetings_by_date(meeting_date)
        if meetings:
            return "A meeting is already scheduled for that day."

        create_meeting("Team Meeting", meeting_date)
        return f"Weather is good in {DEFAULT_CITY.title()}. Team meeting scheduled successfully."

    # Query meetings
    if "meeting" in query:
        meetings = get_meetings_by_date(meeting_date)

        if not meetings:
            return "No meetings found."

        return ", ".join(
            [f"{m.title} on {m.meeting_date}" for m in meetings]
        )

    return "Meeting Agent could not understand the request."
