import os
import time
from typing import Optional, Tuple
import requests
from dotenv import load_dotenv

from models.chat_models import ChatMessage

load_dotenv(".env")

API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_API_URL = "https://api.openai.com/v1/chat/completions"

DEFAULT_SYSTEM_PROMPT = "You are a helpful, concise, and insightful AI assistant."

# In-memory conversation store
messages: list[ChatMessage] = [
    ChatMessage(role="system", content=DEFAULT_SYSTEM_PROMPT)
]


def _generate_demo_response(user_message: str, model: str) -> str:
    """Fallback response generator when OPENAI_API_KEY is not configured."""
    lower = user_message.lower()
    if "fastapi" in lower:
        return (
            "**FastAPI** is a modern, high-performance Python web framework for building APIs:\n\n"
            "- **Automatic OpenAPI & Swagger UI** at `/docs`\n"
            "- **Pydantic v2 validation** for request/response schemas\n"
            "- **Async-first** architecture powered by Starlette & Uvicorn\n\n"
            "*(Running in Demo Mode — add `OPENAI_API_KEY` to `.env` for live OpenAI responses.)*"
        )
    if "hello" in lower or "hi" in lower or "hey" in lower:
        return (
            f"Hello! I'm running on the **FastAPI + Streamlit** stack (`{model}`). "
            "Ask me anything about Python, system design, or software engineering!"
        )
    return (
        f"**[Demo Mode | {model}]** You asked: *\"{user_message}\"*\n\n"
        "The FastAPI backend received your message, validated it with Pydantic, "
        "stored it in conversation memory, and returned this structured response. "
        "To connect live GPT models, set `OPENAI_API_KEY` in your `.env` file."
    )


def chat_with_ai(
    user_message: str,
    model: str = "gpt-4o-mini",
    temperature: float = 0.7,
    system_prompt: Optional[str] = None,
) -> Tuple[str, str, float]:
    """Send conversation to OpenAI (or Demo Mode fallback) and return (reply, mode, latency_ms)."""
    start_time = time.perf_counter()

    if system_prompt and messages and messages[0].role == "system":
        messages[0] = ChatMessage(role="system", content=system_prompt)

    messages.append(ChatMessage(role="user", content=user_message))

    mode = "openai"
    if not API_KEY or API_KEY.strip() in {"", "your_openai_api_key_here"}:
        ai_response = _generate_demo_response(user_message, model)
        mode = "demo"
    else:
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        }
        message_data = [msg.model_dump() for msg in messages]
        try:
            response = requests.post(
                OPENAI_API_URL,
                headers=headers,
                json={
                    "model": model,
                    "messages": message_data,
                    "temperature": temperature,
                },
                timeout=30,
            )
            response.raise_for_status()
            data = response.json()
            ai_response = data["choices"][0]["message"]["content"]
        except requests.RequestException:
            ai_response = _generate_demo_response(user_message, model)
            mode = "demo"

    messages.append(ChatMessage(role="assistant", content=ai_response))
    latency_ms = round((time.perf_counter() - start_time) * 1000, 2)
    return ai_response, mode, latency_ms


def get_history() -> list[ChatMessage]:
    return messages


def clear_history(system_prompt: Optional[str] = None) -> list[ChatMessage]:
    global messages
    prompt = system_prompt or DEFAULT_SYSTEM_PROMPT
    messages = [ChatMessage(role="system", content=prompt)]
    return messages
