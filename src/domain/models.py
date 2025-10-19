from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class User:
    id: int | None
    username: str
    password_hash: str
    salt: str
    created_at: datetime