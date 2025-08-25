from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from app.db.session import Base

class Feedback(Base):
    __tablename__ = "feedback"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    festival_id = Column(Integer, ForeignKey("festivals.id"), nullable=False)
    rating = Column(Integer, nullable=False)   # 1~5
    text = Column(Text)
    visit_context = Column(String(200))        # 예: "주말/가족/자차"
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User")
