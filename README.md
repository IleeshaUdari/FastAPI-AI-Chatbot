# 💬 NexusAI — Multi-Persona FastAPI AI Chatbot

## End-to-End Conversational AI Assistant with Multi-Persona Prompts & Modular FastAPI Architecture

An end-to-end AI chatbot platform powered by FastAPI, Pydantic, and Streamlit that supports dynamic multi-persona system prompts, stateful conversation history, and clean service-layer separation through an interactive chat interface.

The system combines:

- Modular REST API backend developed using Python and FastAPI (`main.py`, `chat_routes.py`, `chat_services.py`)
- Strict Pydantic request/response schemas and domain models (`schemeas/`, `models/`)
- Interactive multi-persona chat interface built with Streamlit (`app.py`)

---

# 📌 Project Overview

Standard single-prompt chatbots often fall short when users need specialized tone, role-specific expertise, or structured API integration due to:

- Rigid, one-size-fits-all assistant behavior
- Tightly coupled UI and LLM logic that is hard to scale or reuse
- Missing input/output validation across chat payloads
- Loss of conversational context across multi-turn interactions

This system delivers a decoupled, API-first conversational AI architecture where users can switch personas seamlessly while maintaining clean backend validation.

The chat intelligence is generated using:

- Modular FastAPI chat routing (`chat_routes.py` & `main.py`)
- Persona-driven LLM orchestration & conversation handling (`chat_services.py`)
- Pydantic schema validation & domain models (`schemeas/` & `models/`)
- Interactive Streamlit chat workspace (`app.py`)

---

# 🎯 Project Objectives

The objectives of this system are:

- Build a scalable, API-first conversational AI backend with FastAPI
- Support selectable AI personas for tailored communication styles and tasks
- Maintain multi-turn chat history and contextual continuity
- Enforce strict payload validation using Pydantic schemas and models
- Provide a clean, responsive Streamlit chat UI for real-time interaction

---

# 🧠 AI & Backend Architecture

## Modular Service Architecture

### FastAPI + Pydantic + Service Layer Separation

The system uses a structured `chat_routes` / `chat_services` / `models` / `schemeas` architecture because:

- Isolates HTTP API routing (`chat_routes.py`) from LLM prompt & inference logic (`chat_services.py`)
- Enforces strict request and response validation using Pydantic (`schemeas/`, `models/`)
- Allows the FastAPI backend to serve both Streamlit (`app.py`) and external web/mobile clients
- Simplifies adding new AI personas, models, and memory backends

---

# 🔍 Conversational & Persona Pipeline

The platform processes user messages across well-defined backend stages.

## Multi-Persona Prompt Engine

Includes:

- Dynamic persona selection (e.g., Technical Architect, Coding Assistant, General Advisor, Custom Roles)
- Role-specific system prompt injection
- Consistent tone and domain alignment across turns

---

## Stateful Conversation Management

Chat interactions are structured to preserve context:

- Multi-turn message history tracking (`user` and `assistant` roles)
- Context-aware prompt assembly inside `chat_services.py`
- Session-based chat reset and persona switching in the UI

---

## Schema Validation & Reliability

The API pipeline prevents malformed requests and unstable responses by:

- Validating incoming user messages, persona parameters, and chat history via `schemeas/`
- Structuring internal domain objects cleanly inside `models/`
- Handling backend inference errors gracefully with clear HTTP status responses

---

# 🏗 System Architecture

```text
User
 ↓
Streamlit Chat Interface (app.py)
 ↓
FastAPI Entry & Chat Routes (main.py → chat_routes.py)
 ↓
Pydantic Schema Validation (schemeas/ & models/)
 ↓
Chat Service & Persona Prompt Engine (chat_services.py)
 ↓
LLM Inference Backend
 ↓
Contextual AI Response
```

---

# 🖥 User Interface (Streamlit)

The frontend chat application was developed using:

## Streamlit

