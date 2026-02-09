from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.database import get_db
from src.models.logs import AILog
from src.schemas.log_schema import AIRequest, AIResponse
from src.services.openai_service import AIService

router = APIRouter()
ai_service = AIService() # Initialize our service

@router.post("/chat", response_model=AIResponse)
def chat_with_ai(request: AIRequest, db: Session = Depends(get_db)):
    # 1. Get response from OpenAI
    answer = ai_service.get_ai_completion(request.prompt)
    
    if "Error" in answer:
        raise HTTPException(status_code=500, detail=answer)

    # 2. Map to Database Model (Entity)
    new_log = AILog(
        user_prompt=request.prompt,
        ai_response=answer
    )

    # 3. Save to Postgres
    db.add(new_log)
    db.commit()
    db.refresh(new_log) # Get the generated ID back

    return new_log