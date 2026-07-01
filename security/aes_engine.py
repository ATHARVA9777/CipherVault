import base64
import os
from cryptography.fernet import Fernet
from cryptography.fernet import InvalidToken
from security.key_manager import KeyManager

class AESEngine:
    @staticmethod
    def encrypt_text(plain_text: str, password: str) -> str:
        """
        Encrypt text using AES-128-CBC with HMAC (Fernet).
        The salt is prepended to the cipher text so it can be extracted during decryption.
        """
        # Generate a unique salt for this encryption
        key_base64, salt = KeyManager.generate_key_from_password(password)
        fernet = Fernet(key_base64)
        
        cipher_text = fernet.encrypt(plain_text.encode('utf-8'))
        
        # We need to store the salt along with the cipher text.
        # We'll encode salt (16 bytes) in base64, then append the cipher text.
        salt_b64 = base64.urlsafe_b64encode(salt).decode('utf-8')
        cipher_text_str = cipher_text.decode('utf-8')
        
        # Format: SALT_B64:CIPHER_TEXT
        return f"{salt_b64}:{cipher_text_str}"

    @staticmethod
    def decrypt_text(encrypted_string: str, password: str) -> str:
        """
        Decrypt text using AES-128-CBC with HMAC (Fernet).
        """
        try:
            parts = encrypted_string.split(":", 1)
            if len(parts) != 2:
                raise ValueError("Invalid encrypted data format.")
                
            salt_b64, cipher_text_str = parts
            salt = base64.urlsafe_b64decode(salt_b64.encode('utf-8'))
            
            key_base64, _ = KeyManager.generate_key_from_password(password, salt=salt)
            fernet = Fernet(key_base64)
            
            plain_text = fernet.decrypt(cipher_text_str.encode('utf-8'))
            return plain_text.decode('utf-8')
        except InvalidToken:
            raise ValueError("Incorrect password or corrupted data.")
        except Exception as e:
            raise ValueError(f"Decryption failed: {str(e)}")
