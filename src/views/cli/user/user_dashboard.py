import time

from src.utils.helpers import ViewHelper
from src.views.cli.components.display import BaseDisplay, DisplayViews
from src.views.cli.components.user_menu import MenuUserViews
from src.views.cli.forms.base import BaseForms
from src.views.cli.user.profile_view import Profile
from src.views.cli.user.user_datasets import DatasetsUser


class DashboardUser:
    def __init__(self, controller):
        self.controller = controller
        self.datasets = DatasetsUser(controller)
        self.profile = Profile(controller)

    def run(self):
        while True:
            ViewHelper.clear_screen()
            DisplayViews.banner()
            MenuUserViews.menu()

            option = BaseForms.option_forms()
            BaseDisplay.show_message("\n")

            match option:
                case 1:
                    self.datasets.run()
                case 2:
                    self.profile.run()
                case 3:
                    BaseDisplay.show_message("Closing session ....")
                    time.sleep(0.5)
                    self.controller.auth.logout()
                    break
                case _:
                    BaseDisplay.show_message("Invalid option. Please try again.")
                    time.sleep(2)
