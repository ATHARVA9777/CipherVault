from services.encryption_service import EncryptionService
from controllers.auth_controller import AuthController

class EncryptionController:
    def __init__(self, encryption_service: EncryptionService, auth_controller: AuthController):
        self.encryption_service = encryption_service
        self.auth_controller = auth_controller

    def encrypt_text(self, text: str, password: str) -> str:
        if not text or not password:
            raise ValueError("Text and password are required.")
        user_id = self.auth_controller.get_current_user_id()
        return self.encryption_service.encrypt(text, password, user_id)

    def decrypt_text(self, encrypted_text: str, password: str) -> str:
        if not encrypted_text or not password:
            raise ValueError("Encrypted text and password are required.")
        user_id = self.auth_controller.get_current_user_id()
        return self.encryption_service.decrypt(encrypted_text, password, user_id)
