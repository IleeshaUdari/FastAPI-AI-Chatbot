import os
from datetime import datetime
import requests
import streamlit as st

API_BASE_URL = os.getenv("FASTAPI_URL", "http://127.0.0.1:8001")

PERSONAS = {
    "Helpful Assistant": "You are a helpful, concise, and insightful AI assistant.",
    "Senior Software Engineer": "You are a senior software engineer. Give clean, production-grade architectural and coding advice.",
    "Technical Interviewer": "You are a technical interviewer. Ask sharp follow-up questions and evaluate answers constructively.",
    "Creative Strategist": "You are a creative strategist. Think outside the box and propose bold, practical ideas.",
    "Custom": "",
}

st.set_page_config(
    page_title="NexusAI • FastAPI Chatbot",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS with high-contrast buttons, cards, and clean dark theme
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #111827 50%, #1e1b4b 100%);
        color: #f8fafc;
    }
    .hero-card {
        background: linear-gradient(120deg, rgba(99, 102, 241, 0.25), rgba(16, 185, 129, 0.16));
        border: 1px solid rgba(148, 163, 184, 0.28);
        border-radius: 16px;
        padding: 1.5rem 1.8rem;
        margin-bottom: 1.2rem;
        backdrop-filter: blur(10px);
    }
    .hero-title {
        font-size: 2rem;
        font-weight: 800;
        background: linear-gradient(90deg, #a5b4fc, #34d399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    .hero-sub {
        color: #e2e8f0;
        font-size: 1rem;
        margin-top: 0.4rem;
    }
    .guide-card {
        background: rgba(30, 41, 59, 0.78);
        border: 1px solid rgba(148, 163, 184, 0.22);
        border-radius: 12px;
        padding: 1rem 1.1rem;
        height: 100%;
    }
    .guide-step {
        font-size: 0.78rem;
        font-weight: 700;
        color: #34d399;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .guide-title {
        font-size: 1.02rem;
        font-weight: 700;
        color: #f8fafc;
        margin: 0.25rem 0;
    }
    .guide-desc {
        font-size: 0.86rem;
        color: #cbd5e1;
        margin: 0;
    }
    .status-pill {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
        margin-top: 0.5rem;
    }
    .status-online {
        background: rgba(16, 185, 129, 0.18);
        color: #34d399;
        border: 1px solid rgba(52, 211, 153, 0.45);
    }
    .status-offline {
        background: rgba(239, 68, 68, 0.18);
        color: #f87171;
        border: 1px solid rgba(248, 113, 113, 0.45);
    }
    /* Fix button contrast on dark background */
    div.stButton > button {
        background: linear-gradient(135deg, #1e293b 0%, #312e81 100%);
        color: #f8fafc !important;
        border: 1px solid rgba(129, 140, 248, 0.45);
        border-radius: 10px;
        padding: 0.65rem 1rem;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        background: linear-gradient(135deg, #312e81 0%, #4338ca 100%);
        border-color: #34d399;
        transform: translateY(-1px);
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def check_backend_health() -> bool:
    try:
        res = requests.get(f"{API_BASE_URL}/health", timeout=2)
        return res.status_code == 200
    except requests.RequestException:
        return False


def send_chat_message(message: str, model: str, temperature: float, system_prompt: str) -> dict:
    payload = {
        "message": message,
        "model": model,
        "temperature": temperature,
        "system_prompt": system_prompt or None,
    }
    res = requests.post(f"{API_BASE_URL}/chat/", json=payload, timeout=35)
    res.raise_for_status()
    return res.json()


def clear_backend_history() -> None:
    try:
        requests.delete(f"{API_BASE_URL}/chat/history", timeout=3)
    except requests.RequestException:
        pass


# Session state initialization
if "messages" not in st.session_state:
    st.session_state.messages = []
if "latencies" not in st.session_state:
    st.session_state.latencies = []
if "last_mode" not in st.session_state:
    st.session_state.last_mode = "ready"

backend_online = check_backend_health()

# Sidebar
with st.sidebar:
    st.markdown("### ⚡ Control Center")
    if backend_online:
        st.markdown('<span class="status-pill status-online">● FastAPI Backend Online</span>', unsafe_allow_html=True)
    else:
        st.markdown('<span class="status-pill status-offline">● Backend Offline</span>', unsafe_allow_html=True)

    st.divider()
    persona_name = st.selectbox(
        "🎭 AI Persona",
        list(PERSONAS.keys()),
        help="Changes the system prompt sent to the FastAPI backend.",
    )
    if persona_name == "Custom":
        system_prompt = st.text_area("Custom System Prompt", value="You are a helpful AI assistant.", height=90)
    else:
        system_prompt = PERSONAS[persona_name]

    model = st.selectbox("🧠 Model", ["gpt-4o-mini", "gpt-4o", "gpt-3.5-turbo"])
    temperature = st.slider(
        "🌡️ Temperature",
        min_value=0.0,
        max_value=1.5,
        value=0.7,
        step=0.1,
        help="Lower = more focused, Higher = more creative.",
    )

    st.divider()
    st.markdown("### 📊 Session Telemetry")
    col1, col2 = st.columns(2)
    avg_latency = round(sum(st.session_state.latencies) / len(st.session_state.latencies), 1) if st.session_state.latencies else 0.0
    with col1:
        st.metric("Turns", len(st.session_state.messages) // 2)
    with col2:
        st.metric("Avg Latency", f"{avg_latency} ms")
    st.caption(f"Active Mode: `{st.session_state.last_mode}`")

    with st.expander("🔌 API Endpoints"):
        st.code(
            f"POST   {API_BASE_URL}/chat/\n"
            f"GET    {API_BASE_URL}/chat/history\n"
            f"DELETE {API_BASE_URL}/chat/history\n"
            f"GET    {API_BASE_URL}/health",
            language="text",
        )

    st.divider()
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        clear_backend_history()
        st.session_state.messages = []
        st.session_state.latencies = []
        st.rerun()

    if st.session_state.messages:
        md_export = "\n\n".join(
            f"**{m['role'].upper()}** ({m.get('time', '')}):\n{m['content']}"
            for m in st.session_state.messages
        )
        st.download_button(
            "📥 Export Chat (.md)",
            data=md_export,
            file_name=f"chat_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
            mime="text/markdown",
            use_container_width=True,
        )

# Hero Header
st.markdown(
    """
    <div class="hero-card">
        <div class="hero-title">NexusAI • FastAPI + Streamlit Chatbot</div>
        <div class="hero-sub">
            End-to-end conversational AI powered by a FastAPI REST backend, Pydantic v2 validation, and an interactive Streamlit interface.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Onboarding guide + Quick-start prompts when empty
if not st.session_state.messages:
    g_cols = st.columns(3)
    with g_cols[0]:
        st.markdown(
            """
            <div class="guide-card">
                <div class="guide-step">Step 1</div>
                <div class="guide-title">🎭 Pick Persona & Model</div>
                <p class="guide-desc">Use the left Control Center to switch AI roles, model, and temperature.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with g_cols[1]:
        st.markdown(
            """
            <div class="guide-card">
                <div class="guide-step">Step 2</div>
                <div class="guide-title">💬 Start a Conversation</div>
                <p class="guide-desc">Click any quick prompt below or type your own question at the bottom.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with g_cols[2]:
        st.markdown(
            """
            <div class="guide-card">
                <div class="guide-step">Step 3</div>
                <div class="guide-title">📊 Track & Export</div>
                <p class="guide-desc">Monitor live response latency in the sidebar and export your chat as Markdown.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### 💡 Try a quick prompt:")
    q_cols = st.columns(3)
    quick_prompts = [
        "Explain why FastAPI is great for AI APIs",
        "Give me 3 Python clean-code best practices",
        "Hello! What can you help me with today?",
    ]
    for idx, qp in enumerate(quick_prompts):
        if q_cols[idx].button(qp, use_container_width=True):
            st.session_state.pending_prompt = qp
            st.rerun()

# Render chat history
for msg in st.session_state.messages:
    avatar = "🧑‍💻" if msg["role"] == "user" else "⚡"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])
        if msg.get("meta"):
            st.caption(msg["meta"])

# Handle input (either from chat_input or quick-start button)
user_input = st.chat_input("Ask anything...")
if not user_input and "pending_prompt" in st.session_state:
    user_input = st.session_state.pop("pending_prompt")

if user_input:
    now_str = datetime.now().strftime("%H:%M:%S")
    st.session_state.messages.append({"role": "user", "content": user_input, "time": now_str})
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(user_input)

    with st.chat_message("assistant", avatar="⚡"):
        if not backend_online:
            err_msg = "FastAPI backend is offline. Please start `uvicorn main:app --port 8001`."
            st.error(err_msg)
        else:
            with st.spinner("Thinking..."):
                try:
                    data = send_chat_message(user_input, model, temperature, system_prompt)
                    reply = data["response"]
                    latency = data.get("latency_ms", 0.0)
                    mode = data.get("mode", "openai")
                    st.session_state.latencies.append(latency)
                    st.session_state.last_mode = mode
                    meta = f"`{model}` • `{mode}` • {latency} ms • {now_str}"
                    st.markdown(reply)
                    st.caption(meta)
                    st.session_state.messages.append(
                        {"role": "assistant", "content": reply, "time": now_str, "meta": meta}
                    )
                except requests.RequestException as exc:
                    st.error(f"API Error: {exc}")
