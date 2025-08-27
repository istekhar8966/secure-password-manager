# Secure Offline Password Manager

A simple, secure, command-line based password manager built with Python. It operates completely offline and encrypts your data locally using AES-256.

## Key Features

- **Master Password Authentication**: Secure entry point to the application.
- **AES-256 Encryption**: All credentials are encrypted using a key derived from your master password.
- **Local Storage**: Your data is stored in an SQLite database file on your machine. It never leaves your computer.
- **CRUD Operations**: Add, View, Update, Delete, and Search for credentials.
- **Strong Password Generation**: Create cryptographically secure passwords.
- **Secure Clipboard**: Automatically clears the clipboard 30 seconds after copying a password.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone [<your-repo-url>](https://github.com/istekhar8966/secure-password-manager.git)
    cd secure-password-manager
    ```

2.  **Create a virtual environment and activate it:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

-   **First Run**

    The first time you run the application, you will be prompted to create a new master password. This password is the key to your vault.

    ```bash
    python main.py
    ```

-   **Subsequent Runs**

    You will be asked for your master password to unlock the vault.

    ```bash
    python main.py
    ```

### Example Screenshots

**Authentication Prompt:**
```
Enter your master password: ****
[Authentication successful.]
```

**Main Menu:**
```
Menu:
1. Add new credential
2. View all credentials
3. Search for a credential
4. Quit
Choose an option: 
```

**Viewing Credentials:**
```
┏━━━━┳━━━━━━━━━┳━━━━━━━━━━━━━━┳━━━━━━━━━━┓
┃ ID ┃ Service ┃ Username     ┃ Password ┃
┡━━━━╇━━━━━━━━━╇━━━━━━━━━━━━━━╇━━━━━━━━━━┩
│ 1  │ Google  │ user@gmail.com │ ******** │
│ 2  │ GitHub  │ user_github  │ ******** │
└────┴─────────┴──────────────┴──────────┘
```

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
