from argon2.exceptions import (
    HashingError,
    InvalidHashError,
    VerifyMismatchError,
)

from src.core.exception import CreateHashError, HashInvalidError, VerificationError, VerifyMatchHashError
from src.core.setting import PH


def hash_password(password: str | bytes) -> bytes:
    try:
        return PH.hash(password).decode("utf-8")
    except HashingError:
        raise CreateHashError("Error creating password hash.")


def verify_password(hash: str | bytes, password: str | bytes) -> bool:
    try:
        return PH.verify(hash, password)
    except InvalidHashError:
        raise HashInvalidError("The provided hash is invalid.")
    except VerifyMismatchError:
        raise VerifyMatchHashError("The provided password does not match the hash.")
    except VerificationError:
        raise Exception("An error occurred during password verification.")
