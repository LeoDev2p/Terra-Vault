from rich.console import Console

console = Console()

class UserForms:
    @staticmethod
    def login() -> tuple:
        email = console.input(r"[bold bright_black]\[email]: [/bold bright_black]")
        password = console.input(r"[bold bright_black]\[password]: [/bold bright_black]")

        return email, password
    
    @staticmethod
    def register() -> dict:
        username = console.input(r"[bold bright_black]\[username]: [/bold bright_black]")
        email = console.input(r"[bold bright_black]\[email]: [/bold bright_black]")
        password = console.input(r"[bold bright_black]\[password]: [/bold bright_black]")

        return {
            "username": username,
            "email": email,
            "password": password
        }
    
    @staticmethod
    def edit_user(field = "username") -> dict:
        value = console.input(rf"[bold bright_black]\[{field}]: [/bold bright_black]")
        return {field: value}
    