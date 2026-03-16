
import re
from functools import wraps
from typing import Any

from src.core.exceptions import EmailError, PasswordError


def validation_email(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        data = args[1] if len(args) > 1 else kwargs.get("email") or kwargs.get("params")

        if isinstance(data, dict):
            email = data.get("email")
        else:
            email = data
            
        patron = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        if not email:
            raise EmailError("Email is required")

        if not re.match(patron, email):
            raise EmailError(f"invalid email: {email}")

        return func(*args, **kwargs)

    return wrapper


def validation_password(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if isinstance(args[1], dict):
            password = args[1].get("password")
        else:
            password = args[2]
        
        patron = (
            r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*/#?&])[A-Za-z\d@$!%*/#?&]{8,}$"
        )
        if not password:
            raise PasswordError("Password is required")

        if not re.match(patron, password):
            raise PasswordError(f"invalid password: {password}")

        return func(*args, **kwargs)

    return wrapper


def validation_data_empty(data: Any) -> Any:
    if data is None:
        return False

    if isinstance(data, (int, float)):
        return True

    if isinstance(data, str):
        return bool(data.strip())

    if isinstance(data, (list, tuple, set, dict)):
        if not data:
            return False

        return all(validation_data_empty(item) for item in data)

    return bool(data)
