import base64

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

from src.core.exceptions import DecryptionSystemError, EncryptionSystemError
from src.core.setting import MASTER_KEY_LOGS


class CipherManager:
    @staticmethod
    def _derive_key(password: str) -> bytes:
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=base64.b64decode(MASTER_KEY_LOGS),
            iterations=600000,
        )

        key = kdf.derive(password.encode("utf-8"))

        return base64.urlsafe_b64encode(key)

    @staticmethod
    def encrypted(data: str) -> str:
        try:
            # key = CipherManager._derive_key(password)
            f = Fernet(MASTER_KEY_LOGS)

            if isinstance(data, int):
                data = str(data)

            return f.encrypt(data.encode("utf-8")).decode("utf-8")
        except TypeError as e:
            raise EncryptionSystemError(str(e))

    @staticmethod
    def decrypted(data: bytes | str) -> str:
        try:
            # key = CipherManager._derive_key(password)
            f = Fernet(MASTER_KEY_LOGS)

            decrypted = f.decrypt(data).decode("utf-8")
            return int(decrypted) if decrypted.isdigit() else decrypted
        except (InvalidToken, TypeError) as e:
            raise DecryptionSystemError(str(e))
