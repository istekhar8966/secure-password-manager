# storage.py
import sqlite3

import config
import encryption

def init_db():
    """Initializes the database and creates the credentials table if it doesn't exist."""
    conn = sqlite3.connect(config.DATABASE_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS credentials (
            id INTEGER PRIMARY KEY,
            service TEXT NOT NULL,
            username TEXT NOT NULL,
            password BLOB NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def add_credential(service: str, username: str, password: str, key: bytes):
    """Adds a new encrypted credential to the database."""
    encrypted_password = encryption.encrypt(password, key)
    # TODO: Implement the database insertion logic
    print(f"(Not implemented) Adding {service} - {username}")

def get_all_credentials(key: bytes):
    """Retrieves and decrypts all credentials."""
    # TODO: Implement the database retrieval and decryption logic
    print("(Not implemented) Getting all credentials")
    return []

# Other functions (update, delete, search) will be added here
