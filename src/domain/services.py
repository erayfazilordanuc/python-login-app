from dataclasses import dataclass
from typing import Protocol
from .models import User
from datetime import datetime


class UserRepository(Protocol):
    def get_by_username(self, username: str) -> User | None: ...
    def add(self, user: User) -> None: ...


class Crypto(Protocol):
    def hash_password(self, password: str) -> tuple[str, str]: ...
    def verify(self, password: str, hash_b64: str, salt_b64: str) -> bool: ...


@dataclass
class AuthService:
    users: UserRepository
    crypto: Crypto

    def register(self, username: str, password: str) -> bool:
        if self.users.get_by_username(username):
            return False
        pwd_hash, salt = self.crypto.hash_password(password)
        u = User(id=None, username=username, password_hash=pwd_hash,
                 salt=salt, created_at=datetime.utcnow())
        self.users.add(u)
        return True

    def authenticate(self, username: str, password: str) -> bool:
        u = self.users.get_by_username(username)
        return bool(u and self.crypto.verify(password, u.password_hash, u.salt))
