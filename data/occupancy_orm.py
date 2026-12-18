from datetime import datetime, timezone, timedelta
from sqlalchemy import Column, Integer, DateTime
from .db_sessions import Base


TZ_PLUS_5 = timezone(timedelta(hours=5))

def now_utc5():
    return datetime.now(TZ_PLUS_5)

class Occupancy(Base):
    __tablename__ = 'occupancy'

    id = Column(Integer, primary_key=True)
    people_count = Column(Integer, nullable=False)
    updated_at = Column(DateTime, nullable=False, default=datetime.now)
