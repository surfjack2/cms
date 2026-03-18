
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
    try:
        yield db
    finally:
        db.close()

def compute_diff(before, after):
    diff = {}
    for key in after:
        if before.get(key) != after.get(key):
            diff[key] = {"before": before.get(key), "after": after.get(key)}
    return diff

@router.post("/entities")
def create_entity(name: str, description: str = "", 
                  user=Depends(get_current_user),
                  db: Session = Depends(get_db)):

    entity = GenericEntity(name=name, description=description)
    db.add(entity)
    db.commit()
    db.refresh(entity)

    audit = AuditLog(
        entity_name="GenericEntity",
        entity_id=entity.id,
        action="INSERT",
        before_data=None,
        after_data=json.dumps({"name": name, "description": description}),
        diff_data=None,
        role=user.role,
        ip_address="N/A"
    )
    db.add(audit)
    db.commit()

    return {
    "id": entity.id,
    "name": entity.name,
    "description": entity.description
}

@router.put("/entities/{entity_id}")
def update_entity(entity_id: int, name: str, description: str,
                  user=Depends(get_current_user),
                  db: Session = Depends(get_db)):

    entity = db.query(GenericEntity).filter(GenericEntity.id == entity_id).first()
    if not entity:
        raise HTTPException(status_code=404, detail="Entity not found")

    before = {"name": entity.name, "description": entity.description}

    entity.name = name
    entity.description = description
    entity.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(entity)

    after = {"name": entity.name, "description": entity.description}
    diff = compute_diff(before, after)

    audit = AuditLog(
        entity_name="GenericEntity",
        entity_id=entity.id,
        action="UPDATE",
        before_data=json.dumps(before),
        after_data=json.dumps(after),
        diff_data=json.dumps(diff),
        role=user.role,
        ip_address="N/A"
    )
    db.add(audit)
    db.commit()

    return entity
