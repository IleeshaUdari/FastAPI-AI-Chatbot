from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from chat_routes import router as chat_router

app = FastAPI(
    title="AI Chatbot API",
    description="End-to-End AI Chatbot using FastAPI & Streamlit",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)


@app.get("/")
def root():
    return {"message": "AI Chatbot API is running"}


@app.get("/health")
def health():
    return {"status": "ok"}
