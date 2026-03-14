from src.controllers.auth_controller import AuthController
from src.core.exceptions import ProjectsError
from src.models.user_model import UserModels
from src.services.auth_service import AuthService, HashService
from src.views.cli.auth.auth_view import AuthViews
from src.services.audit_service import AuditService
from src.controllers.audit_contoller import AuditController
from src.controllers.bundle import BundleController

class Main:
    def __init__(self, view):
        self.view = view

    def run(self):
        self.view.run()


if __name__ == "__main__":
    # models
    user_model = UserModels()

    # services
    hash_service = HashService()
    auth_service = AuthService(model=user_model, hash=hash_service)
    audit_service = AuditService()

    # controllers
    controller = BundleController(auth=AuthController(auth_service), audit=AuditController(audit_service))

    # views
    auth_view = AuthViews(controller)

    # run app
    try:
        app = Main(auth_view)
        app.run()
    except ProjectsError as e:
        print(str(e))
    except KeyboardInterrupt:
        print("\nBye!")
