from models.history import HistoryLog

class HistoryRepository:
    def __init__(self, db_session):
        self.db = db_session

    def log_action(self, user_id: int, action_type: str, description: str = None):
        log = HistoryLog(user_id=user_id, action_type=action_type, description=description)
        self.db.add(log)
        self.db.commit()
        return log

    def get_user_history(self, user_id: int):
        return self.db.query(HistoryLog).filter(HistoryLog.user_id == user_id).order_by(HistoryLog.timestamp.desc()).all()

    def get_count_by_user_id(self, user_id: int):
        return self.db.query(HistoryLog).filter(HistoryLog.user_id == user_id).count()

    def delete_all_by_user_id(self, user_id: int):
        self.db.query(HistoryLog).filter(HistoryLog.user_id == user_id).delete()
        self.db.commit()
