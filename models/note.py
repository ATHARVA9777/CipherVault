from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from config.database import Base

class Note(Base):
    __tablename__ = "secure_notes"

    note_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    title = Column(String, nullable=False)
    encrypted_content = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
