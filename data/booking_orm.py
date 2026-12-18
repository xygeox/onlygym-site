from sqlalchemy import Column, Integer, ForeignKey, String
from sqlalchemy.orm import relationship
from .db_sessions import Base


class Booking(Base):
    __tablename__ = 'booking'

    id = Column(Integer, primary_key=True)
    slot_id = Column(Integer, ForeignKey('slots.id'), nullable=False)
    training_type = Column(String, nullable=False)
    client_name = Column(String, nullable=False)
    client_phone = Column(String, nullable=False)

    slot = relationship('Slot', back_populates='bookings')
