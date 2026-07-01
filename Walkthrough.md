# CipherVault Pro MVP - Walkthrough

I have completed the implementation of the **CipherVault Pro MVP** exactly as per your architectural and feature requirements. The application has been built with Python and CustomTkinter, leveraging a secure modular architecture (MVC + Service + Security Layers).

## Implementation Details

1. **Authentication (bcrypt + SQLite)**
   - Used SQLite (via SQLAlchemy) for this MVP to ensure zero-setup execution. The models can easily be migrated to PostgreSQL later by simply changing the connection string in `config/database.py`.
   - Passwords are securely hashed using `bcrypt` and verified on login.
   - Registration includes dynamic real-time password strength checking.

2. **AES Text Encryption & Decryption**
   - Implemented using the `cryptography` library's `Fernet` (AES-128-CBC with HMAC).
   - PBKDF2HMAC is used to stretch user passwords into secure 32-byte AES keys.
   - A unique salt is generated per encryption and securely packaged with the ciphertext to allow seamless decryption.

3. **Secure Notes Vault**
   - Users can create notes with titles and plain text contents.
   - The content is AES-encrypted before being stored in the database.
   - Retrieving a note prompts the user for their decryption password.

4. **QR Code Generator**
   - Users can encrypt text with a password and directly generate a QR code from the ciphertext.
   - QR codes are saved as PNG files in the `qr_storage/` directory and their paths are tracked in the database.

5. **History Tracking**
   - Every major action (Login, Register, Encrypt, Decrypt, Note Creation/Deletion, QR Generation) is logged in the `history_logs` table for auditing.

6. **CustomTkinter Dashboard**
   - A fully functional, modern Dark-themed UI with a sidebar for navigation and responsive widgets.

## How to Run

1. **Install Dependencies**
   Navigate to the project folder and install the required libraries:
   ```bash
   cd CipherVaultPro
   pip install -r requirements.txt
   ```

2. **Launch the App**
   Run the main entry point to initialize the database and start the GUI:
   ```bash
   python main.py
   ```

## Next Steps for Version 2
As planned in your MVP scope, future updates can focus on:
- File Encryption
- PostgreSQL Migration (if a centralized server is needed)
- Multi-Factor Authentication
- Cloud Backup Integration

The application is now ready for testing and use. Enjoy your new secure vault!
