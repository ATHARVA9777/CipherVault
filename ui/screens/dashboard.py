import customtkinter as ctk
from tkinter import messagebox

class DashboardScreen(ctk.CTkFrame):
    def __init__(self, master, app_core, switch_frame_callback):
        super().__init__(master)
        self.app_core = app_core
        self.switch_frame = switch_frame_callback

        # Sidebar
        self.sidebar_frame = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar_frame.pack(side="left", fill="y")
        
        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="CipherVault Pro", font=ctk.CTkFont(size=22, weight="bold"))
        self.logo_label.pack(pady=30, padx=20)

        # Navigation Buttons
        self.btn_encrypt = ctk.CTkButton(self.sidebar_frame, text="Encrypt Text", height=40, command=lambda: self.switch_frame("EncryptScreen"))
        self.btn_encrypt.pack(pady=10, padx=20, fill="x")

        self.btn_decrypt = ctk.CTkButton(self.sidebar_frame, text="Decrypt Text", height=40, command=lambda: self.switch_frame("DecryptScreen"))
        self.btn_decrypt.pack(pady=10, padx=20, fill="x")

        self.btn_notes = ctk.CTkButton(self.sidebar_frame, text="Secure Notes", height=40, command=lambda: self.switch_frame("NotesScreen"))
        self.btn_notes.pack(pady=10, padx=20, fill="x")

        self.btn_qr = ctk.CTkButton(self.sidebar_frame, text="QR Generator", height=40, command=lambda: self.switch_frame("QRGeneratorScreen"))
        self.btn_qr.pack(pady=10, padx=20, fill="x")

        # Bottom Buttons in Sidebar
        self.bottom_frame = ctk.CTkFrame(self.sidebar_frame, fg_color="transparent")
        self.bottom_frame.pack(side="bottom", fill="x", pady=20, padx=20)

        self.btn_delete_acc = ctk.CTkButton(self.bottom_frame, text="Delete Account", fg_color="transparent", text_color="red", border_width=1, border_color="red", hover_color="#550000", command=self.delete_account)
        self.btn_delete_acc.pack(pady=10, fill="x")

        self.btn_logout = ctk.CTkButton(self.bottom_frame, text="Logout", fg_color="#C0392B", hover_color="#922B21", command=self.logout)
        self.btn_logout.pack(pady=10, fill="x")

        # Main Content Area
        self.main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.main_frame.pack(side="right", fill="both", expand=True)
        
        self.welcome_label = ctk.CTkLabel(self.main_frame, text="Welcome to CipherVault Pro", font=ctk.CTkFont(size=32, weight="bold"))
        self.welcome_label.pack(pady=40)
        
        # Stats Cards Container
        self.stats_container = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.stats_container.pack(pady=20, padx=40, fill="both", expand=True)
        
        # Notes Card
        self.card_notes = ctk.CTkFrame(self.stats_container, corner_radius=15)
        self.card_notes.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.lbl_notes_title = ctk.CTkLabel(self.card_notes, text="Secure Notes", font=ctk.CTkFont(size=18))
        self.lbl_notes_title.pack(pady=(20,5), padx=40)
        self.lbl_notes_val = ctk.CTkLabel(self.card_notes, text="0", font=ctk.CTkFont(size=40, weight="bold"), text_color="#3498DB")
        self.lbl_notes_val.pack(pady=(5,20))

        # QR Card
        self.card_qr = ctk.CTkFrame(self.stats_container, corner_radius=15)
        self.card_qr.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.lbl_qr_title = ctk.CTkLabel(self.card_qr, text="QR Codes", font=ctk.CTkFont(size=18))
        self.lbl_qr_title.pack(pady=(20,5), padx=40)
        self.lbl_qr_val = ctk.CTkLabel(self.card_qr, text="0", font=ctk.CTkFont(size=40, weight="bold"), text_color="#2ECC71")
        self.lbl_qr_val.pack(pady=(5,20))

        # History Card
        self.card_hist = ctk.CTkFrame(self.stats_container, corner_radius=15)
        self.card_hist.grid(row=0, column=2, padx=20, pady=20, sticky="nsew")
        self.lbl_hist_title = ctk.CTkLabel(self.card_hist, text="Log Events", font=ctk.CTkFont(size=18))
        self.lbl_hist_title.pack(pady=(20,5), padx=40)
        self.lbl_hist_val = ctk.CTkLabel(self.card_hist, text="0", font=ctk.CTkFont(size=40, weight="bold"), text_color="#F1C40F")
        self.lbl_hist_val.pack(pady=(5,20))

        # Grid configuration
        self.stats_container.grid_columnconfigure(0, weight=1)
        self.stats_container.grid_columnconfigure(1, weight=1)
        self.stats_container.grid_columnconfigure(2, weight=1)

    def load_stats(self):
        stats = self.app_core['dashboard_controller'].get_stats()
        self.lbl_notes_val.configure(text=str(stats.get('notes', 0)))
        self.lbl_qr_val.configure(text=str(stats.get('qrs', 0)))
        self.lbl_hist_val.configure(text=str(stats.get('history', 0)))

    def delete_account(self):
        confirm = messagebox.askyesno("Delete Account", "Are you sure you want to permanently delete your account and ALL your data? This action cannot be undone.")
        if confirm:
            try:
                self.app_core['auth_controller'].delete_account()
                messagebox.showinfo("Success", "Your account has been deleted.")
                self.switch_frame("LoginScreen")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete account: {str(e)}")

    def logout(self):
        self.app_core['auth_controller'].logout()
        self.switch_frame("LoginScreen")
