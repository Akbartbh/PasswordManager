# Encryption System

import cryptography.fernet
import base64
import hashlib

def generate_key(master_password):
    key = hashlib.sha256(master_password.encode()).digest()
    return base64.urlsafe_b64encode(key)

def encrypt_password(password, key):
    f = cryptography.fernet.Fernet(key)
    return f.encrypt(password.encode()).decode()

def decrypt_password(encrypted_password, key):
    f = cryptography.fernet.Fernet(key)
    return f.decrypt(encrypted_password.encode()).decode()