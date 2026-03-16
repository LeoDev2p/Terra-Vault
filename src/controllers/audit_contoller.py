class AuditController:
    def __init__(self, service):
        self.service = service
    
    def get_log_history(self, data = "") -> list[dict] | list:
        return self.service.log_history(data)