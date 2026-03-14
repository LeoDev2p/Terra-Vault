class AuditController:
    def __init__(self, service):
        self.service = service
    
    def get_log_history(self, type_logs = "") -> list[dict] | list[None]:
        return self.service.log_history(type_logs)