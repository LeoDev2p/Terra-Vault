from src.core.exception import (
    DatabaseLockedError,
    DatabaseSystemError,
    InvalidPasswordError,
    ModelsError,
    UserExistsError,
    UserNotFoundError,
)
from src.core.logger import get_logger
from src.core.session import Session
from src.utils.helpers import normalize


class AuthService:
    def __init__(self, model):
        self.model = model
        self.log_audit_security = get_logger("audit-security", self.__class__.__name__)
        self.log_error = get_logger("error", self.__class__.__name__)

    def register(self, params: dict):
        params = normalize(params)
        try:
            if self.model.exists_user(params["email"]):
                raise UserExistsError("A user with this email already exists.")

            self.model.insert(params.values())
        except (DatabaseLockedError, DatabaseSystemError) as e:
            self.log_error.error(str(e))
            raise ModelsError("Technical error in the data server. Contact support.")

    def login(self, email: str, password: str) -> bool:
        email, password = normalize((email, password))
        try:
            user = self.model.exists_user(email)
        except DatabaseSystemError as e:
            self.log_error.error(str(e))
            raise ModelsError("Technical error in the data server. Contact support.")

        if not user:
            raise UserNotFoundError("No user found with this email.")

        if user[3] != password:
            raise InvalidPasswordError("Incorrect password.")

        return True

    def logout(self):
        try:
            self.model.update(Session.get_user_id(), {"status": 0})
        except DatabaseSystemError as e:
            self.log_error.error(str(e))
            raise ModelsError("Technical error in the data server. Contact support.")

        Session.end()
        self.log_audit_security.info("User logged out.")
