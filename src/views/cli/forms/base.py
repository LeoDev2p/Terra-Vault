from rich.console import Console

console = Console()


class BaseForms:
    @staticmethod
    def option_forms():
        try:
            option = int(
                console.input(r"[bold bright_black]\[option]: [/bold bright_black]")
            )
            return option
        except ValueError as e:
            console.print(f"Error: {e}", style="bold indian_red")
            return None

    @staticmethod
    def id_forms():
        try:
            id = int(
                console.input(
                    "\n[bold bright_black]\\[select id]: [/bold bright_black]"
                )
            )
            return id
        except ValueError as e:
            console.print(f"Error: {e}", style="bold indian_red")
            return None

    @staticmethod
    def ask_forms(question="Do you want to continue?"):
        try:
            ask = console.input(
                f"\n[bold sky_blue3]{question} (Y/N): [/bold sky_blue3]"
            ).upper()
        except Exception as e:
            console.print(f"Error: {e}", style="bold indian_red")
            return None
        return ask

    @staticmethod
    def search_forms(title_name="Search"):
        try:
            title = console.input(
                f"\n[bold bright_black]\[{title_name}]: [/bold bright_black]"
            )
            return title
        except ValueError as e:
            console.print(f"Error: {e}", style="bold indian_red")
