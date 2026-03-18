
from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from database import Base

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    entity_name = Column(String)
    entity_id = Column(Integer)
    action = Column(String)
    before_data = Column(Text)
    after_data = Column(Text)
    diff_data = Column(Text)
    role = Column(String)
    ip_address = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
