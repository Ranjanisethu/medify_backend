from sqlalchemy import Column, Integer, String, Date
from sqlalchemy.orm import declarative_base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import date

Base = declarative_base()

class Meeting(Base):
    __tablename__ = "meetings"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    meeting_date = Column(Date)

engine = create_engine("sqlite:///meetings.db")
Base.metadata.create_all(engine)

SessionLocal = sessionmaker(bind=engine)
