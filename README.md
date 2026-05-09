# Portal Mega (Paridhi API)

This repository contains a small **FastAPI** backend service (“Paridhi 2026 API”). It provides:

- User registration and login (JWT-based)
- Fetching the authenticated user profile
- A simple admin-only dashboard endpoint

## Tech Stack

- **FastAPI** (REST API)
- **Uvicorn** (ASGI server)
- **SQLAlchemy** (database ORM)
- **PostgreSQL** driver: `psycopg[binary]`
- **JWT auth**: `python-jose`
- **Password hashing**: `passlib[bcrypt]`
- **Pydantic v2** (request/response models)
- **python-dotenv** (environment variable loading)

## Project Structure

- `paridhi-api/app/main.py`
  - FastAPI app entrypoint
  - Creates DB tables on startup
  - Registers routers: `auth`, `users`, `admin`
- `paridhi-api/app/database.py`
  - SQLAlchemy engine + session factory
  - Loads environment from `.env`
- `paridhi-api/app/models.py`
  - `User` model
- `paridhi-api/app/schemas.py`
  - Pydantic schemas for requests/responses
- `paridhi-api/app/routers/auth.py`
  - `POST /auth/register`
  - `POST /auth/login`
- `paridhi-api/app/routers/users.py`
  - `GET /api/user/profile`
- `paridhi-api/app/routers/admin.py`
  - `GET /api/admin/dashboard`
- `paridhi-api/Dockerfile`
  - Container build and startup

## Prerequisites

- Python 3.13+ (Docker image uses `python:3.13-slim`)
- A PostgreSQL database

## Environment Variables

Create a `.env` file inside `paridhi-api/`.

Required:

- `DATABASE_URL` (SQLAlchemy connection string for Postgres)
- `SECRET_KEY` (JWT signing key)

Optional:

- `ALGORITHM` (defaults to `HS256`)
- `ACCESS_TOKEN_EXPIRE_MINUTES` (defaults to `60`)

Example `.env`:

```env
DATABASE_URL=postgresql+psycopg://USER:PASSWORD@HOST:5432/DBNAME
SECRET_KEY=your-very-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

## Setup (Local)

### 1) Install dependencies

```bash
cd paridhi-api
pip install -r requirements.txt
```

### 2) Run the server

```bash
cd paridhi-api
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Then open:

- Swagger UI: `http://localhost:8000/docs`

## API Endpoints

### Register

`POST /auth/register`

Body:

- `username` (string)
- `email` (email)
- `password` (string)

Behavior:

- Creates a user with role `USER`.

### Login

`POST /auth/login`

Body:

- `email` (email)
- `password` (string)

Response:

- `token` (JWT)
- `type`: `Bearer`

### Get User Profile (Authenticated)

`GET /api/user/profile`

Headers:

- `Authorization: Bearer <token>`

Response:

- `id`, `username`, `email`, `role`

### Admin Dashboard (Authenticated + Admin role)

`GET /api/admin/dashboard`

Headers:

- `Authorization: Bearer <token>`

Behavior:

- Requires `role == "ADMIN"`.

Response:

- Example payload:
  - `status`
  - `activeUsers`

## Docker

Build and run:

```bash
cd paridhi-api
docker build -t paridhi-api .
docker run -p 8000:8000 --env-file .env paridhi-api
```

## Tests

The repository includes `pytest` and `pytest-asyncio` in `requirements.txt`.
If test files exist under `paridhi-api/tests/`, run:

```bash
cd paridhi-api
pytest
```

## Notes

- Tables are created automatically on startup via:
  - `Base.metadata.create_all(bind=engine)` in `app/main.py`.
- Users are stored in the `users` table with fields:
  - `id`, `username`, `email`, `hashed_password`, `role`


