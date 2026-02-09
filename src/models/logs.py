from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from src.database import Base

class AILog(Base):
    __tablename__ = "ai_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_prompt = Column(String)
    ai_response = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)