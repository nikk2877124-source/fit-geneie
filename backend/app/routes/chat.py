
from fastapi import APIRouter, HTTPException

from ..models.chat import ChatRequest, ChatResponse
from ..services.gemini_client import generate_reply


router = APIRouter()


@router.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    user_message = (request.message or "").strip()
    if not user_message:
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    try:
        reply = generate_reply(user_message)
    except HTTPException as e:
        # Normalize known configuration errors for user-friendly output
        raise e
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Gemini request failed: {str(e)}") from e

    return ChatResponse(response=reply)
