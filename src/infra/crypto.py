import base64, secrets, hashlib

class PBKDF2Crypto:
    def __init__(self, iterations: int = 200_000):
        self.iterations = iterations

    def hash_password(self, password: str) -> tuple[str, str]:
        salt = secrets.token_bytes(16)
        dk = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, self.iterations)
        return base64.b64encode(dk).decode(), base64.b64encode(salt).decode()

    def verify(self, password: str, hash_b64: str, salt_b64: str) -> bool:
        salt = base64.b64decode(salt_b64.encode())
        dk = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, self.iterations)
        return base64.b64encode(dk).decode() == hash_b64
