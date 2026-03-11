from rich.console import Console

console = Console()

class AuthForms:
    @staticmethod
    def login():
        email = console.input(r"[bold bright_black]\[email]: [/bold bright_black]")
        password = console.input(r"[bold bright_black]\[password]: [/bold bright_black]")

        return email, password
    
    @staticmethod
    def register():
        username = console.input(r"[bold bright_black]\[username]: [/bold bright_black]")
        email = console.input(r"[bold bright_black]\[email]: [/bold bright_black]")
        password = console.input(r"[bold bright_black]\[password]: [/bold bright_black]")

        return {
            "username": username,
            "email": email,
            "password": password
        }
    