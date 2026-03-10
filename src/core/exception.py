# Error a nivel de proyecto

class ProjectsError(Exception):
    pass

#  ---------- Error a nivel de models -------------

class ModelsError(ProjectsError):
    pass

class DataIntegrityError(ModelsError):
    pass

class UniqueError(DataIntegrityError):
    pass

class NotnullError(DataIntegrityError):
    pass

class ForeingKeyError(DataIntegrityError):
    pass

class CheckError(DataIntegrityError):
    pass

class DatabaseSystemError(ModelsError):
    pass

class DatabaseLockedError(DatabaseSystemError):
    pass


# ----------- Error a nivel de negocio ----------------
class BussinesError(ProjectsError):
    pass

# -- datos existentes

class DataAlreadyExistsError(BussinesError):
    pass

class UserExistsError(DataAlreadyExistsError):
    pass

# -- datos no econtrados

class DataNotFoundError(BussinesError):
    pass

class UserNotFoundError(DataNotFoundError):
    pass

# Autenticacion fallida
class AuthError(BussinesError):
    pass

class InvalidPasswordError(AuthError):
    pass

class InvalidEmailError(AuthError):
    pass

class CreateHashError(AuthError):
    pass

class HashInvalidError(AuthError):
    pass

class VerifyMatchHashError(AuthError):
    pass
