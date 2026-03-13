from rich.console import Console

console = Console()

class MenuAdminViews:
    @staticmethod
    def menu():
        console.print("\n")
        margin = " " * 10
        console.print(f"{margin}[bold sky_blue3]────────────── DASHBOARD ADMIN ──────────────[/bold sky_blue3]")
        console.print(f"{margin}[bold sky_blue3][1][/bold sky_blue3] User Management")
        console.print(f"{margin}[bold sky_blue3][2][/bold sky_blue3] Log Analyzer")
        console.print(f"{margin}[bold sky_blue3][3][/bold sky_blue3] Datasets Management")
        console.print(f"{margin}[bold grey50][4] Logout[/bold grey50]")
        console.print("\n")

        #        console.print("[bold sky_blue3][3][/bold sky_blue3] Datasets Rollback")
    
    @staticmethod
    def menu_user_mgmt():
        console.print("\n")
        margin = " " * 10
        console.print(f"{margin}[bold sky_blue3]────────────── USER MANAGEMENT ──────────────[/bold sky_blue3]")
        console.print(f"{margin}[bold sky_blue3][1][/bold sky_blue3] Create User")
        console.print(f"{margin}[bold sky_blue3][2][/bold sky_blue3] Edit Users")
        console.print(f"{margin}[bold sky_blue3][3][/bold sky_blue3] View Users")
        console.print(f"{margin}[bold sky_blue3][4][/bold sky_blue3] Delete Users")
        console.print(f"{margin}[bold grey50][5] Back[/bold grey50]")
        console.print("\n")
    
    @staticmethod
    def menu_log_analizer():
        console.print("\n")
        margin = " " * 10
        console.print(f"{margin}[bold sky_blue3]────────────── LOGS ANALIZER ──────────────[/bold sky_blue3]")
        console.print(f"{margin}[bold sky_blue3][1][/bold sky_blue3] View all logs")
        console.print(f"{margin}[bold sky_blue3][2][/bold sky_blue3] View critical logs")
        console.print(f"{margin}[bold sky_blue3][3][/bold sky_blue3] View warning logs")
        console.print(f"{margin}[bold sky_blue3][4][/bold sky_blue3] View info logs")
        console.print(f"{margin}[bold grey50][5] Back[/bold grey50]")
        console.print("\n")

    @staticmethod
    def menu_datasets_mgmt():
        console.print("\n")
        margin = " " * 10
        console.print(f"{margin}[bold sky_blue3]────────────── DATATSETS MANAGEMENT ──────────────[/bold sky_blue3]")
        console.print(f"{margin}[bold sky_blue3][1][/bold sky_blue3] Datasets Managenet")
        console.print(f"{margin}[bold sky_blue3][2][/bold sky_blue3] Datasets Rollback")
        console.print(f"{margin}[bold grey50][3] Back[/bold grey50]")
        console.print("\n")
    
    @staticmethod
    def menu_datasets_views():
        console.print("\n")
        margin = " " * 10
        console.print(f"{margin}[bold sky_blue3]────────────── DATATSETS VIEWS ──────────────[/bold sky_blue3]")
        console.print(f"{margin}[bold sky_blue3][1][/bold sky_blue3] Create Datasets")
        console.print(f"{margin}[bold sky_blue3][2][/bold sky_blue3] Edit Datasets")
        console.print(f"{margin}[bold sky_blue3][3][/bold sky_blue3] Views Datasets")
        console.print(f"{margin}[bold sky_blue3][4][/bold sky_blue3] Delete Datasets")
        console.print(f"{margin}[bold grey50][5] Back[/bold grey50]")
        console.print("\n")
    
    @staticmethod
    def menu_datasets_rollback():
        console.print("\n")
        margin = " " * 10
        console.print(f"{margin}[bold sky_blue3]────────────── DATATSETS MANAGEMENT ──────────────[/bold sky_blue3]")
        console.print(f"{margin}[bold sky_blue3][1][/bold sky_blue3] List change history")
        console.print(f"{margin}[bold sky_blue3][2][/bold sky_blue3] Restore a dataset")
        console.print(f"{margin}[bold grey50][3] Back[/bold grey50]")
        console.print("\n")
