from sqlalchemy import Column, Integer, String, DateTime, Boolean
from .db_sessions import Base
from datetime import datetime


class News(Base):
    __tablename__ = 'vk_news'

    id = Column(Integer, primary_key=True)
    vk_id = Column(String, nullable=False)
    title = Column(String, nullable=False)
    text = Column(String, nullable=False)
    image_url = Column(String, nullable=True)
    post_url = Column(String, nullable=False)
    published_at = Column(DateTime, nullable=False, default=datetime.now)
    is_visible = Column(Boolean, nullable=False, default=True)
