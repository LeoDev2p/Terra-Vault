from src.core.exceptions import (
    BussinesError,
    DecryptInvalidTokenError,
    RequiredDataError,
)
from src.utils.validators import (
    validation_data_empty,
    validation_email,
    validation_password,
)


class AuthController:
    def __init__(self, service):
        self.service = service

    @validation_email
    @validation_password
    def login(self, email: str, password: str) -> bool:
        if not validation_data_empty((email, password)):
            raise RequiredDataError("Se requiren todos los datos")

        try:
            return self.service.login(email, password)
        except DecryptInvalidTokenError as e:
            raise BussinesError(
                "An error occurred during the login process. Contact support."
            )

    @validation_email
    @validation_password
    def register(self, params: dict) -> bool:
        # username, email, passsword, role, status = params
        if not validation_data_empty(params.values()):
            raise RequiredDataError("Se require todos los datos")

        try:
            return self.service.register(params)
        except DecryptInvalidTokenError as e:
            raise BussinesError(
                "An error occurred during the registration process. Contact support."
            )

    def logout(self):
        self.service.logout()
