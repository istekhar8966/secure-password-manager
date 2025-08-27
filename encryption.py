# encryption.py
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend

import config

def derive_key(password: str, salt: bytes) -> bytes:
    """Derives a 32-byte key from the master password and salt."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100_000,
        backend=default_backend()
    )
    return kdf.derive(password.encode())

def generate_salt() -> bytes:
    """Generates a new random salt."""
    return os.urandom(16)

def encrypt(data: str, key: bytes) -> bytes:
    """Encrypts data using AES-GCM."""
    aesgcm = AESGCM(key)
    nonce = os.urandom(12) # GCM nonce
    encrypted_data = aesgcm.encrypt(nonce, data.encode(), None)
    return nonce + encrypted_data

def decrypt(encrypted_data_with_nonce: bytes, key: bytes) -> str:
    """Decrypts data using AES-GCM."""
    nonce = encrypted_data_with_nonce[:12]
    encrypted_data = encrypted_data_with_nonce[12:]
    aesgcm = AESGCM(key)
    decrypted_data = aesgcm.decrypt(nonce, encrypted_data, None)
    return decrypted_data.decode()
