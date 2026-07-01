from repositories.user_repository import UserRepository
from repositories.history_repository import HistoryRepository
from repositories.note_repository import NoteRepository
from repositories.qr_repository import QRRepository
from security.key_manager import KeyManager

class AuthService:
    def __init__(self, user_repo: UserRepository, history_repo: HistoryRepository, note_repo: NoteRepository, qr_repo: QRRepository):
        self.user_repo = user_repo
        self.history_repo = history_repo
        self.note_repo = note_repo
        self.qr_repo = qr_repo

    def register(self, username, email, password):
        existing_user = self.user_repo.get_by_username(username)
        if existing_user:
            raise ValueError("Username already exists.")

        hashed_pw = KeyManager.hash_password(password)
        new_user = self.user_repo.create_user(username, email, hashed_pw)
        
        self.history_repo.log_action(new_user.user_id, "REGISTER", "User registered successfully.")
        return new_user

    def login(self, username, password):
        user = self.user_repo.get_by_username(username)
        if not user:
            raise ValueError("Invalid username or password.")
            
        if not KeyManager.verify_password(password, user.password_hash):
            self.history_repo.log_action(user.user_id, "LOGIN_FAILED", "Failed login attempt.")
            raise ValueError("Invalid username or password.")

        self.history_repo.log_action(user.user_id, "LOGIN", "User logged in successfully.")
        return user

    def delete_account(self, user_id: int):
        # Delete dependent records
        self.history_repo.delete_all_by_user_id(user_id)
        self.note_repo.delete_all_by_user_id(user_id)
        self.qr_repo.delete_all_by_user_id(user_id)
        # Finally delete user
        return self.user_repo.delete_user(user_id)
