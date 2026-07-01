from security.aes_engine import AESEngine
from repositories.history_repository import HistoryRepository

class EncryptionService:
    def __init__(self, history_repo: HistoryRepository):
        self.history_repo = history_repo

    def encrypt(self, plain_text: str, password: str, user_id: int = None) -> str:
        encrypted_text = AESEngine.encrypt_text(plain_text, password)
        if user_id:
            self.history_repo.log_action(user_id, "ENCRYPT_TEXT", "User encrypted text.")
        return encrypted_text

    def decrypt(self, encrypted_text: str, password: str, user_id: int = None) -> str:
        plain_text = AESEngine.decrypt_text(encrypted_text, password)
        if user_id:
            self.history_repo.log_action(user_id, "DECRYPT_TEXT", "User decrypted text.")
        return plain_text
