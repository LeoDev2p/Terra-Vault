from src.core.setting import LOGS_PATH
from src.utils.log_parser import LogParser
from src.utils.helpers import TextHelper


class AuditService:
    def log_history(self, data = "") -> list[dict] | list:
        dict_logs = {
            1: "INFO", 
            2: "WARNING", 
            3: "CRITICAL"
        }
        try:
            data = data.strip().upper()
            if data.isdigit():
                try:
                    data = dict_logs[int(data)]
                except KeyError as e:
                    raise e

            date = TextHelper.normalized_date(data)
            if date:
                data = date
            
            # si es log o vacio
            if data in dict_logs.values() or date or data == "":
                logs = LogParser.parse_logs(LOGS_PATH / "audit-security.log", data)
                if logs is None:
                    return []

                return logs
            
            return []
        except FileNotFoundError as e:
            raise e