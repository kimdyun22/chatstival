from sqlalchemy import Column, Integer, String, Float, Date, DateTime, func
from app.db.session import Base

class Festival(Base):
    __tablename__ = "festivals"
    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False, index=True)
    city = Column(String(60), index=True)
    lat = Column(Float)
    lng = Column(Float)
    start_date = Column(Date)
    end_date = Column(Date)
    tags = Column(String(200))       # "예술,전시" 등
    source_url = Column(String(300))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
