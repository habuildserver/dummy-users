from __future__ import annotations

from app.models import User

_store: dict[str, User] = {}


def get_all() -> list[User]:
    return list(_store.values())


def get_by_id(user_id: str) -> User | None:
    return _store.get(user_id)


def create(user: User) -> User:
    _store[user.id] = user
    return user


def delete(user_id: str) -> bool:
    if user_id in _store:
        del _store[user_id]
        return True
    return False


def clear() -> None:
    _store.clear()
