from argon2.exceptions import (
    HashingError,
    InvalidHashError,
    VerificationError,
    VerifyMismatchError,
)

from core.exceptions import (
    CreateHashError,
    DatabaseLockedError,
    DatabaseSystemError,
    HashError,
    HashInvalidError,
    InvalidPasswordError,
    ModelsError,
    ProjectsError,
    UserExistsError,
    UserNotFoundError,
    VerifyMatchHashError,
)
from core.logger import get_logger
from core.session import Session
from core.setting import PH
from utils.helpers import normalize


class HashService:

    def hash_password(self, password: str | bytes) -> bytes:
        try:
            return PH.hash(password).decode("utf-8")
        except HashingError:
            raise CreateHashError("Error creating password hash.")

    def verify_password(self, hash: str | bytes, password: str | bytes) -> bool:
        try:
            return PH.verify(hash, password)
        except InvalidHashError:
            raise HashInvalidError("The provided hash is invalid.")
        except VerifyMismatchError:
            raise VerifyMatchHashError("The provided password does not match the hash.")
        except VerificationError:
            raise HashError("An error occurred during password verification.")


class AuthService:
    def __init__(self, model, hash):
        self.model = model
        self.hash = hash
        self.log_audit_security = get_logger("audit-security", self.__class__.__name__)
        self.log_error = get_logger("error", self.__class__.__name__)

    def login(self, email: str, password: str) -> bool:
        email = normalize(email)
        try:
            try:
                try:
                    user = self.model.exists_user(email)
                except DatabaseSystemError as e:
                    self.log_error.error(str(e))
                    raise ModelsError(
                        "Technical error in the data server. Contact support."
                    )

                if not user:
                    raise UserNotFoundError("No user found with this email.")

                user_id, username, _, password_hash, role, _, failed_attemps, _ = user

                if not self.hash.verify_password(password_hash, password):
                    if failed_attemps < 3:
                        self.model.update(
                            user[0], {"failed_attemps": failed_attemps + 1}
                        )
                        raise InvalidPasswordError(
                            f"Incorrect password, intento {failed_attemps + 1}."
                        )
                    raise ProjectsError("Terra-Vaul blocked")

                Session.start(user_id, username, role)

                self.model.update(Session.get_user_id(), {"status": 1})
            except (DatabaseLockedError, DatabaseSystemError) as e:
                self.log_error.error(str(e))
                raise ModelsError(
                    "Technical error in the data server. Contact support."
                )
        except (HashInvalidError, VerifyMatchHashError, HashError) as e:
            self.log_audit_security.warning(str(e))
            raise e

        else:
            self.log_audit_security.info(f"Usuario {user_id} logueado on exito")

        return True

    def register(self, params: dict) -> bool:
        try:
            password = self.hash.hash_password(params.pop("password"))
            normalize_params = normalize(params)
            try:
                user = self.model.exists_user(normalize_params["email"])
                if user:
                    raise UserExistsError("A user with this email already exists.")

                new_params = list(normalize_params.values())
                new_params.insert(2, password)

                self.model.insert(new_params)
            except (DatabaseLockedError, DatabaseSystemError) as e:
                self.log_error.error(str(e))
                raise ModelsError(
                    "Technical error in the data server. Contact support."
                )
        except CreateHashError as e:
            self.log_audit_security(str(e))
            raise e

        else:
            self.log_audit_security.info(f"Register user {user[0]} successfully")
            return True

    def logout(self):
        try:
            self.model.update(Session.get_user_id(), {"status": 0})
        except (DatabaseLockedError, DatabaseSystemError) as e:
            self.log_error.error(str(e))
            raise ModelsError("Technical error in the data server. Contact support.")

        self.log_audit_security.info(f"User {Session.get_user_id()} logged out.")
        Session.end()
