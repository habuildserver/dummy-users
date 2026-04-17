# dummy-users

User management service (Python/FastAPI). Stores users in memory — state resets on restart.

## Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 3001
```

## Test

```bash
pytest tests/ -v
```

Uses FastAPI `TestClient`. Each test clears the in-memory store via the `clear_db` fixture.

## Conventions

- Pydantic v2 models for all request/response shapes (`app/models.py`).
- All DB access through `app/db.py` — routers never touch `_store` directly.
- Use `datetime.now(timezone.utc)` for timestamps.
- Type hints on all function signatures.
- Raise `HTTPException` for client errors.
