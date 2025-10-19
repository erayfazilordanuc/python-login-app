import json
import os
from typing import Optional
from domain.models import User
from datetime import datetime
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1]

DEFAULT_USERS_JSON = SRC_DIR / "data" / "users.json"


class JsonUserRepository:
    def __init__(self, path: Optional[os.PathLike] = None):
        self.path = Path(path) if path else DEFAULT_USERS_JSON
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._mem = {}
        self._load()

    def _load(self):
        if not os.path.exists(self.path):
            self._mem = {}
            return
        with open(self.path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        self._mem = {
            k: User(id=v.get("id"), username=k,
                    password_hash=v["password_hash"], salt=v["salt"],
                    created_at=datetime.fromisoformat(v["created_at"]))
            for k, v in raw.items()
        }

    def _save(self):
        out = {
            u: {
                "id": usr.id, "password_hash": usr.password_hash,
                "salt": usr.salt, "created_at": usr.created_at.isoformat()
            } for u, usr in self._mem.items()
        }
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)

    def get_by_username(self, username: str) -> Optional[User]:
        return self._mem.get(username)

    def add(self, user: User) -> None:
        self._mem[user.username] = user
        self._save()
