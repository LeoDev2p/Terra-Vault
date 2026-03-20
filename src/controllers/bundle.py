class BundleController:
    def __init__(self, auth, user, audit, terra):
        self.auth = auth
        self.user = user
        self.audit = audit
        self.terra = terra