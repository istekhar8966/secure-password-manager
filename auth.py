# auth.py
import hashlib
import getpass
from pathlib import Path

from rich.console import Console

import config
import encryption

console = Console()

def first_time_setup():
    """Guides the user to create a master password for the first time."""
    console.print("[bold yellow]Welcome! Let's set up your password manager.[/bold yellow]")
    password = getpass.getpass("Create a new master password: ")
    confirm_password = getpass.getpass("Confirm your master password: ")

    if password != confirm_password:
        console.print("[bold red]Passwords do not match. Please try again.[/bold red]")
        return first_time_setup()

    # Hash the master password
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    with open(config.HASH_FILE, 'w') as f:
        f.write(hashed_password)

    # Generate and save a salt for key derivation
    salt = encryption.generate_salt()
    with open(config.SALT_FILE, 'wb') as f:
        f.write(salt)
    
    console.print("[bold green]Master password set successfully![/bold green]")
    return password

def authenticate() -> str | None:
    """Authenticates the user and returns the master password if correct."""
    if not Path(config.HASH_FILE).exists():
        return first_time_setup()

    password = getpass.getpass("Enter your master password: ")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    with open(config.HASH_FILE, 'r') as f:
        stored_hash = f.read()

    if hashed_password == stored_hash:
        console.print("[bold green]Authentication successful.[/bold green]")
        return password
    else:
        console.print("[bold red]Authentication failed. Incorrect password.[/bold red]")
        return None
