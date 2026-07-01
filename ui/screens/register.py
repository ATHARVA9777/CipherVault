import customtkinter as ctk
from tkinter import messagebox

class RegisterScreen(ctk.CTkFrame):
    def __init__(self, master, app_core, switch_frame_callback):
        super().__init__(master)
        self.app_core = app_core
        self.switch_frame = switch_frame_callback

        # UI Elements
        self.title_label = ctk.CTkLabel(self, text="Create Account", font=ctk.CTkFont(size=32, weight="bold"))
        self.title_label.pack(pady=(50, 20))

        # Card container
        self.card = ctk.CTkFrame(self, corner_radius=15)
        self.card.pack(pady=20, padx=50, expand=True)

        self.username_entry = ctk.CTkEntry(self.card, placeholder_text="Username", width=250, height=40)
        self.username_entry.pack(pady=(30,10), padx=30)

        self.email_entry = ctk.CTkEntry(self.card, placeholder_text="Email", width=250, height=40)
        self.email_entry.pack(pady=10, padx=30)

        self.password_entry = ctk.CTkEntry(self.card, placeholder_text="Password", show="*", width=250, height=40)
        self.password_entry.pack(pady=10, padx=30)
        self.password_entry.bind("<KeyRelease>", self.check_password_strength)
        
        self.strength_label = ctk.CTkLabel(self.card, text="Strength: ", text_color="gray")
        self.strength_label.pack(pady=5)

        self.reg_btn = ctk.CTkButton(self.card, text="Register", width=250, height=40, font=ctk.CTkFont(weight="bold"), command=self.register)
        self.reg_btn.pack(pady=20, padx=30)

        self.back_btn = ctk.CTkButton(self.card, text="Back to Login", fg_color="transparent", border_width=1, width=250, height=40, command=lambda: self.switch_frame("LoginScreen"))
        self.back_btn.pack(pady=(0,30), padx=30)

    def check_password_strength(self, event=None):
        password = self.password_entry.get()
        if not password:
            self.strength_label.configure(text="Strength: ", text_color="gray")
            return
            
        strength = self.app_core['auth_controller'].analyze_password(password)
        colors = {"Weak": "red", "Medium": "orange", "Strong": "lightgreen", "Very Strong": "green"}
        self.strength_label.configure(text=f"Strength: {strength}", text_color=colors.get(strength, "gray"))

    def register(self):
        username = self.username_entry.get()
        email = self.email_entry.get()
        password = self.password_entry.get()

        if not username or not email or not password:
            messagebox.showerror("Error", "Please fill in all fields.")
            return

        try:
            self.app_core['auth_controller'].register(username, email, password)
            messagebox.showinfo("Success", "Account created successfully!")
            self.switch_frame("LoginScreen")
        except Exception as e:
            messagebox.showerror("Registration Failed", str(e))
