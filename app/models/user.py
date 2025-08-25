from sqlalchemy import Column, Integer, String, DateTime, func
from app.db.session import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    nickname = Column(String(50))
    home_city = Column(String(50))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
