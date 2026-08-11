# Fit Genie

Fit Genie is an AI-powered fitness coach built with FastAPI and the Gemini API. It provides secure user authentication, personalized workout and nutrition guidance, an AI chat assistant, and user profile management to help you build healthier habits.

This repository contains the backend service for Fit Genie — a starting point for building an intelligent fitness assistant that can be extended with a frontend, mobile app, or integrations.

## Features

- Secure user authentication (JWT-based)
- Personalized workout plan generation
- Nutrition recommendations and meal suggestions
- AI chat assistant powered by the Gemini API for conversational guidance
- User profile and progress tracking
- RESTful API with OpenAPI (Swagger) docs

## Tech stack

- Python 3.10+
- FastAPI
- HTTPX / Requests (for calling external APIs)
- Pydantic for data validation
- SQLAlchemy / an ORM of your choice (optional)
- Gemini API (for AI responses)

## Quick start (Local)

1. Clone the repository

   git clone https://github.com/nikk2877124-source/fit-geneie.git
   cd fit-geneie

2. Create and activate a virtual environment

   python -m venv .venv
   source .venv/bin/activate   # macOS / Linux
   .venv\Scripts\activate    # Windows

3. Install dependencies

   pip install -r requirements.txt

4. Create a `.env` file in the project root with the required environment variables (example below)

5. Run the app with Uvicorn

   uvicorn main:app --reload

6. Open the interactive API docs

   - Swagger UI: http://127.0.0.1:8000/docs
   - ReDoc: http://127.0.0.1:8000/redoc

## Environment variables

Create a `.env` file (or export these variables) and populate with your values. Example:

```
DATABASE_URL=sqlite+aiosqlite:///./dev.db   # or your preferred database URL
SECRET_KEY=replace_with_secure_random_string
GEMINI_API_KEY=your_gemini_api_key_here
PORT=8000
```

Adjust names to match the variables used in your project.

## Configuration & Extensibility

- Swap or configure the database backend via `DATABASE_URL`.
- Replace or extend authentication with OAuth providers if needed.
- Extend the AI assistant by updating the Gemini API integration layer — add system prompts, personalization, or safety filters.

## API Endpoints

Documented via OpenAPI. After running the app visit `/docs` for details on available endpoints, request/response models, and example payloads.

Common endpoints (may vary by implementation):

- `POST /auth/register` — create a new user
- `POST /auth/login` — obtain JWT tokens
- `GET /users/me` — get current user profile
- `POST /workouts/generate` — request a personalized workout
- `POST /nutrition/recommend` — request meal or nutrition suggestions
- `POST /chat` — interact with the AI assistant

If your app uses different paths, update this section accordingly.

## Testing

Add and run tests with your preferred test runner. Example:

```
pytest
```

## Docker (optional)

Add a Dockerfile and docker-compose.yml if you want containerized development and deployment. A basic flow:

```
docker build -t fit-genie:latest .
docker run --env-file .env -p 8000:8000 fit-genie:latest
```

## Deployment

You can deploy this FastAPI app to services like: Heroku, Fly.io, Render, Vercel (serverless functions), or container platforms (AWS ECS, Google Cloud Run). Ensure you set environment variables securely in your provider.

## Contributing

Contributions are welcome. Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feat/your-feature`)
3. Commit your changes (`git commit -m "Add feature"`)
4. Push to your branch (`git push origin feat/your-feature`)
5. Open a Pull Request describing your changes

Follow the repository's code style and add tests for new behavior.

## License

Specify a license for your project (e.g., MIT). If you don't have one yet, add a `LICENSE` file.

## Contact

Maintainer: nikk2877124-source

Questions, feature requests, or bug reports — please open an issue in this repository.
