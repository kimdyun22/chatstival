# Chatstival Docker Starter

## Run (first time)
```bash
cd infra/docker
docker compose up --build
```
- API: http://localhost:8000
- Docs (Swagger): http://localhost:8000/docs
- Health: http://localhost:8000/health
- pgAdmin: http://localhost:5050  (login: admin@local / admin)

## .env
Copy `.env.example` to `.env` in repository root and set values.

## Dev notes
- Hot reload is enabled via volumes.
- Edit Python files under `app/` on your host; container reloads automatically.
- Stop: `Ctrl+C` then `docker compose down`.
