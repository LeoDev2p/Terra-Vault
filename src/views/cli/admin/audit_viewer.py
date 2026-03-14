from src.utils.helpers import ViewHelper
from src.views.cli.components.admin_menu import MenuAdminViews
from src.views.cli.components.display import BaseDisplay, DisplayViews
from src.views.cli.forms.base import BaseForms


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
                    BaseDisplay.show_message("Search by log type (Optional)")
                    BaseDisplay.show_message("[1]. INFO    [2]. WARNING    [3]. CRITICAL   [Enter] Omitir")

                    search = BaseForms.search_forms("Search logs")
                    data = self.controller.audit.get_log_history(search)
                    if not data:
                        BaseDisplay.show_message("Logs not found or empty")
                
                    DisplayViews.show_table(data)
                    if BaseForms.ask_forms() == "Y":
                        continue

                case 2:
                    break
                case _:
                    BaseDisplay.show_message("Invalid option. Please try again.")
