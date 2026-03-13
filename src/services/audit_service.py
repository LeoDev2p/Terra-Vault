from src.core.session import Session
from src.core.setting import MASTER_KEY_LOGS
from src.utils.log_parser import LogParser


class AuditService:
    def __init__(self):
        self.verifiction = True if Session.get_role == "admin" else False

    def obtener_historial(self, usb_key):
        logs = LogParser.parse_all(MASTER_KEY_LOGS / "audit-security.log", usb_key)
        return logs
