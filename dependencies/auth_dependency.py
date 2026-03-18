
# dependencies/auth_dependency.py

from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from database import SessionLocal
from models.user import User
from utils.security import SECRET_KEY, ALGORITHM

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(

from jose import jwt, JWTError
from sqlalchemy.orm import Session
from database import SessionLocal
from models.user import User
from utils.security import SECRET_KEY, ALGORITHM

def get_db():
    db = SessionLocal()
