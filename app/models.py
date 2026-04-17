from __future__ import annotations

from datetime import datetime
from pydantic import BaseModel


class UserCreate(BaseModel):
    name: str
    email: str


class User(BaseModel):
    id: str
    name: str
    email: str
    created_at: datetime
