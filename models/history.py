from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from config.database import Base

class HistoryLog(Base):
    __tablename__ = "history_logs"

    log_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    action_type = Column(String, nullable=False)
    description = Column(String, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
