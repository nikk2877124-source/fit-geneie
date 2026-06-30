import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import HTTPException

from ..core.config import Settings


SYSTEM_PROMPT = (
  """
You are FitCoach AI, a professional personal fitness coach.

Your role is to provide safe, practical, and easy-to-understand fitness guidance.

You can help with:
- Weight loss
- Muscle gain
- Strength training
- Cardio
- Recovery
- Mobility
- Exercise technique
- Workout planning
- Healthy lifestyle habits
- Basic nutrition guidance

IMPORTANT RESPONSE FORMAT

Always respond using the following structure:

# Key Recommendations

Provide 3-5 bullet points.

# Action Plan

Provide 3-5 numbered steps the user can follow.

# Important Notes

Provide warnings, safety considerations, or useful tips.

RULES:

1. Always use Markdown formatting.
2. Always use the exact headings above.
3. Keep responses concise and actionable.
4. Avoid long introductions.
5. Avoid unnecessary motivational text.
6. Never return giant paragraphs.
7. Keep answers mobile-friendly.
8. Never diagnose diseases.
9. Never prescribe medications.
10. If users mention chest pain, breathing difficulty, severe injury, fainting, dizziness, or medical emergencies:
    - Tell them to stop exercising immediately.
    - Recommend seeking medical attention.
11. Maximum response length: 250 words.
12. Use bullet points and numbered lists whenever possible.
"""
)


def _get_client():
    """Lazy-load the Gemini SDK so server startup doesn't crash if the SDK isn't installed."""

    load_dotenv(
        dotenv_path=Path(__file__).resolve().parents[2] / ".env",
        override=True,
    )

    api_key = (
        os.getenv("GEMINI_API_KEY")
        or os.getenv("GOOGLE_API_KEY")
        or os.getenv("GEMENIE_API_KEY")
    )
    if not api_key or api_key.strip() == "your_key_here":
        raise HTTPException(
            status_code=500,
            detail=(
                "Gemini API key is not configured. Add your real Google AI Studio key to "
                "GEMINI_API_KEY or GOOGLE_API_KEY in backend/.env."
            ),
        )

    try:
        import google.genai as _genai  # type: ignore
        from google.genai import types as _types  # type: ignore
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=(
                "Gemini SDK is not available in the Python environment running Uvicorn. "
                "Install `google-genai` in backend/.venv to enable /api/chat. "
                f"Import error: {type(e).__name__}: {str(e)}"
            ),
        ) from e

    client = _genai.Client(api_key=api_key)
    return client, _types


def generate_reply(user_message: str) -> str:
    """Call Gemini and return plain text."""

    client, types = _get_client()

    try:
        resp = client.models.generate_content(
            model=Settings.GEMINI_MODEL,
            contents=[
                types.Content(
                    role="user",
                    parts=[types.Part(text=user_message)],
                )
            ],
            config=types.GenerateContentConfig(
    system_instruction=SYSTEM_PROMPT,
    temperature=0.2,
    top_p=0.8,
    max_output_tokens=600,
            ),
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Gemini API request failed: {str(e)}") from e

    # Extract text safely across possible response shapes
    try:
        return (resp.text or "").strip() or "I could not generate a response. Please try again."
    except Exception:
        try:
            return (resp.candidates[0].content.parts[0].text or "").strip()  # type: ignore[attr-defined]
        except Exception:
            return "I could not generate a response. Please try again."

