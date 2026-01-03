from database.models import SessionLocal, Meeting
from datetime import date, timedelta

def get_meetings_by_date(target_date):
    session = SessionLocal()
    meetings = session.query(Meeting).filter(
        Meeting.meeting_date == target_date
    ).all()
    session.close()
    return meetings

def create_meeting(title, meeting_date):
    session = SessionLocal()
    meeting = Meeting(title=title, meeting_date=meeting_date)
    session.add(meeting)
    session.commit()
    session.close()
