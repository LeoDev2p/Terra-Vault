from rich.console import Console

from src.core.exceptions import (
    BussinesError,
    EmailError,
    HashError,
    InvalidPasswordError,
    ModelsError,
    PasswordError,
    RequiredDataError,
    UserExistsError,
    UserNotFoundError,
)
from src.core.session import Session
from src.utils.helpers import ViewHelper
from src.views.cli.admin.admin_dashboard import DashboardAdmin
from src.views.cli.user.user_dashboard import DashboardUser
from src.views.cli.components.auth_menu import AuthMenus
from src.views.cli.components.display import BaseDisplay, DisplayViews
from src.views.cli.forms.user import UserForms
from src.views.cli.forms.base import BaseForms

console = Console()


class AuthViews:
    def __init__(self, controller):
        self.controller = controller
        self.admin = DashboardAdmin(controller)
        self.user = DashboardUser(controller)

    def run(self):
        while True:
            ViewHelper.clear_screen()
            DisplayViews.banner()
            AuthMenus.menu()

            option = BaseForms.option_forms()
            BaseDisplay.show_message("\n")
            match option:
                case 1:
                    email, password = UserForms.login()
                    try:
                        if self.controller.auth.login(email, password):
                            ViewHelper.progress_bar()
                            BaseDisplay.show_message("Login successful!")

                            if (
                                Session.get_role() == "admin"
                                and Session.is_authenticated() is True
                            ):
                                self.admin.run()
                            else:
                                self.user.run()

                        else:
                            BaseDisplay.show_error(
                                "Login failed. Please check your credentials."
                            )
                    except (
                        EmailError,
                        PasswordError,
                        RequiredDataError,
                        UserNotFoundError,
                        InvalidPasswordError,
                        BussinesError,
                        ModelsError,
                    ) as e:
                        BaseDisplay.show_error(str(e))

                        if BaseForms.ask_forms() == "Y":
                            continue
                case 2:
                    data = UserForms.register()
                    try:
                        if self.controller.user.register_user(data):
                            BaseDisplay.show_message("Registration successful!")
                        else:
                            BaseDisplay.show_error(
                                "Registration failed. Please try again."
                            )
                    except (
                        PasswordError,
                        RequiredDataError,
                        UserExistsError,
                        HashError,
                        ModelsError,
                        BussinesError,
                    ) as e:
                        BaseDisplay.show_error(str(e))

                    if BaseForms.ask_forms() == "Y":
                        continue
                case 3:
                    break
                case _:
                    BaseDisplay.show_message("Invalid option. Please try again.")
