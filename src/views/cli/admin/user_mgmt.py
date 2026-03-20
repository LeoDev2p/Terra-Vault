
from src.utils.helpers import ViewHelper
from src.views.cli.components.admin_menu import MenuAdminViews
from src.views.cli.components.display import BaseDisplay, DisplayViews
from src.views.cli.forms.base import BaseForms
from src.views.cli.forms.user import UserForms
from src.core.exceptions import RequiredDataError, ModelsError
import time


class UserManagement:
    def __init__(self, controller):
        self.controller = controller

    def run(self):
        while True:
            ViewHelper.clear_screen()
            DisplayViews.banner()
            MenuAdminViews.menu_user_mgmt()

            option = BaseForms.option_forms()
            BaseDisplay.show_message("\n")

            match option:
                case 1:
                    while True:
                        data = UserForms.register()
                        try:
                            if BaseForms.ask_forms("Do you want to register this user?") == "Y":
                                self.controller.user.register_user(data)
                                BaseDisplay.show_message("User registered successfully!")
                            else:
                                BaseDisplay.show_message("User registration cancelled.")
                        except (RequiredDataError, ModelsError) as e:
                            BaseDisplay.show_message(f"Error registering user: {e}")
                        
                        if BaseForms.ask_forms("Do you want to register another user?") != "Y":
                            break
                case 2:
                    self.edit_user()
                case 3:
                    try:
                        users = self.controller.user.get_all_users()
                        DisplayViews.show_table(users)
                    except ModelsError as e:
                        BaseDisplay.show_message(f"Error fetching users: {e}")
                    
                    if BaseForms.ask_forms("Do you want to continue?") == "Y":
                        continue
                case 4:
                    try:
                        search_user = BaseForms.search_forms("Search username")
                        results = self.controller.user.search_users(search_user)
                        DisplayViews.show_table(results)

                        id_user = BaseForms.id_forms()
                        try:
                            if BaseForms.ask_forms("Do you want to delete this user?") == "Y":
                                self.controller.user.delete_user(id_user)
                                BaseDisplay.show_message("User deleted successfully!")
                            else:
                                BaseDisplay.show_message("User deletion cancelled.")
                        except ModelsError as e:
                            BaseDisplay.show_message(f"Error deleting user: {e}")
                    except RequiredDataError as e:
                        BaseDisplay.show_message(f"Error: {e}")
                    except ModelsError as e:
                        BaseDisplay.show_message(f"Error searching users: {e}")
                    
                    if BaseForms.ask_forms("Do you want to update another user?") == "Y":
                        continue
                case 5:
                    break
                case _:
                    BaseDisplay.show_message("Invalid option. Please try again.")
                    time.sleep(2.5)
    

    def edit_user(self):
        while True:
            ViewHelper.clear_screen()
            DisplayViews.banner()
            MenuAdminViews.menu_edit_user()

            option = BaseForms.option_forms()
            BaseDisplay.show_message("\n")

            match option:
                case 1:
                    self.edit(type_edit="username")
                case 2:
                    self.edit(type_edit="email")
                case 3:
                    self.edit(type_edit="password")
                case 4:
                    self.edit(type_edit="role")
                case 5:
                    break
                case _:
                    BaseDisplay.show_message("Invalid option. Please try again.")
                    time.sleep(2.5)

    def edit(self, type_edit=""):
        while True:
            try:
                search_user = BaseForms.search_forms(f"Search user")
                results = self.controller.user.search_users(search_user)
                DisplayViews.show_table(results)

                id_user = BaseForms.id_forms()
                value = UserForms.edit_user(f"{type_edit}")
                try:
                    if BaseForms.ask_forms(f"Do you want to edit your {type_edit}?") == 'Y':
                        self.controller.user.edit_user(id_user, value)
                        BaseDisplay.show_message(f"{type_edit} successfully updated")
                    else:
                        BaseDisplay.show_message(f"{type_edit} updated cancelled.")
                        break
                except RequiredDataError as e:
                    BaseDisplay.show_error(f"Error: {e}")
                except ModelsError as e:
                    BaseDisplay.show_error(f"Database Error: Could not update {type_edit}. {e}")
            except ModelsError as e:
                BaseDisplay.show_error(f"Error searching users: {e}")
                        
            if BaseForms.ask_forms("Do you want to update another user?") != "Y":
                 break