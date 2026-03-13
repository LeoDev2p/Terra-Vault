from src.utils.helpers import ViewHelper
from src.views.cli.components.admin_menu import MenuAdminViews
from src.views.cli.components.display import BaseDisplay, DisplayViews
from src.views.cli.forms.base import BaseForms


class DatasetsUser:
    def __init__(self, controller):
        self.controller = controller

    def run(self):
        while True:
            ViewHelper.clear_screen()
            DisplayViews.banner()
            MenuAdminViews.menu_datasets_views()

            option = BaseForms.option_forms()

            match option:
                case 1:
                    pass
                case 2:
                    pass
                case 4:
                    break
                case _:
                    BaseDisplay.show_message("Invalid option. Please try again.")
