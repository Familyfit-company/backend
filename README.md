# backend

Django 5 + DRF + JWT + Postgres. Serves on `http://localhost:8000`.

## Run

```
cp .env.example .env
docker compose up --build
```

CORS allows `http://localhost:5173` by default — change `CORS_ALLOWED_ORIGINS` in `.env` if the frontend runs elsewhere.
