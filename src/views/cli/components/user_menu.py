from rich.console import Console

console = Console()


class MenuUserViews:
    @staticmethod
    def menu():
        console.print("\n")
        margin = " " * 10
        console.print(
            f"{margin}[bold sky_blue3]────────────── DASHBOARD USER ──────────────[/bold sky_blue3]"
        )
        console.print(f"{margin}[bold sky_blue3][1][/bold sky_blue3] Datasets User")
        console.print(f"{margin}[blod sky_blue3][2][/bold sky_blue3] Profile")
        console.print(f"{margin}[bold sky_blue3][3][/bold sky_blue3] Logout")
        console.print("\n")

    @staticmethod
    def menu_datasets():
        console.print("\n")
        margin = " " * 10
        console.print(
            "[bold sky_blue3]────────────── DATASETS USER ──────────────[/bold sky_blue3]"
        )
        console.print(f"{margin}[bold sky_blue3][1][/bold sky_blue3] Create Datasets")
        console.print(f"{margin}[blod sky_blue3][2][/bold sky_blue3] Views Datasets")
        console.print(f"{margin}[bold sky_blue3][3][/bold sky_blue3] Back")
        console.print("\n")

    @staticmethod
    def menu_profile():
        console.print("\n")
        margin = " " * 10
        console.print(
            f"{margin}[bold sky_blue3]────────────── PROFILE ──────────────[/bold sky_blue3]"
        )
        console.print(f"{margin}[bold sky_blue3][1][/bold sky_blue3] Edit username")
        console.print(f"{margin}[bold sky_blue3][2][/bold sky_blue3] Edit password")
        console.print(f"{margin}[bold grey50][3] Logout[/bold grey50]")
        console.print("\n")

