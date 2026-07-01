import qrcode
import os
import time
import uuid
from repositories.qr_repository import QRRepository
from repositories.history_repository import HistoryRepository
from config.settings import QR_STORAGE_DIR
from services.web_server import start_server, get_server_url

class QRService:
    def __init__(self, qr_repo: QRRepository, history_repo: HistoryRepository):
        self.qr_repo = qr_repo
        self.history_repo = history_repo

    def generate_qr(self, message: str, user_id: int, label: str = None):
        if not message:
            raise ValueError("Message is required.")

        if not start_server():
            raise RuntimeError("Failed to start web server. Port may be in use.")

        qr_uuid = str(uuid.uuid4())
        server_url = get_server_url()
        if not server_url:
            raise RuntimeError("Web server URL not available.")

        full_url = f"{server_url}/p/{qr_uuid}"

        qr = qrcode.QRCode(
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=6,
            border=4,
        )
        qr.add_data(full_url)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")

        filename = f"qr_{user_id}_{int(time.time())}.png"
        file_path = os.path.join(QR_STORAGE_DIR, filename)
        img.save(file_path)

        self.qr_repo.save_qr(user_id, file_path=file_path, qr_uuid=qr_uuid, message=message)

        self.history_repo.log_action(user_id, "GENERATE_QR", "User generated an advanced QR code.")

        return {"file_path": file_path, "url": full_url, "qr_uuid": qr_uuid}

    def get_user_qrs(self, user_id: int):
        return self.qr_repo.get_user_qrs(user_id)
