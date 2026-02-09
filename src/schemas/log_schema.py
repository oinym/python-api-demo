from pydantic import BaseModel
from datetime import datetime

class AIRequest(BaseModel):
    prompt: str

class AIResponse(BaseModel):
    id: int
    user_prompt: str
    ai_response: str
    created_at: datetime

    class Config:
        from_attributes = True # This tells Pydantic to read data from SQLAlchemy models