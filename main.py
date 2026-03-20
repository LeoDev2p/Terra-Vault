from src.controllers.auth_controller import AuthController
from src.core.exceptions import ProjectsError
from src.models.user_model import UserModels
from src.services.auth_service import AuthService, HashService
from src.views.cli.auth.auth_view import AuthViews
from src.services.audit_service import AuditService
from src.controllers.audit_contoller import AuditController
from src.controllers.bundle import BundleController
from src.controllers.terra_controller import TerraController
from src.models.dataset_models import DatasetsModels
from src.services.terra_service import TerraService
from src.services.user_service import UserService
from src.controllers.user_controller import UserController
from src.services.bundle import BundleService

class Main:
    def __init__(self, view):
        self.view = view

    def run(self):
        self.view.run()


if __name__ == "__main__":
    # models
    user_model = UserModels()
    datasets_models = DatasetsModels()

    # services
    service = BundleService(
        auth=AuthService(model=user_model, hash=HashService()),
        user=UserService(models=user_model, hash=HashService()),
        audit=AuditService(),
        terra=TerraService(models=datasets_models)
    )

    # controllers
    controller = BundleController(
        auth=AuthController(service.auth), 
        user=UserController(service.user),
        audit=AuditController(service.audit),
        terra=TerraController(service.terra)
    )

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
