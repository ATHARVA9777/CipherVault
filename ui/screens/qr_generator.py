import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
import os

from services.web_server import start_server as srv_start, get_server_url as get_srv_url, get_local_ip as get_local_ip, get_message_queue, stop_server

class QRGeneratorScreen(ctk.CTkFrame):
    def __init__(self, master, app_core, switch_frame_callback):
        super().__init__(master)
        self.app_core = app_core
        self.switch_frame = switch_frame_callback
        self.server_running = False

        # Top Bar
        self.top_bar = ctk.CTkFrame(self, height=50, corner_radius=0)
        self.top_bar.pack(fill="x")
        self.back_btn = ctk.CTkButton(self.top_bar, text="Back to Dashboard", width=150, command=lambda: self.switch_frame("DashboardScreen"))
        self.back_btn.pack(side="left", padx=10, pady=10)

        self.title_label = ctk.CTkLabel(self, text="Advanced QR Messenger", font=ctk.CTkFont(size=28, weight="bold"))
        self.title_label.pack(pady=20)

        # Server Status Card
        self.server_card = ctk.CTkFrame(self, corner_radius=12)
        self.server_card.pack(pady=10, padx=50, fill="x")

        self.server_status_label = ctk.CTkLabel(self.server_card, text="Server: Stopped", font=ctk.CTkFont(size=14))
        self.server_status_label.pack(side="left", padx=20, pady=15)

        self.server_url_label = ctk.CTkLabel(self.server_card, text="", font=ctk.CTkFont(size=12))
        self.server_url_label.pack(side="left", padx=20)

        self.toggle_server_btn = ctk.CTkButton(self.server_card, text="Start Server", width=120, command=self.toggle_server)
        self.toggle_server_btn.pack(side="right", padx=20, pady=15)

        # Input Card
        self.input_card = ctk.CTkFrame(self, corner_radius=15)
        self.input_card.pack(pady=10, padx=50, fill="x")

        self.label_entry = ctk.CTkEntry(self.input_card, placeholder_text="Label (optional)", height=35)
        self.label_entry.pack(pady=15, padx=40, fill="x")

        self.input_text = ctk.CTkTextbox(self.input_card, height=100)
        self.input_text.pack(pady=5, padx=40, fill="x")
        self.input_text.insert("1.0", "Enter your secret message here...")

        self.generate_btn = ctk.CTkButton(self.input_card, text="Generate QR Code", height=40, font=ctk.CTkFont(weight="bold"), command=self.generate_qr)
        self.generate_btn.pack(pady=15, padx=40)

        self.qr_display = ctk.CTkLabel(self, text="")
        self.qr_display.pack(pady=20, padx=40)

        self.url_label = ctk.CTkLabel(self, text="", text_color="green")
        self.url_label.pack(pady=5)

        self.qr_info_label = ctk.CTkLabel(self, text="", text_color="gray")
        self.qr_info_label.pack(pady=5)

        self.after(1000, self.poll_messages)

    def toggle_server(self):
        if self.server_running:
            self.stop_server()
        else:
            self.start_server()

    def start_server(self):
        if srv_start():
            self.server_running = True
            self.server_status_label.configure(text="Server: Running", text_color="#4ade80")
            self.toggle_server_btn.configure(text="Stop Server", fg_color="#c42b1c", hover_color="#a02318")
            ip = get_local_ip()
            url = get_srv_url()
            self.server_url_label.configure(text=f"Local: {url}/p/<uuid>  (LAN: {url})")
        else:
            messagebox.showerror("Error", "Could not start web server. Port may be in use.")

    def stop_server(self):
        stop_server()
        self.server_running = False
        self.server_status_label.configure(text="Server: Stopped", text_color="#f87171")
        self.toggle_server_btn.configure(text="Start Server", fg_color=None, hover_color=None)
        self.server_url_label.configure(text="")

    def generate_qr(self):
        text = self.input_text.get("1.0", "end-1c").strip()
        label = self.label_entry.get().strip()

        if not text or text == "Enter your secret message here...":
            messagebox.showerror("Error", "Please enter a message.")
            return

        if not srv_start():
            messagebox.showerror("Error", "Could not start web server. Try again.")
            return

        try:
            result = self.app_core['qr_controller'].generate_qr(text, label)
            qr_file_path = result['file_path']
            url = result['url']

            if os.path.exists(qr_file_path):
                img = ctk.CTkImage(light_image=Image.open(qr_file_path),
                                   dark_image=Image.open(qr_file_path),
                                   size=(220, 220))
                self.qr_display.configure(image=img)
                self.url_label.configure(text=f"Scan URL: {url}")
                self.qr_info_label.configure(text="Scan with any mobile browser to view & reply")
        except Exception as e:
            messagebox.showerror("QR Generation Failed", str(e))

    def poll_messages(self):
        q = get_message_queue()
        try:
            while True:
                data = q.get_nowait()
                msg = data.get('message', '')
                if msg:
                    messagebox.showinfo("New Message Received", msg)
        except Exception:
            pass
        self.after(1000, self.poll_messages)
