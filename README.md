# FitCoach AI Backend

Backend-only FastAPI API for testing the FitCoach AI coach.

## Project Structure

```text
fit geneie/
  backend/
    app/
      main.py
      core/
      models/
      routes/
      services/
    .env.example
    requirements.txt
  start.py
```

## Setup

```powershell
cd "C:\Users\asus\Desktop\fit geneie"
cd backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Open `backend/.env` and add your Gemini API key:

```env
GEMINI_API_KEY=your_key_here
# GOOGLE_API_KEY=your_key_here also works
GEMINI_MODEL=gemini-2.5-flash
GEMINI_API_VERIFY_TLS=true
GEMINI_MAX_OUTPUT_TOKENS=700
```

## Run Backend

From the project root:

```powershell
python start.py
```

Or directly:

```powershell
cd backend
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Test Backend

Health check:

```text
http://localhost:8000
```

Interactive API docs:

```text
http://localhost:8000/docs
```

Test chat from PowerShell:

```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/chat" -Method POST -ContentType "application/json" -Body '{"message":"Create a beginner workout plan"}'
```
