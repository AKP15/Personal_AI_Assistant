from fastapi import APIRouter, HTTPException
from src.api.schemas import ChatRequest, ChatResponse
from src.agents.assistant_agent import PersonalAssistantAgent

router = APIRouter()
assistant = PersonalAssistantAgent()

@router.get("/health")
def health_check():
    return {"status": "ok"}

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        answer = assistant.chat(
                    user_input=request.message,
                    session_id=request.session_id,
                        )
        return ChatResponse(
                session_id=request.session_id,
                response=answer,
                            )
    
        except Exception:
            import logging
            logging.exception("AI Agent request failed")
            raise HTTPException(
                    status_code=500,
                    detail="Internal server error. Please try again later.",
                                )






