import re
from src.services.crypto_service import CipherManager
from src.utils.helpers import TextHelper

class LogParser:
    @staticmethod
    def parse_logs(path_log: str, data = "") -> list[dict] | list[None]:
        all_logs = []
        try:
            with open(path_log, "r") as logs:
                for row in logs:
                    # ?P<name> instruction to name the group of the regex, in this case asctime, name, levelname and message
                    
                    patron = r"(?P<asctime>.*) - (?P<name>.*) - (?P<levelname>.*) - (?P<message>.*)"
                    match = re.match(patron, row)

                    if match:
                        logs = match.groupdict()

                        if not data or data in logs['asctime'] or logs['levelname'] == data:
                            logs["message"] = CipherManager.decrypted(logs["message"])

                            all_logs.append(logs)
        except FileNotFoundError as e:
            raise e

        return all_logs