
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models.entity import GenericEntity
from models.audit_log import AuditLog
from dependencies.auth_dependency import get_current_user
from datetime import datetime
import json

router = APIRouter()

def get_db():
    db = SessionLocal()

def compute_diff(before, after):
    diff = {}

@router.post("/entities")

    entity = GenericEntity(name=name, description=description)
    db.add(entity)
    db.commit()
    db.refresh(entity)

    db.add(audit)
    db.commit()
