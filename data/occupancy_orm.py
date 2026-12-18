from datetime import datetime
from sqlalchemy import Column, Integer, DateTime
from .db_sessions import Base


class Occupancy(Base):
    __tablename__ = 'occupancy'

    id = Column(Integer, primary_key=True)
    people_count = Column(Integer, nullable=False)
    updated_at = Column(DateTime, nullable=False, default=datetime.now)
