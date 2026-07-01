from models.note import Note

class NoteRepository:
    def __init__(self, db_session):
        self.db = db_session

    def get_by_user_id(self, user_id: int):
        return self.db.query(Note).filter(Note.user_id == user_id).all()

    def create_note(self, user_id: int, title: str, encrypted_content: str):
        new_note = Note(user_id=user_id, title=title, encrypted_content=encrypted_content)
        self.db.add(new_note)
        self.db.commit()
        self.db.refresh(new_note)
        return new_note

    def delete_note(self, note_id: int):
        note = self.db.query(Note).filter(Note.note_id == note_id).first()
        if note:
            self.db.delete(note)
            self.db.commit()
            return True
        return False

    def get_count_by_user_id(self, user_id: int):
        return self.db.query(Note).filter(Note.user_id == user_id).count()

    def delete_all_by_user_id(self, user_id: int):
        self.db.query(Note).filter(Note.user_id == user_id).delete()
        self.db.commit()
