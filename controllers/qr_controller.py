from services.qr_service import QRService
from controllers.auth_controller import AuthController

class QRController:
    def __init__(self, qr_service: QRService, auth_controller: AuthController):
        self.qr_service = qr_service
        self.auth_controller = auth_controller

    def generate_qr(self, message: str, label: str = None):
        if not message:
            raise ValueError("Message is required.")
        user_id = self.auth_controller.get_current_user_id()
        if not user_id:
            raise PermissionError("User not logged in.")
        return self.qr_service.generate_qr(message, user_id, label)

    def get_my_qrs(self):
        user_id = self.auth_controller.get_current_user_id()
        if not user_id:
            raise PermissionError("User not logged in.")
        return self.qr_service.get_user_qrs(user_id)
