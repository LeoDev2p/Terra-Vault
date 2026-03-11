from rich.console import Console

console = Console()

class MenuUserViews:
    @staticmethod
    def menu():
        console.print("\n[1] View Vaults", style="bold cyan")
        console.print("[2] Create Vault", style="bold cyan")
        console.print("[3] Profile", style="bold cyan")
        console.print("[4] Logout", style="bold cyan")
