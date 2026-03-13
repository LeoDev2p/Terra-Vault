import logging
from functools import wraps

from src.core.setting import LOGS_PATH


def get_logger(type_log, name):
    logger_unique_name = f"{type_log}_{name}"
    logger = logging.getLogger(logger_unique_name)

    if not logger.handlers:
        logger.setLevel(logging.INFO)

        formatter = logging.Formatter(
            fmt="%(asctime)s - %(module)s.%(name)s - %(levelname)s - %(message)s",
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

            # SI NO HAY ERROR: Guardamos el éxito (Cifrado)
            msg_exito = f"ID:{user_id} | Acción:{accion} | STATUS:OK"
            log_audit_security.info(CipherManager.encrypted(msg_exito))
            return resultado

        except Exception as e:
            # SI HAY ERROR: ¡AQUÍ CAPTURAMOS EL MENSAJE REAL!
            mensaje_error_real = str(e)  

            # Lo ciframos para el de AUDITORÍA (Nadie lo lee sin la llave)
            msg_audit = f"ID:{user_id} | Acción:{accion} | ERROR_CAPTURADO: {mensaje_error_real}"
            log_audit_security.error(CipherManager.encrypted(msg_audit))

            # Lo guardamos plano para el de ERRORES (Para que tú lo veas rápido)
            log_error.error(f"Fallo en {accion} (User {user_id}): {mensaje_error_real}")

            # Re-lanzamos el error para que la vista lo reciba
            raise e

    return wrapper
