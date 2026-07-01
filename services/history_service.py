from repositories.history_repository import HistoryRepository

class HistoryService:
    def __init__(self, history_repo: HistoryRepository):
        self.history_repo = history_repo

    def get_user_history(self, user_id: int):
        return self.history_repo.get_user_history(user_id)
