import base64

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

from src.core.exceptions import DecryptInvalidTokenError
from src.core.session import Session
from src.core.setting import SALT_FERNET


class CipherManager:
    @staticmethod
    def _derive_key(password: str) -> bytes:
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=base64.b64decode(SALT_FERNET),
            iterations=600000,
        )

        key = kdf.derive(password.encode("utf-8"))

        return base64.urlsafe_b64encode(key)

    @staticmethod
    def encrypted(data: str, password: str = Session.get_password()) -> str:
        try:
            key = CipherManager._derive_key(password)
            f = Fernet(key)

            if isinstance(data, int):
                data = str(data)

            return f.encrypt(data.encode("utf-8")).decode("utf-8")
        except TypeError as e:
            raise e

    @staticmethod
    def decrypted(data: bytes | str, password: str = Session.get_password()):
        try:
            key = CipherManager._derive_key(password)
            f = Fernet(key)

            decrypted = f.decrypt(data).decode("utf-8")
            return int(decrypted) if decrypted.isdigit() else decrypted
        except (InvalidToken, TypeError) as e:
            raise DecryptInvalidTokenError(str(e))
