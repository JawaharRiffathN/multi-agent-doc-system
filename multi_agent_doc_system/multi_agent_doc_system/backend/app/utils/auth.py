from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto",
    bcrypt__rounds=12
)


def hash_password(password: str):
    # SAFE FIX: truncate long passwords (bcrypt limit issue)
    return pwd_context.hash(password[:72])


def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password[:72], hashed_password)


def create_token(data: dict):
    import jwt
    from datetime import datetime, timedelta

    SECRET_KEY = "secret123"
    ALGORITHM = "HS256"

    payload = data.copy()
    payload.update({"exp": datetime.utcnow() + timedelta(hours=2)})

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)