from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from .db_sessions import Base


class Trainer(Base):
    __tablename__ = 'trainers'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price_solo_hour = Column(Integer, nullable=False)
    price_split_hour = Column(Integer, nullable=False)
    description = Column(String, nullable=False)

    slots = relationship('Slot', back_populates='trainer')
