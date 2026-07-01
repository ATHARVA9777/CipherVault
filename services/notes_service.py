from repositories.note_repository import NoteRepository
from repositories.history_repository import HistoryRepository
from security.aes_engine import AESEngine

class NotesService:
    def __init__(self, note_repo: NoteRepository, history_repo: HistoryRepository):
        self.note_repo = note_repo
        self.history_repo = history_repo

    def create_note(self, user_id: int, title: str, plain_text_content: str, password: str):
        encrypted_content = AESEngine.encrypt_text(plain_text_content, password)
        note = self.note_repo.create_note(user_id, title, encrypted_content)
        self.history_repo.log_action(user_id, "CREATE_NOTE", f"User created note: {title}")
        return note

    def get_user_notes(self, user_id: int):
        return self.note_repo.get_by_user_id(user_id)

    def decrypt_note(self, encrypted_content: str, password: str, user_id: int = None):
        content = AESEngine.decrypt_text(encrypted_content, password)
        if user_id:
             self.history_repo.log_action(user_id, "DECRYPT_NOTE", "User decrypted a note.")
        return content

    def delete_note(self, note_id: int, user_id: int):
        success = self.note_repo.delete_note(note_id)
        if success:
            self.history_repo.log_action(user_id, "DELETE_NOTE", f"User deleted note ID: {note_id}")
        return success
