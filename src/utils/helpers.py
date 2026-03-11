import time
from typing import Any


class TextHelper:
    """Class to manage text."""

    @staticmethod
    def normalize(data: Any) -> Any:
        """
        Recursively normalizes data (strings, lists, tuples).
        Converts strings to lowercase and removes spaces.
        """
        if isinstance(data, str):
            return data.strip().lower()

        if isinstance(data, (list, tuple)):
            return type(data)(TextHelper.normalize(item) for item in data)

        if isinstance(data, dict):
            return {k: TextHelper.normalize(v) for k, v in data.items()}

        return data


class ViewHelper:
    @staticmethod
    def clear_screen():
        import os

        os.system("cls" if os.name == "nt" else "clear")

    @staticmethod
    def progress_bar():
        """Display a progress bar in the console."""
        from rich.progress import track

        print()
        for _ in track(
            range(101), description="[bold sky_blue3]Processing...[/bold sky_blue3]"
        ):
            time.sleep(0.01)  # Faster for better UX during tests
        print("\n")
