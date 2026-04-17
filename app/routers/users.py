from __future__ import annotations

import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException
from fastapi.responses import Response

from app import db
from app.models import User, UserCreate

router = APIRouter()


@router.get("/users", response_model=list[User])
async def list_users() -> list[User]:
    return db.get_all()


@router.post("/users", response_model=User, status_code=201)
async def create_user(body: UserCreate) -> User:
    user = User(
        id=str(uuid.uuid4()),
        name=body.name,
        email=body.email,
        created_at=datetime.now(timezone.utc),
    )
    return db.create(user)


@router.get("/users/{user_id}", response_model=User)
async def get_user(user_id: str) -> User:
    user = db.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.delete("/users/{user_id}", status_code=204, response_class=Response)
async def delete_user(user_id: str) -> Response:
    if not db.delete(user_id):
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=204)
