import time

from src.core.session import Session
from src.utils.helpers import ViewHelper
from src.views.cli.admin.audit_viewer import LogAnalizers
from src.views.cli.admin.dataset_mgmt import DatasetsManagement
from src.views.cli.admin.user_mgmt import UserManagement
from src.views.cli.components.admin_menu import MenuAdminViews
from src.views.cli.components.display import BaseDisplay, DisplayViews
from src.views.cli.forms.base import BaseForms
from src.views.cli.user.profile_view import Profile


class DashboardAdmin:
    def __init__(self, controller):
        self.controller = controller
        self.user_mgmt = UserManagement(controller)
        self.log_analizer = LogAnalizers(controller)
        self.daatsets_mgmt = DatasetsManagement(controller)
        self.profile = Profile(controller)

    def run(self):
        while True:
            ViewHelper.clear_screen()
            DisplayViews.banner()
            MenuAdminViews.menu()

            option = BaseForms.option_forms()

            match option:
                case 1:
                    self.user_mgmt.run()
                case 2:
                    self.log_analizer.run()
                case 3:
                    self.daatsets_mgmt.run()
                case 4:
                    self.profile.run()
                case 5:
                    BaseDisplay.show_message("Closing session ....")
                    time.sleep(0.5)
                    Session.end()
                    break
                case _:
                    BaseDisplay.show_message("Invalid option. Please try again.")
                    time.sleep(2.5)
