from src.utils.helpers import TextHelper
from src.core.exceptions import UserExistsError, DatabaseLockedError, DatabaseSystemError, CreateHashError
from src.core.logger import auditar

class UserService:
    def __init__(self, models, hash):
        self.models = models
        self.hash = hash
    
    @auditar
    def fetch_all_users(self) -> list[dict]:
        result = self.models.all_users()
        return [
            {
                "id": row[0],
                "username": row[1],
                "email": row[2],
                "role": row[3],
                "status": row[4],
                "created": row[5]
            } for row in result
        ]
    
    @auditar
    def search_user_by_name(self, keyword: str) -> list[dict]:
        normalized_keyword = TextHelper.normalize(keyword)
        result = self.models.search_users(normalized_keyword)
        if not result:
            return[]
        
        return [
            {
                "id": row[0],
                "username": row[1],
                "email": row[2],
                "role": row[3],
                "status": row[4],
                "created": row[5]
            } for row in result
        ]

    @auditar
    def create_user(self, params: dict) -> bool:
        """username, email, passsword"""
        try:
            password = params.pop("password")
            password_hash = self.hash.hash_password(password)
            normalize_params = TextHelper.normalize(params)
            try:
                user = self.models.exists_user(normalize_params["email"])
                if user:
                    raise UserExistsError("A user with this email already exists.")

                role = "admin" if not self.models.all_users() else "user"

                new_params = list(normalize_params.values())
                new_params.insert(2, password_hash)
                new_params.append(role)

                self.models.insert(new_params)
                return True
            except (DatabaseLockedError, DatabaseSystemError) as e:
                raise e
        except CreateHashError as e:
            raise e
    
    @auditar
    def modify_user(self, id_user: int, params: dict):
        if params.get('password', False):
            password_hash = self.hash.hash_password(params.get("password", 0))
            params['password'] = password_hash
        
        self.models.update(id_user, **params)
    
    @auditar
    def delete_user(self, id_user: int):
        self.models.delete(id_user)