from models.qr import QRCode

class QRRepository:
    def __init__(self, db_session):
        self.db = db_session

    def save_qr(self, user_id: int, file_path: str, qr_uuid: str = None, message: str = None):
        qr = QRCode(user_id=user_id, file_path=file_path, qr_uuid=qr_uuid, message=message)
        self.db.add(qr)
        self.db.commit()
        return qr

    def get_user_qrs(self, user_id: int):
        return self.db.query(QRCode).filter(QRCode.user_id == user_id).all()

    def get_count_by_user_id(self, user_id: int):
        return self.db.query(QRCode).filter(QRCode.user_id == user_id).count()

    def delete_all_by_user_id(self, user_id: int):
        self.db.query(QRCode).filter(QRCode.user_id == user_id).delete()
        self.db.commit()

    def find_by_uuid(self, qr_uuid: str):
        return self.db.query(QRCode).filter(QRCode.qr_uuid == qr_uuid).first()
