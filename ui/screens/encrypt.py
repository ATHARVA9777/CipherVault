import customtkinter as ctk
from tkinter import messagebox

class EncryptScreen(ctk.CTkFrame):
    def __init__(self, master, app_core, switch_frame_callback):
        super().__init__(master)
        self.app_core = app_core
        self.switch_frame = switch_frame_callback

        # Top Bar
        self.top_bar = ctk.CTkFrame(self, height=50, corner_radius=0)
        self.top_bar.pack(fill="x")
        self.back_btn = ctk.CTkButton(self.top_bar, text="Back to Dashboard", width=150, command=lambda: self.switch_frame("DashboardScreen"))
        self.back_btn.pack(side="left", padx=10, pady=10)

        self.title_label = ctk.CTkLabel(self, text="Encrypt Text", font=ctk.CTkFont(size=28, weight="bold"))
        self.title_label.pack(pady=30)
        
        self.card = ctk.CTkFrame(self, corner_radius=15)
        self.card.pack(pady=10, padx=50, fill="both", expand=True)

        self.text_input = ctk.CTkTextbox(self.card, height=150)
        self.text_input.pack(pady=20, padx=40, fill="x")
        self.text_input.insert("1.0", "Enter text to encrypt here...")

        self.password_entry = ctk.CTkEntry(self.card, placeholder_text="Encryption Password", show="*", width=300, height=40)
        self.password_entry.pack(pady=10, padx=40)

        self.encrypt_btn = ctk.CTkButton(self.card, text="Encrypt", height=40, font=ctk.CTkFont(weight="bold"), command=self.encrypt_text)
        self.encrypt_btn.pack(pady=20, padx=40)

        self.result_output = ctk.CTkTextbox(self.card, height=150, state="disabled")
        self.result_output.pack(pady=10, padx=40, fill="x")

        self.copy_btn = ctk.CTkButton(self.card, text="Copy to Clipboard", height=40, command=self.copy_to_clipboard)
        self.copy_btn.pack(pady=20, padx=40)

    def encrypt_text(self):
        text = self.text_input.get("1.0", "end-1c").strip()
        password = self.password_entry.get()

        if not text or text == "Enter text to encrypt...":
            messagebox.showerror("Error", "Please enter some text to encrypt.")
            return
        if not password:
            messagebox.showerror("Error", "Please enter a password.")
            return

        try:
            encrypted = self.app_core['encryption_controller'].encrypt_text(text, password)
            self.result_output.configure(state="normal")
            self.result_output.delete("1.0", "end")
            self.result_output.insert("1.0", encrypted)
            self.result_output.configure(state="disabled")
        except Exception as e:
            messagebox.showerror("Encryption Failed", str(e))

    def copy_to_clipboard(self):
        text = self.result_output.get("1.0", "end-1c").strip()
        if text:
            self.clipboard_clear()
            self.clipboard_append(text)
            self.update() # necessary to process the clipboard update
            messagebox.showinfo("Copied", "Encrypted text copied to clipboard.")
