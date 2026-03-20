from src.utils.validators import validation_data_empty
from src.core.exceptions import RequiredDataError
from src.utils.validators import (
    validation_data_empty,
    validation_email,
    validation_password,
)

class UserController:
    def __init__(self, service):
        self.service = service

    def get_all_users(self) -> list[dict]:
        return self.service.fetch_all_users()

    def search_users(self, keyword: str) -> list[dict]:
        if not keyword:
            raise RequiredDataError("Search keyword is required")
        
        return self.service.search_user_by_name(keyword)

    @validation_email
    @validation_password
    def register_user(self, params: dict) -> bool:
        if not validation_data_empty(params):
            raise RequiredDataError ("No data is available to register")
        
        return self.service.create_user(params)

    def edit_user(self, id_user: int, params: dict):
        if not id_user:
            raise RequiredDataError("User ID is required")

        if not validation_data_empty(params):
            raise RequiredDataError("No data is available to update")
        
        self.service.modify_user(id_user, params)
    
    def delete_user(self, id_user: int):
        if not id_user:
            raise RequiredDataError("User ID is required")
        
        self.service.delete_user(id_user)