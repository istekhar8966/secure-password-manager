# main.py
from rich.console import Console
from rich.prompt import Prompt
from rich.table import Table

import auth
import storage
import encryption
import utils
import config

console = Console()

def add_new_credential(key: bytes):
    """Prompts user for new credential details and saves them."""
    service = Prompt.ask("Enter the service name (e.g., Google, GitHub)")
    username = Prompt.ask(f"Enter your username for {service}")
    
    generate = Prompt.ask("Generate a strong password?", choices=["y", "n"], default="y")
    if generate == 'y':
        password = utils.generate_password()
        console.print(f"Generated password: [bold cyan]{password}[/bold cyan]")
    else:
        password = Prompt.ask("Enter the password", password=True)

    storage.add_credential(service, username, password, key)
    console.print("[bold green]Credential added successfully![/bold green]")

def view_credentials(key: bytes):
    """Displays all stored credentials in a table."""
    credentials = storage.get_all_credentials(key)
    if not credentials:
        console.print("[yellow]No credentials stored yet.[/yellow]")
        return

    table = Table(title="Stored Credentials")
    table.add_column("ID", style="dim")
    table.add_column("Service", style="cyan")
    table.add_column("Username", style="green")
    table.add_column("Password", style="red")

    for cred in credentials:
        # In a real implementation, you would decrypt the password here
        # For the skeleton, we'll just show a placeholder
        table.add_row(str(cred['id']), cred['service'], cred['username'], "********")

    console.print(table)

def main_loop(key: bytes):
    """The main interactive loop of the password manager."""
    while True:
        console.print("\n[bold]Menu:[/bold]")
        console.print("1. Add new credential")
        console.print("2. View all credentials")
        console.print("3. Search for a credential")
        console.print("4. Quit")

        choice = Prompt.ask("Choose an option", choices=["1", "2", "3", "4"])

        if choice == '1':
            add_new_credential(key)
        elif choice == '2':
            view_credentials(key)
        elif choice == '3':
            # Placeholder for search functionality
            console.print("[yellow]Search functionality not yet implemented.[/yellow]")
        elif choice == '4':
            console.print("[bold blue]Goodbye![/bold blue]")
            break

if __name__ == "__main__":
    storage.init_db() # Ensure DB and table exist
    master_password = auth.authenticate()

    if master_password:
        with open(config.SALT_FILE, 'rb') as f:
            salt = f.read()
        derived_key = encryption.derive_key(master_password, salt)
        main_loop(derived_key)
