from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from datetime import datetime
from config.database import Base

class QRCode(Base):
    __tablename__ = "qr_codes"

    qr_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    qr_uuid = Column(String(36), unique=True, nullable=True)
    file_path = Column(String, nullable=False)
    message = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
