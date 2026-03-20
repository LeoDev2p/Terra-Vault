from src.utils.helpers import ViewHelper
from src.views.cli.components.admin_menu import MenuAdminViews
from src.views.cli.components.display import BaseDisplay, DisplayViews
from src.views.cli.forms.base import BaseForms
import time


class LogAnalizers:
    def __init__(self, controller):
        self.controller = controller

    def run(self):
        while True:
            ViewHelper.clear_screen()
            DisplayViews.banner()
            MenuAdminViews.menu_log_analizer()

            option = BaseForms.option_forms()
            BaseDisplay.show_message("\n")

            match option:
                case 1:
                    while True:
                        BaseDisplay.show_message("Search by log type (Optional) or id log (optional) or date (optional)")
                        BaseDisplay.show_message("\nEj: 'INFO', 'WARNING', 'CRITICAL'")
                        BaseDisplay.show_message("Ej: id log -> '1'")
                        BaseDisplay.show_message("Ej: year-Month-day  -> '2026-06' or '2026-24' or '2026-06-24'\n")
                        BaseDisplay.show_message("[1]. INFO    [2]. WARNING    [3]. CRITICAL   [Enter] Omitir")

                        search = BaseForms.search_forms("Search logs")
                        try:
                            data = self.controller.audit.get_log_history(search)
                        except KeyError as e:
                            BaseDisplay.show_error(f"\nKey exceeded, range between 1 and 3")
                            BaseDisplay.show_message("If it's a date, first the year -> 2026-xx-xx")

                            if BaseForms.ask_forms() == "Y":
                                continue

                        except FileNotFoundError as e:
                            BaseDisplay.show_error(f"File not found: {e}")

                            if BaseForms.ask_forms() == "Y":
                                continue

                        if not data:
                            BaseDisplay.show_message("Logs not found or empty")
                    
                        DisplayViews.show_table(data)
                        if BaseForms.ask_forms() != "Y":
                            break
                        

                case 2:
                    break
                case _:
                    BaseDisplay.show_message("Invalid option. Please try again.")
                    time.sleep(2.5)
