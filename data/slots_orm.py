from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from .db_sessions import Base


class Slot(Base):
    __tablename__ = 'slots'

    id = Column(Integer, primary_key=True)
    trainer_id = Column(Integer, ForeignKey('trainers.id'), nullable=False)
    dt = Column(DateTime, nullable=False)
    status = Column(String, nullable=False, default='free')

    trainer = relationship('Trainer', back_populates='slots')
    bookings = relationship('Booking', back_populates='slot')