The UI allows users to chat with different AI personas and manage conversation sessions effortlessly.

Users can:

- Select and switch between multiple AI personas
- Send messages in a real-time conversational chat thread
- View formatted markdown responses and code blocks
- Clear or restart chat sessions cleanly

---

# ✨ UI Features

## Sidebar & Persona Controls

The user can configure:

- Active AI Persona selector
- Model / temperature parameters (if enabled)
- Clear conversation history button

---

## Chat Execution Process

The application:

1. Receives user prompt and selected persona in Streamlit (`app.py`)
2. Sends structured JSON payload to FastAPI (`main.py` $\rightarrow$ `chat_routes.py`)
3. Validates request data using schemas (`schemeas/` & `models/`)
4. Applies persona system prompt and conversation context (`chat_services.py`)
5. Generates and returns the AI response to the chat UI

---

## Output

The application displays:

- Real-time conversational chat bubbles
- Active persona indicator
- Structured markdown and code-formatted answers

---

# 🛠 Technology Stack

## Programming

- Python

## Backend & API

- FastAPI
- Uvicorn
- Pydantic (`schemeas/`, `models/`)

## AI & Conversational Logic

- LLM API / Prompt Orchestration (`chat_services.py`)
- Multi-Persona System Prompting

## Frontend

- Streamlit

## Development Tools

- Visual Studio Code
- Git

---

# 📂 Project Structure

```text
FastAPI-AI-Chatbot/
│
├── models/
│     Domain data models for chat messages & personas
│
├── schemeas/
│     Pydantic request & response validation schemas
│
├── app.py
│     Streamlit interactive multi-persona chatbot UI
│
├── main.py
│     FastAPI application entry point & middleware setup
│
├── chat_routes.py
│     FastAPI REST API endpoints for chat interactions
│
├── chat_services.py
│     Core conversational logic & persona prompt orchestration
│
├── requirements.txt
│     Project dependencies
│
└── README.md
```

---

# ⚙ Installation

## 1. Install dependencies

```bash
pip install -r requirements.txt
```

## 2. Configure environment variables

Set your LLM API key in a `.env` file or system environment:

```env
OPENAI_API_KEY=your_api_key_here
```

---

# ▶ Run Application

## Step 1: Start the FastAPI backend

```bash
uvicorn main:app --reload
```

## Step 2: Start the Streamlit frontend

```bash
streamlit run app.py
```

The application will open in your browser.

---

# 🔄 System Workflow

```text
User Message + Selected Persona
        ↓
Streamlit Frontend Request
        ↓
FastAPI Chat Router & Pydantic Validation
        ↓
Persona Prompt & History Assembly
        ↓
LLM Response Generation
        ↓
Validated JSON Response
        ↓
Streamlit Chat Display
```

---

# 📊 System Evaluation

The chatbot platform is evaluated using:

## Persona Consistency

Verifies that responses accurately reflect the selected persona's tone and domain focus.

---

## API Validation Reliability

Ensures 100% schema validation compliance across chat requests and responses.

---

## Response Latency

Measures FastAPI + LLM round-trip turnaround time during multi-turn conversations.

---

# 🌐 Repository Visibility

This is a **Public Repository**.

The source code, FastAPI routes, chat service layer, Pydantic schemas, and Streamlit UI are open for portfolio review and demonstration.

---

# 🚀 Future Improvements

Future upgrades:

- Persistent database storage (PostgreSQL / SQLite) for saved chat threads
- Custom user-created persona builder in the UI
- Streaming token-by-token responses via Server-Sent Events (SSE)
- RAG document upload support per chat session
- Docker containerization for cloud deployment
- User authentication & JWT session management

---

# 👨‍💻 Developed By

 FastAPI + Multi-Persona AI + Streamlit Application Built ❤️ by <a href="https://github.com/IleeshaUdari"><strong>M.G.Ileesha Udari Sasmitha</strong></a>
````[cite: 8]
