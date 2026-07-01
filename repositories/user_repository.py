from models.user import User

class UserRepository:
    def __init__(self, db_session):
        self.db = db_session

    def get_by_username(self, username: str):
        return self.db.query(User).filter(User.username == username).first()

    def create_user(self, username: str, email: str, password_hash: str):
        new_user = User(username=username, email=email, password_hash=password_hash)
        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)
        return new_user

    def delete_user(self, user_id: int):
        user = self.db.query(User).filter(User.user_id == user_id).first()
        if user:
            self.db.delete(user)
            self.db.commit()
            return True
        return False
