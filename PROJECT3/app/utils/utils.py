from passlib.context import CryptContext
import hashlib
password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def preprocess_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def get_hashed_password(password: str) -> str:
    return password_context.hash(preprocess_password(password))


def verify_password(password: str, hashed_pass: str) -> bool:
    return password_context.verify(preprocess_password(password), hashed_pass)