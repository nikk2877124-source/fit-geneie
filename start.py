import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BACKEND = ROOT / "backend"


def backend_python():
    if os.name == "nt":
        venv_python = BACKEND / ".venv" / "Scripts" / "python.exe"
    else:
        venv_python = BACKEND / ".venv" / "bin" / "python"

    return str(venv_python if venv_python.exists() else Path(sys.executable))


def ensure_env_file():
    example_path = BACKEND / ".env.example"
    env_path = BACKEND / ".env"

    if env_path.exists():
        return

    if not example_path.exists():
        print("Missing backend/.env.example")
        sys.exit(1)

    shutil.copyfile(example_path, env_path)
    print("Created backend/.env from backend/.env.example")


def main():
    ensure_env_file()

    backend_env = (BACKEND / ".env").read_text(encoding="utf-8")
    if "your_key_here" in backend_env:
        print("Add your real Gemini API key to backend/.env before using /api/chat.\n")

    command = [
        backend_python(),
        "-m",
        "uvicorn",
        "app.main:app",
        "--reload",
        "--host",
        "0.0.0.0",
        "--port",
        "8000",
    ]

    print("Starting FitCoach AI backend...")
    print("Backend: http://localhost:8000")
    print("Docs:    http://localhost:8000/docs")
    print("Chat:    POST http://localhost:8000/api/chat\n")

    subprocess.run(command, cwd=BACKEND, check=False)


if __name__ == "__main__":
    main()
