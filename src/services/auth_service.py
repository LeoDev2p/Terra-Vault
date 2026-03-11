from argon2.exceptions import (
    HashingError,
    InvalidHashError,
    VerificationError,
    VerifyMismatchError,
)

from src.core.exceptions import (
    BussinesError,
    CreateHashError,
    DatabaseLockedError,
    DatabaseSystemError,
    DecryptInvalidTokenError,
    HashError,
    HashInvalidError,
    InvalidPasswordError,
    ModelsError,
    SecuritySystemError,
    UserExistsError,
    UserNotFoundError,
    VerifyMatchHashError,
)
from src.core.logger import get_logger
from src.core.session import Session
from src.core.setting import PH
from src.services.crypto_service import CipherManager
from src.utils.helpers import TextHelper


class HashService:

    def hash_password(self, password: str | bytes) -> bytes:
        try:
            password_hash = PH.hash(password)
            return password_hash.encode("utf-8")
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
        email = TextHelper.normalize(email)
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
                        self.model.update(user[0], failed_attemps=(failed_attemps + 1))
                        raise InvalidPasswordError(
                            f"Incorrect password, intento {failed_attemps + 1}."
                        )
                    raise BussinesError("Terra-Vaul blocked")

                Session.start(user_id, username, password, role)

                self.model.update(Session.get_user_id(), status=1)
            except (DatabaseLockedError, DatabaseSystemError) as e:
                self.log_error.error(str(e))
                raise ModelsError(
                    "Technical error in the data server. Contact support."
                )
        except (HashInvalidError, VerifyMatchHashError, HashError) as e:
            try:
                msg = CipherManager.encrypted(str(e))
                self.log_audit_security.warning(msg)
                raise e 
            except DecryptInvalidTokenError as decrypt_error:
                self.log_error.error(f"Encryption error: {str(decrypt_error)}")

                raise SecuritySystemError("Error crítico de seguridad en auditoría.")

        else:
            try:
                msg = CipherManager.encrypted(
                    f"Usuario {user_id} logueado con éxito", password
                )
                self.log_audit_security.info(msg)
            except DecryptInvalidTokenError as e:
                self.log_error.error(f"Encryption error: {str(e)}")
                raise SecuritySystemError("No se pudo asegurar la sesión. Contacte soporte.")

        return True

    def register(self, params: dict) -> bool:
        """username, email, passsword"""
        try:
            password = params.pop("password")
            password_hash = self.hash.hash_password(password)
            normalize_params = TextHelper.normalize(params)
            try:
                user = self.model.exists_user(normalize_params["email"])
                if user:
                    raise UserExistsError("A user with this email already exists.")

                role = "admin" if not self.model.all_users() else "user"

                new_params = list(normalize_params.values())
                new_params.insert(2, password_hash)
                new_params.append(role)

                self.model.insert(new_params)
            except (DatabaseLockedError, DatabaseSystemError) as e:
                self.log_error.error(str(e))
                raise ModelsError(
                    "Technical error in the data server. Contact support."
                )
        except CreateHashError as e:
            try:
                msg = CipherManager.encrypted(str(e), password)
                self.log_audit_security(msg)
                raise e
            except DecryptInvalidTokenError as decrypt_error:
                self.log_error.error(f"Encryption error: {str(decrypt_error)}")
                raise SecuritySystemError("Critical security error in audit.")

        else:
            try:
                msg = CipherManager.encrypted("Register user successfully", password)
                self.log_audit_security.info(msg)
                return True
            except DecryptInvalidTokenError as e:
                self.log_error.error(f"Encryption error: {str(e)}")
                raise SecuritySystemError("Critical security error in audit.")

    def logout(self):
        try:
            self.model.update(Session.get_user_id(), {"status": 0})

            try:
                msg = CipherManager.encrypted(f"User {Session.get_user_id()} logged out.")
                self.log_audit_security.info(msg)
                
                Session.end()
            except DecryptInvalidTokenError as e:
                self.log_error.error(f"Encryption error: {str(e)}")
                raise SecuritySystemError("Critical security error in audit.")
        except (DatabaseLockedError, DatabaseSystemError) as e:
            self.log_error.error(str(e))
            raise ModelsError("Technical error in the data server. Contact support.")
