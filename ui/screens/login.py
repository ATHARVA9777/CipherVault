import customtkinter as ctk
from tkinter import messagebox

class LoginScreen(ctk.CTkFrame):
    def __init__(self, master, app_core, switch_frame_callback):
        super().__init__(master)
        self.app_core = app_core
        self.switch_frame = switch_frame_callback

        # UI Elements
        self.title_label = ctk.CTkLabel(self, text="CipherVault Pro", font=ctk.CTkFont(size=32, weight="bold"))
        self.title_label.pack(pady=(50, 20))

        # Card container
        self.card = ctk.CTkFrame(self, corner_radius=15)
        self.card.pack(pady=20, padx=50, expand=True)

        self.username_entry = ctk.CTkEntry(self.card, placeholder_text="Username", width=250, height=40)
        self.username_entry.pack(pady=(30,10), padx=30)

        self.password_entry = ctk.CTkEntry(self.card, placeholder_text="Password", show="*", width=250, height=40)
        self.password_entry.pack(pady=10, padx=30)

        self.login_btn = ctk.CTkButton(self.card, text="Login", width=250, height=40, font=ctk.CTkFont(weight="bold"), command=self.login)
        self.login_btn.pack(pady=20, padx=30)

        self.reg_btn = ctk.CTkButton(self.card, text="Register New Account", fg_color="transparent", border_width=1, width=250, height=40, command=lambda: self.switch_frame("RegisterScreen"))
        self.reg_btn.pack(pady=(0,30), padx=30)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showerror("Error", "Please fill in all fields.")
            return

        try:
            self.app_core['auth_controller'].login(username, password)
            self.switch_frame("DashboardScreen")
        except Exception as e:
            messagebox.showerror("Login Failed", str(e))
