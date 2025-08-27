# utils.py
import secrets
import string
import time
import pyperclip

from rich.console import Console

import config

console = Console()

def generate_password() -> str:
    """Generates a strong, random password."""
    alphabet = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(alphabet) for i in range(config.PASSWORD_LENGTH))
    return password

def copy_to_clipboard(text: str):
    """Copies text to the clipboard and clears it after 30 seconds."""
    try:
        pyperclip.copy(text)
        console.print("[green]Password copied to clipboard. It will be cleared in 30 seconds.[/green]")
        time.sleep(30)
        pyperclip.copy('')
        console.print("[yellow]Clipboard cleared.[/yellow]")
    except pyperclip.PyperclipException:
        console.print("[bold red]Clipboard functionality is not available on this system.[/bold red]")
        console.print(f"Your password is: [bold]{text}[/bold]")
