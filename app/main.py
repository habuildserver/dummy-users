from fastapi import FastAPI

from app.routers.users import router

app = FastAPI(title="dummy-users", version="1.0.0")
app.include_router(router)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
