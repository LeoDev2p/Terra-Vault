class BundleController:
    def __init__(self, auth, audit, terra):
        self.auth = auth
        self.audit = audit
        self.terra = terra