from services.notes_service import NotesService
from controllers.auth_controller import AuthController

class NotesController:
    def __init__(self, notes_service: NotesService, auth_controller: AuthController):
        self.notes_service = notes_service
        self.auth_controller = auth_controller

    def create_note(self, title: str, content: str, password: str):
        if not title or not content or not password:
            raise ValueError("Title, content, and password are required.")
        user_id = self.auth_controller.get_current_user_id()
        if not user_id:
            raise PermissionError("User not logged in.")
        return self.notes_service.create_note(user_id, title, content, password)

    def get_my_notes(self):
        user_id = self.auth_controller.get_current_user_id()
        if not user_id:
            raise PermissionError("User not logged in.")
        return self.notes_service.get_user_notes(user_id)

    def decrypt_note(self, encrypted_content: str, password: str):
        if not password:
            raise ValueError("Password is required.")
        user_id = self.auth_controller.get_current_user_id()
        return self.notes_service.decrypt_note(encrypted_content, password, user_id)

    def delete_note(self, note_id: int):
        user_id = self.auth_controller.get_current_user_id()
        if not user_id:
            raise PermissionError("User not logged in.")
        return self.notes_service.delete_note(note_id, user_id)
