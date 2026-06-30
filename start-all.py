#!/usr/bin/env python3
"""
Start both backend and frontend for FitCoach AI project
"""

import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BACKEND = ROOT / "backend"
FRONTEND = ROOT / "frontend"


def backend_python():
    """Get the Python executable path from the backend venv"""
    if os.name == "nt":
        venv_python = BACKEND / ".venv" / "Scripts" / "python.exe"
    else:
        venv_python = BACKEND / ".venv" / "bin" / "python"
    
    return str(venv_python if venv_python.exists() else sys.executable)


def start_backend():
    """Start the backend server"""
    print("\n🚀 Starting Backend...")
    python_exe = backend_python()
    
    # Check if .env exists, if not create from example
    env_file = BACKEND / ".env"
    if not env_file.exists():
        example_file = BACKEND / ".env.example"
        if example_file.exists():
            import shutil
            shutil.copyfile(example_file, env_file)
            print(f"✅ Created {env_file} from .env.example")
            print("⚠️  Don't forget to add your GEMINI_API_KEY to backend/.env")
    
    backend_process = subprocess.Popen(
        [python_exe, "-m", "uvicorn", "app.main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"],
        cwd=str(BACKEND),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    return backend_process


def start_frontend():
    """Start the frontend development server"""
    print("🚀 Starting Frontend...")
    
    # Check if node_modules exist
    node_modules = FRONTEND / "node_modules"
    if not node_modules.exists():
        print("📦 Installing frontend dependencies...")
        subprocess.run(["npm", "install"], cwd=str(FRONTEND), check=True)
    
    frontend_process = subprocess.Popen(
        ["npm", "run", "dev"],
        cwd=str(FRONTEND),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    return frontend_process


def main():
    """Start both services"""
    print("=" * 50)
    print("🎯 FitCoach AI - Full Stack Startup")
    print("=" * 50)
    
    try:
        backend_proc = start_backend()
        time.sleep(2)  # Give backend time to start
        
        frontend_proc = start_frontend()
        
        print("\n" + "=" * 50)
        print("✅ Services Started!")
        print("=" * 50)
        print("🌐 Frontend:  http://localhost:5173")
        print("🔌 Backend:   http://localhost:8000")
        print("📚 API Docs:  http://localhost:8000/docs")
        print("=" * 50)
        print("\nPress Ctrl+C to stop all services\n")
        
        # Wait for both processes
        backend_proc.wait()
        frontend_proc.wait()
        
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down...")
        backend_proc.terminate()
        frontend_proc.terminate()
        backend_proc.wait(timeout=5)
        frontend_proc.wait(timeout=5)
        print("✅ Services stopped")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
