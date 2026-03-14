from src.core.session import Session
from src.core.setting import LOGS_PATH
from src.utils.log_parser import LogParser


class AuditService:
    def __init__(self):
        self.verification = True if Session.get_role == "admin" else False

    def log_history(self, type_logs = "") -> list[dict] | list[None]:
        dict_logs = {
            1: "INFO", 
            2: "WARNING", 
            3: "CRITICAL"
        }
        try:
            type_logs = type_logs.strip().upper()
            if type_logs.isdigit():
                type_logs = dict_logs[int(type_logs)]

            if type_logs in dict_logs.values() or type_logs == "":
                logs = LogParser.parse_logs(LOGS_PATH / "audit-security.log", type_logs)
                if logs is None:
                    return []

                return logs
            
            return []
        except FileNotFoundError as e:
            return []
        
