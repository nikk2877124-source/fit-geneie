from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Always load backend/.env regardless of current working directory.
# Best-effort dotenv loading (OS env remains the source of truth)
# backend/app/main.py -> parents[0]=main.py, [1]=app, [2]=backend
# backend/.env is in parents[1] of app/ directory.
_dotenv_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(dotenv_path=str(_dotenv_path), override=True)

from .core.config import Settings
from .routes.chat import router as chat_router



app = FastAPI(
    title="FitCoach AI API",
    description="FastAPI backend for the FitCoach AI fitness coach chat app.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=list(Settings.ALLOWED_ORIGINS),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)


@app.get("/")
def health_check():
    return {"status": "ok", "app": "FitCoach AI"}
