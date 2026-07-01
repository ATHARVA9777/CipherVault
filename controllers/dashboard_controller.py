from controllers.auth_controller import AuthController
from repositories.note_repository import NoteRepository
from repositories.qr_repository import QRRepository
from repositories.history_repository import HistoryRepository

class DashboardController:
    def __init__(self, auth_controller: AuthController, note_repo: NoteRepository, qr_repo: QRRepository, history_repo: HistoryRepository):
        self.auth_controller = auth_controller
        self.note_repo = note_repo
        self.qr_repo = qr_repo
        self.history_repo = history_repo

    def get_stats(self):
        user_id = self.auth_controller.get_current_user_id()
        if not user_id:
            return {"notes": 0, "qrs": 0, "history": 0}

        return {
            "notes": self.note_repo.get_count_by_user_id(user_id),
            "qrs": self.qr_repo.get_count_by_user_id(user_id),
            "history": self.history_repo.get_count_by_user_id(user_id)
        }
