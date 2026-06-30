import os
from pathlib import Path
from typing import Set

from dotenv import load_dotenv


load_dotenv(
    dotenv_path=Path(__file__).resolve().parents[2] / ".env",
    override=True,
)


def _env_bool(name: str, default: bool = True) -> bool:
    val = os.getenv(name)
    if val is None:
        return default
    return val.strip().lower() not in {"false", "0", "no", "off"}


def get_allowed_origins() -> Set[str]:
    # Keep flexible for local dev; frontend can set VITE_API_URL separately.
    frontend_origin = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173").strip()
    return {
        frontend_origin,
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    }


class Settings:
    # Google AI Studio keys can be stored under either name.
    GEMINI_API_KEY: str | None = (
        os.environ.get("GEMINI_API_KEY")
        or os.environ.get("GOOGLE_API_KEY")
        or os.environ.get("GEMENIE_API_KEY")
    )
    GOOGLE_API_KEY: str | None = os.environ.get("GOOGLE_API_KEY")

    # Optional: model can be swapped later without code changes.
    GEMINI_MODEL: str = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")

    # CORS
    ALLOWED_ORIGINS: Set[str] = get_allowed_origins()
    FRONTEND_ORIGIN: str = os.environ.get("FRONTEND_ORIGIN", "http://localhost:5173")

    # TLS verification toggle (useful if you run into local cert issues)
    GEMINI_API_VERIFY_TLS: bool = _env_bool("GEMINI_API_VERIFY_TLS", True)

    # Request safety knobs
    GEMINI_MAX_OUTPUT_TOKENS: int = int(os.environ.get("GEMINI_MAX_OUTPUT_TOKENS", "700"))
