import bcrypt
import jose
from jose import jwt
from datetime import datetime, timedelta
from app.core.config import settings
from fastapi import HTTPException, status


def hash_password(password) -> str:
    hashed = bcrypt.hashpw(password.encode(), salt=bcrypt.gensalt())
    return hashed.decode()


def verify_password(password:str, hashed_password:str) -> bool:
    return bcrypt.checkpw(password.encode(), hashed_password.encode())


def create_access_token(data: dict) -> str:

    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({'exp':expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, settings.ALGORITHM)

    return encoded_jwt

    # header (метаданные - алгоритм, тип)
    # payload (данные)
    # signature = (закодированный заголовок и данные с использованием секретного ключа)


def decode_access_token(token:str)->dict:
    try:
        payload = jwt.decode(token, key = settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except jose.JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid token')