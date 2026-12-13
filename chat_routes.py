from fastapi import APIRouter

from schemeas.chat_request import ChatRequest
from schemeas.chat_response import ChatResponse
from chat_services import chat_with_ai, get_history, clear_history

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):
    ai_response, mode, latency_ms = chat_with_ai(
        user_message=request.message,
        model=request.model,
        temperature=request.temperature,
        system_prompt=request.system_prompt,
    )
    history = get_history()
    return ChatResponse(
        response=ai_response,
        model=request.model,
        mode=mode,
        latency_ms=latency_ms,
        history_count=len([m for m in history if m.role != "system"]),
    )


@router.get("/history")
def get_all_history():
    history = get_history()
    return {"messages": [m.model_dump() for m in history]}


@router.delete("/history")
def clear_chat_history():
    clear_history()
    return {"message": "History is cleared"}
