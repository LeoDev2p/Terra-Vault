from datetime import datetime, timedelta

from argon2.exceptions import (
    HashingError,
    InvalidHashError,
    VerificationError,
    VerifyMismatchError,
)

from src.core.exceptions import (
    CreateHashError,
    DatabaseLockedError,
    DatabaseSystemError,
    EncryptionSystemError,
    HashError,
    HashInvalidError,
    InvalidPasswordError,
    ModelsError,
    UserBlockedError,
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
        now = datetime.now()

        try:
            # Buscamos al usuario
            user = self.model.exists_user(email)
            if not user:
                raise UserNotFoundError("No user found with this email.")

            (
                user_id,
                username,
                _,
                password_hash,
                role,
                _,
                failed_attempts,
                last_failed_attempt,
                _,
            ) = user

            # Verificamos el bloqueo
            if failed_attempts >= 3 and last_failed_attempt:
                if isinstance(last_failed_attempt, str):
                    print(f"[DEUBG] veriificacion {last_failed_attempt}")
                    last_failed_attempt = datetime.strptime(
                        last_failed_attempt, "%Y-%m-%d %H:%M:%S"
                    )

                unlock_time = last_failed_attempt + timedelta(minutes=10)

                if now < unlock_time:
                    diff = unlock_time - now
                    minutes = int(diff.total_seconds() // 60)
                    msg_err = f"Account blocked. Please try again in {minutes} minutes."
                    self.log_error.warning(f"Blocked user {user_id} tried to login.")
                    raise UserBlockedError(msg_err)
                else:
                    # El tiempo ya pasó, reseteamos para permitir el intento actual
                    try:
                        self.model.update(user_id, failed_attempts=0)
                        failed_attempts = 0
                    except (DatabaseLockedError, DatabaseSystemError) as e:
                        self.log_error.error(f"Error resetting attempts: {str(e)}")

            # Verificamos conraseña
            try:
                if self.hash.verify_password(password_hash, password):
                    Session.start(user_id, username, password, role)

                    try:
                        # Resetear status e intentos
                        self.model.update(
                            user_id,
                            status=1,
                            failed_attempts=0,
                            last_failed_attempt=None,
                        )

                        # Log Auditoría Cifrado
                        msg = CipherManager.encrypted(
                            f"User {user_id} successfully logged in"
                        )
                        self.log_audit_security.info(msg)
                    except (DatabaseLockedError, DatabaseSystemError) as e:
                        self.log_error.error(f"DB Update error on success: {str(e)}")
                    except EncryptionSystemError as e:
                        self.log_error.error(f"Encryption error: {str(e)}")

                    return True

            except (HashInvalidError, VerifyMatchHashError, HashError) as e:
                # LOGIN FALLIDO (Contraseña incorrecta)
                new_attempts = failed_attempts + 1

                try:
                    # Actualizar intentos y hora del último fallo
                    self.model.update(
                        user_id,
                        failed_attempts=new_attempts,
                        last_failed_attempt=now.strftime("%Y-%m-%d %H:%M:%S"),
                    )

                    # Log Auditoría del Fallo (Cifrado del error amigable)
                    msg_log = CipherManager.encrypted(
                        f"Failed login attempt {new_attempts} for user {user_id}"
                    )
                    self.log_audit_security.warning(msg_log)
                except (DatabaseLockedError, DatabaseSystemError) as db_e:
                    self.log_error.error(
                        f"Critical DB error updating attempts: {str(db_e)}"
                    )
                except EncryptionSystemError as enc_e:
                    self.log_error.error(f"Encryption error: {str(enc_e)}")

                if new_attempts >= 3:
                    raise UserBlockedError(
                        "Account blocked for 10 minutes due to multiple failed attempts."
                    )

                raise InvalidPasswordError(
                    f"Incorrect password. Attempt {new_attempts}/3."
                )

        except (DatabaseLockedError, DatabaseSystemError) as e:
            self.log_error.error(f"General Database Error: {str(e)}")
            raise ModelsError("Technical error in the data server. Contact support.")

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
                msg = CipherManager.encrypted(str(e))
                self.log_audit_security.warning(msg)
                raise e
            except EncryptionSystemError as decrypt_error:
                self.log_error.error(f"Encryption error: {str(decrypt_error)}")

        else:
            try:
                msg = CipherManager.encrypted("Register user successfully")
                self.log_audit_security.info(msg)
                return True
            except EncryptionSystemError as e:
                self.log_error.error(f"Encryption error: {str(e)}")

    def logout(self):
        try:
            self.model.update(Session.get_user_id(), {"status": 0})

            try:
                msg = CipherManager.encrypted(
                    f"User {Session.get_user_id()} logged out."
                )
                self.log_audit_security.info(msg)
            except EncryptionSystemError as e:
                self.log_error.error(f"Encryption error: {str(e)}")

            Session.end()

        except (DatabaseLockedError, DatabaseSystemError) as e:
            self.log_error.error(str(e))
            raise ModelsError("Technical error in the data server. Contact support.")
