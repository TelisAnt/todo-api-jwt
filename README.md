# Todo REST API (Θεμα 2)
REST API for todo lists with items, built with FastAPI. Layers: controller, service, repository.
Live: https://todo-api-jwt.onrender.com/docs
## Run locally
```
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Swagger UI (user manual): http://localhost:8000/docs
## Tests
```
pytest -q
```
## Configuration
Environment variables (see `.env.example`):
- `SECRET_KEY`: key used to sign the JWT tokens
- `DATABASE_URL`: `sqlite:///./todo.db` by default, or a Postgres URL
## Demo data
```
python -m app.seed
```
Creates `demo@example.com` / `demo1234` with two todos. It can be run again safely.
## Docker
```
docker build -t todo-api .
docker run -p 8000:8000 --env-file .env todo-api
```
## Deploy on Render
Create a Web Service from the GitHub repo (Docker runtime, see `render.yaml`), set `SECRET_KEY` and `DATABASE_URL` in the dashboard, and check `/health`.
