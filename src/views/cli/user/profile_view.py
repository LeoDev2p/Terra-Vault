from src.utils.helpers import ViewHelper
from src.views.cli.components.display import BaseDisplay, DisplayViews
from src.views.cli.components.user_menu import MenuUserViews
from src.views.cli.forms.base import BaseForms
import time
from src.core.session import Session
from src.views.cli.forms.user import UserForms
from src.core.exceptions import RequiredDataError, ModelsError


class Profile:
    def __init__(self, controller):
        self.controller = controller

    def run(self):
        while True:
            ViewHelper.clear_screen()
            DisplayViews.banner()
            MenuUserViews.menu_profile()

            BaseDisplay.show_message(f"!Welcome {Session.get_username()} to Terra-Sync!")
            BaseDisplay.show_message(f"Username : {Session.get_username()}  |  Role: {Session.get_role()}\n")

            option = BaseForms.option_forms()

            match option:
                case 1:
                    value = UserForms.edit_user("username")
                    try:
                        if BaseForms.ask_forms("Do you want to edit your username?") == 'Y':
                            self.controller.user.edit_user(Session.get_user_id(), value)
                            BaseDisplay.show_message(f"Username successfully updated")
                        else:
                            BaseDisplay.show_message("Username updated cancelled.")
                            break
                    except RequiredDataError as e:
                        BaseDisplay.show_error(f"Error: {e}")
                    except ModelsError as e:
                        BaseDisplay.show_error(f"Database Error: Could not update username. {e}")
                    
                    if BaseForms.ask_forms("Do you want to update another user?") == "Y":
                        continue

                case 2:
                    value = UserForms.edit_user("password")
                    try:
                        if BaseForms.ask_forms("Do you want to edit your password?") == 'Y':
                            self.controller.user.edit_user(Session.get_user_id(), value)
                            BaseDisplay.show_message(f"Password successfully updated")
                        else:
                            BaseDisplay.show_message("Password updated cancelled.")
                            break
                    except RequiredDataError as e:
                        BaseDisplay.show_error(f"Error: {e}")
                    except ModelsError as e:
                        BaseDisplay.show_error(f"Database Error: Could not update password. {e}")
                    
                    if BaseForms.ask_forms("Do you want to update another user?") == "Y":
                        continue
                    
                case 3:
                    break
                case _:
                    BaseDisplay.show_message("Invalid option. Please try again.")
                    time.sleep(2.5)