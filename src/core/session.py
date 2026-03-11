class Session:
    _data = {
        "user_id": None, 
        "username": None, 
        "password": None,
        "role": None, 
        "is_authenticated": False
    }

    @classmethod
    def start(cls, user_id, username, password, role):
        cls._data["user_id"] = user_id
        cls._data["username"] = username
        cls._data['password'] = password
        cls._data["role"] = role
        cls._data["is_authenticated"] = True

    @classmethod
    def end(cls):
        cls._data["user_id"] = None
        cls._data["username"] = None
        cls._data["password"] = None
        cls._data["role"] = None
        cls._data["is_authenticated"] = False

    @classmethod
    def get_user_id(cls):
        return cls._data["user_id"]

    @classmethod
    def get_username(cls):
        return cls._data["username"]
    
    @classmethod
    def get_password(cls):
        return cls._data["password"]

    @classmethod
    def get_role(cls):
        return cls._data["role"]

    @classmethod
    def is_authenticated(cls):
        return cls._data["is_authenticated"]
