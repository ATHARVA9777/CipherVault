import customtkinter as ctk
import os

# Config & DB
from config.settings import THEME, COLOR_THEME
from config.database import init_db, get_db

# Repositories
from repositories.user_repository import UserRepository
from repositories.note_repository import NoteRepository
from repositories.history_repository import HistoryRepository
from repositories.qr_repository import QRRepository

# Services
from services.auth_service import AuthService
from services.encryption_service import EncryptionService
from services.notes_service import NotesService
from services.history_service import HistoryService
from services.qr_service import QRService

# Controllers
from controllers.auth_controller import AuthController
from controllers.encryption_controller import EncryptionController
from controllers.notes_controller import NotesController
from controllers.qr_controller import QRController
from controllers.dashboard_controller import DashboardController

# UI Screens
from ui.screens.login import LoginScreen
from ui.screens.register import RegisterScreen
from ui.screens.dashboard import DashboardScreen
from ui.screens.encrypt import EncryptScreen
from ui.screens.decrypt import DecryptScreen
from ui.screens.notes import NotesScreen
from ui.screens.qr_generator import QRGeneratorScreen

class CipherVaultApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("CipherVault Pro MVP")
        self.geometry("900x600")
        
        ctk.set_appearance_mode(THEME)
        ctk.set_default_color_theme(COLOR_THEME)

        # Initialize Database
        init_db()
        self.db_session = next(get_db())

        # Initialize Core Layers (Dependency Injection)
        self.init_core()

        # Dictionary to hold frames
        self.frames = {}
        
        # Container for screens
        self.container = ctk.CTkFrame(self)
        self.container.pack(side="top", fill="both", expand=True)

        self.create_screens()
        self.switch_frame("LoginScreen")

    def init_core(self):
        # Repositories
        user_repo = UserRepository(self.db_session)
        note_repo = NoteRepository(self.db_session)
        history_repo = HistoryRepository(self.db_session)
        qr_repo = QRRepository(self.db_session)

        # Services
        auth_service = AuthService(user_repo, history_repo, note_repo, qr_repo)
        encryption_service = EncryptionService(history_repo)
        notes_service = NotesService(note_repo, history_repo)
        history_service = HistoryService(history_repo)
        qr_service = QRService(qr_repo, history_repo)

        # Controllers
        self.auth_controller = AuthController(auth_service, history_service)
        self.encryption_controller = EncryptionController(encryption_service, self.auth_controller)
        self.notes_controller = NotesController(notes_service, self.auth_controller)
        self.qr_controller = QRController(qr_service, self.auth_controller)
        self.dashboard_controller = DashboardController(self.auth_controller, note_repo, qr_repo, history_repo)

        # App Core Dictionary to pass to UI
        self.app_core = {
            'auth_controller': self.auth_controller,
            'encryption_controller': self.encryption_controller,
            'notes_controller': self.notes_controller,
            'qr_controller': self.qr_controller,
            'dashboard_controller': self.dashboard_controller
        }

    def create_screens(self):
        for F in (LoginScreen, RegisterScreen, DashboardScreen, EncryptScreen, DecryptScreen, NotesScreen, QRGeneratorScreen):
            page_name = F.__name__
            frame = F(master=self.container, app_core=self.app_core, switch_frame_callback=self.switch_frame)
            self.frames[page_name] = frame
            # All frames sit on top of each other
            frame.grid(row=0, column=0, sticky="nsew")
            
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

    def switch_frame(self, page_name):
        # Reload notes when switching to NotesScreen to ensure freshness
        if page_name == "NotesScreen":
            self.frames[page_name].load_notes()
        elif page_name == "DashboardScreen":
            self.frames[page_name].load_stats()
            
        frame = self.frames[page_name]
        frame.tkraise()

if __name__ == "__main__":
    app = CipherVaultApp()
    app.mainloop()
