from services.auth_service import AuthService
from services.history_service import HistoryService
from security.password_analyzer import PasswordAnalyzer

class AuthController:
    def __init__(self, auth_service: AuthService, history_service: HistoryService = None):
        self.auth_service = auth_service
        self.history_service = history_service
        
        # In-memory session
        self.current_user = None

    def login(self, username, password):
        user = self.auth_service.login(username, password)
        self.current_user = user
        return True

    def register(self, username, email, password):
        self.auth_service.register(username, email, password)
        return True

    def logout(self):
        if self.current_user and self.history_service:
            self.history_service.history_repo.log_action(self.current_user.user_id, "LOGOUT", "User logged out.")
        self.current_user = None

    def delete_account(self):
        if not self.current_user:
            return False
        user_id = self.current_user.user_id
        self.logout()
        return self.auth_service.delete_account(user_id)

    def is_logged_in(self):
        return self.current_user is not None

    def get_current_user_id(self):
        if self.current_user:
            return self.current_user.user_id
        return None

    def get_current_username(self):
        if self.current_user:
            return self.current_user.username
        return None

    def analyze_password(self, password):
        return PasswordAnalyzer.analyze(password)
