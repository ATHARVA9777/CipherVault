import json
import queue
import socket
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse
from config.database import get_db
from models.qr import QRCode

_msg_queue = queue.Queue()
_server = None
_server_thread = None
_port = 5000


def get_message_queue():
    return _msg_queue


def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))
        return s.getsockname()[0]
    except Exception:
        return '127.0.0.1'
    finally:
        s.close()


class QRHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path.startswith('/p/'):
            qr_uuid = parsed.path.split('/')[-1]
            db = next(get_db())
            try:
                qr = db.query(QRCode).filter(QRCode.qr_uuid == qr_uuid).first()
                if qr:
                    message = qr.message or "No message content."
                else:
                    message = "Message not found or has expired."
            finally:
                db.close()

            html = self._render_page(qr_uuid, message)
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(html.encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path.startswith('/api/send/'):
            qr_uuid = parsed.path.split('/')[-1]
            try:
                length = int(self.headers.get('Content-Length', 0))
                body = self.rfile.read(length)
                data = json.loads(body)
                msg = data.get('message', '')
                _msg_queue.put({'uuid': qr_uuid, 'message': msg})
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps({'status': 'ok'}).encode())
            except Exception:
                self.send_response(400)
                self.end_headers()
        else:
            self.send_response(404)
            self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def _render_page(self, qr_uuid, message):
        return f"""<!DOCTYPE html>
<html><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CipherVault Secure Message</title>
<style>
body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; display: flex; justify-content: center; align-items: center; margin: 0; padding: 20px; }}
.card {{ background: white; padding: 30px; border-radius: 16px; box-shadow: 0 10px 40px rgba(0,0,0,0.3); max-width: 420px; width: 100%; text-align: center; }}
h1 {{ color: #333; font-size: 24px; margin: 0 0 20px 0; font-weight: 700; }}
.icon {{ font-size: 48px; margin-bottom: 15px; }}
.message-box {{ background: #f5f7ff; border: 2px solid #667eea; border-radius: 12px; padding: 20px; margin: 20px 0; text-align: left; word-break: break-word; white-space: pre-wrap; color: #333; font-size: 16px; line-height: 1.5; }}
textarea {{ width: 100%; padding: 14px; border: 2px solid #e0e0e0; border-radius: 12px; font-size: 16px; box-sizing: border-box; resize: none; height: 90px; transition: border-color 0.2s; }}
textarea:focus {{ border-color: #667eea; outline: none; }}
button {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border: none; padding: 14px; border-radius: 12px; font-size: 16px; font-weight: 600; cursor: pointer; margin-top: 12px; width: 100%; transition: transform 0.1s; }}
button:active {{ transform: scale(0.98); }}
.footer {{ margin-top: 20px; font-size: 12px; color: #999; }}
</style></head>
<body>
<div class="card">
    <div class="icon">&#x1F510;</div>
    <h1>Secure Message</h1>
    <div class="message-box">{message}</div>
    <textarea id="reply" placeholder="Type your reply..."></textarea>
    <button onclick="sendReply()">Send Reply</button>
    <div class="footer">Scanned via CipherVault Pro</div>
</div>
<script>
function sendReply() {{
    const msg = document.getElementById('reply').value;
    if (!msg.trim()) {{ alert('Please enter a message'); return; }}
    fetch('/api/send/{qr_uuid}', {{
        method: 'POST',
        headers: {{'Content-Type': 'application/json'}},
        body: JSON.stringify({{message: msg}})
    }})
    .then(r => r.text())
    .then(t => {{ alert('Reply sent successfully!'); document.getElementById('reply').value=''; }})
    .catch(e => {{ alert('Failed to send reply'); }});
}}
</script>
</body></html>"""

    def log_message(self, format, *args):
        pass


def start_server(port=5000):
    global _server, _server_thread, _port
    _port = port
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        s.connect(('127.0.0.1', port))
        s.close()
        return True
    except (OSError, ConnectionRefusedError):
        pass

    try:
        _server = HTTPServer(('0.0.0.0', port), QRHandler)
        _server_thread = threading.Thread(target=_server.serve_forever, daemon=True)
        _server_thread.start()
        return True
    except OSError:
        return False


def get_server_url():
    ip = get_local_ip()
    if _server:
        return f"http://{ip}:{_port}"
    return None


def stop_server():
    global _server
    if _server:
        _server.shutdown()
        _server = None
