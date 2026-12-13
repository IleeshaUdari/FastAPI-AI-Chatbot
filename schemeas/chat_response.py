from typing import Optional
from pydantic import BaseModel


class ChatResponse(BaseModel):
    response: str
    model: str = "gpt-4o-mini"
    mode: str = "openai"
    latency_ms: Optional[float] = None
    history_count: Optional[int] = None
