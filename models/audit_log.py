
from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from database import Base

class AuditLog(Base):

    entity_name = Column(String)
    entity_id = Column(Integer)
    action = Column(String)
    before_data = Column(Text)
    after_data = Column(Text)
    diff_data = Column(Text)
    role = Column(String)
    ip_address = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
