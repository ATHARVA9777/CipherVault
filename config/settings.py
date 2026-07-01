import os

# Application Settings
APP_NAME = "CipherVault Pro"
VERSION = "1.0.0"
AUTHOR = "CipherVault Team"

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "ciphervault.db")
QR_STORAGE_DIR = os.path.join(BASE_DIR, "qr_storage")

# Ensure directories exist
os.makedirs(QR_STORAGE_DIR, exist_ok=True)

# UI Settings
THEME = "dark" # "light", "dark", "system"
COLOR_THEME = "blue" # "blue", "green", "dark-blue"
