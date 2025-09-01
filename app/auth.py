from fastapi import Request, HTTPException, status
from jose import jwt
from datetime import datetime, timedelta, timezone
import uuid
from passlib.context import CryptContext
import redis
import os

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

redis_client = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    jti = str(uuid.uuid4())
    to_encode.update({"exp": expire, "jti": jti})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def blacklist_token(jti: str, expires_in: int):
    if expires_in > 0:
        redis_client.setex(f"blacklist:{jti}", expires_in, "true")

def is_token_blacklisted(jti: str):
    return redis_client.exists(f"blacklist:{jti}") == 1

def get_token_from_header(request: Request) -> str:
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        raise HTTPException(
            status_code= status.HTTP_401_UNAUTHORIZED,
            detail="Missing Authorization Header"
        )
    return auth_header.split(" ")[1]

