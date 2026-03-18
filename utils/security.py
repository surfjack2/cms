
from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

