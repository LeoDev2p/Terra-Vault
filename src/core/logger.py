import logging
from functools import wraps

from src.core.setting import LOGS_PATH
from src.core.exceptions import DatabaseLockedError, DatabaseSystemError, ModelsError, EncryptionSystemError


def get_logger(type_log, name):
    logger_unique_name = f"{type_log}_{name}"
    logger = logging.getLogger(logger_unique_name)

    if not logger.handlers:
        logger.setLevel(logging.INFO)

        formatter = logging.Formatter(
            fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        file_handler = logging.FileHandler(
            filename=LOGS_PATH / f"{type_log}.log", encoding="utf-8"
        )
        file_handler.setFormatter(formatter)

        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(stream_handler)

        logger.propagate = False

    return logger


log_audit_security = get_logger("audit-security", "System")
log_error = get_logger("error", "System")


def auditar(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        from src.core.session import Session
        from src.services.crypto_service import CipherManager

        user_id = Session.get_user_id() or "Anónimo"
        accion = func.__name__

        try:
            resultado = func(*args, **kwargs)

            msg_exito = f"ID:{user_id} | Action:{accion} | STATUS:OK"
            try:
                log_audit_security.info(CipherManager.encrypted(msg_exito))
            except EncryptionSystemError as e:
                log_error.error(f"Encryption error: {str(e)}")

            return resultado

        except (DatabaseLockedError, DatabaseSystemError) as e:
            log_error.error(f"Failure in {accion} (User {user_id}): {str(e)}")
            raise ModelsError(
                    "Technical error in the data server. Contact support."
                )
        except Exception as e:
            mensaje_error_real = str(e)  

            try:
                msg_audit = f"ID:{user_id} | Action:{accion} | ERROR_CAPTURED: {mensaje_error_real}"
                log_audit_security.error(CipherManager.encrypted(msg_audit))
            except EncryptionSystemError as e:
                log_error.error(f"Encryption error: {str(e)}")

            raise e

    return wrapper
