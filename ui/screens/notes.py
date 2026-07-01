import customtkinter as ctk
from tkinter import messagebox

class NotesScreen(ctk.CTkFrame):
    def __init__(self, master, app_core, switch_frame_callback):
        super().__init__(master)
        self.app_core = app_core
        self.switch_frame = switch_frame_callback

        # Top Bar
        self.top_bar = ctk.CTkFrame(self, height=50, corner_radius=0)
        self.top_bar.pack(fill="x")
        self.back_btn = ctk.CTkButton(self.top_bar, text="Back to Dashboard", width=150, command=lambda: self.switch_frame("DashboardScreen"))
        self.back_btn.pack(side="left", padx=10, pady=10)

        self.title_label = ctk.CTkLabel(self, text="Secure Notes Vault", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.pack(pady=10)

        # Left panel: List of notes
        self.list_frame = ctk.CTkFrame(self, width=200)
        self.list_frame.pack(side="left", fill="y", padx=20, pady=20)
        
        self.refresh_btn = ctk.CTkButton(self.list_frame, text="Refresh Notes", command=self.load_notes)
        self.refresh_btn.pack(pady=10)
        
        self.notes_listbox = ctk.CTkScrollableFrame(self.list_frame, width=200, height=300)
        self.notes_listbox.pack(pady=10, fill="both", expand=True)

        # Right panel: Note Editor
        self.editor_frame = ctk.CTkFrame(self)
        self.editor_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)
        
        self.note_title_entry = ctk.CTkEntry(self.editor_frame, placeholder_text="Note Title", width=400)
        self.note_title_entry.pack(pady=10)

        self.note_content = ctk.CTkTextbox(self.editor_frame, width=400, height=200)
        self.note_content.pack(pady=10)

        self.note_password = ctk.CTkEntry(self.editor_frame, placeholder_text="Encryption Password", show="*", width=400)
        self.note_password.pack(pady=10)

        self.btn_frame = ctk.CTkFrame(self.editor_frame, fg_color="transparent")
        self.btn_frame.pack(pady=10)

        self.save_btn = ctk.CTkButton(self.btn_frame, text="Save Encrypted Note", command=self.save_note)
        self.save_btn.pack(side="left", padx=5)

        self.clear_btn = ctk.CTkButton(self.btn_frame, text="Clear", command=self.clear_editor)
        self.clear_btn.pack(side="left", padx=5)

        self.delete_btn = ctk.CTkButton(self.btn_frame, text="Delete Note", fg_color="#C0392B", hover_color="#922B21", command=self.delete_note)
        self.delete_btn.pack(side="left", padx=5)
        # Hide delete button initially until a note is opened
        self.delete_btn.pack_forget()

        self.current_notes = []
        self.current_note = None

    def load_notes(self):
        # Clear listbox
        for widget in self.notes_listbox.winfo_children():
            widget.destroy()
            
        try:
            self.current_notes = self.app_core['notes_controller'].get_my_notes()
            for note in self.current_notes:
                btn = ctk.CTkButton(self.notes_listbox, text=note.title, 
                                    command=lambda n=note: self.open_note(n))
                btn.pack(pady=5, fill="x")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load notes: {str(e)}")

    def open_note(self, note):
        pwd = ctk.CTkInputDialog(text="Enter password to decrypt note:", title="Unlock Note").get_input()
        if pwd:
            try:
                content = self.app_core['notes_controller'].decrypt_note(note.encrypted_content, pwd)
                self.clear_editor()
                self.note_title_entry.insert(0, note.title)
                self.note_content.insert("1.0", content)
                self.current_note = note
                self.delete_btn.pack(side="left", padx=5)
            except Exception as e:
                messagebox.showerror("Decryption Failed", str(e))

    def save_note(self):
        title = self.note_title_entry.get()
        content = self.note_content.get("1.0", "end-1c").strip()
        password = self.note_password.get()

        if not title or not content or not password:
            messagebox.showerror("Error", "All fields are required to save a note.")
            return

        try:
            # If editing an existing note, we ideally would update it, but for MVP let's just create a new one and delete old or just let create_note handle it.
            # Currently create_note always creates a new one. Let's delete the old one if editing.
            if self.current_note:
                self.app_core['notes_controller'].delete_note(self.current_note.note_id)

            self.app_core['notes_controller'].create_note(title, content, password)
            messagebox.showinfo("Success", "Note encrypted and saved successfully!")
            self.clear_editor()
            self.load_notes()
        except Exception as e:
            messagebox.showerror("Save Failed", str(e))

    def delete_note(self):
        if not self.current_note:
            return
        confirm = messagebox.askyesno("Delete Note", f"Are you sure you want to delete '{self.current_note.title}'?")
        if confirm:
            try:
                self.app_core['notes_controller'].delete_note(self.current_note.note_id)
                messagebox.showinfo("Success", "Note deleted successfully.")
                self.clear_editor()
                self.load_notes()
            except Exception as e:
                messagebox.showerror("Delete Failed", str(e))

    def clear_editor(self):
        self.note_title_entry.delete(0, "end")
        self.note_content.delete("1.0", "end")
        self.note_password.delete(0, "end")
        self.current_note = None
        self.delete_btn.pack_forget()
