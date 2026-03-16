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

class NoDatasetsFoundError(DataNotFoundError):
    pass

# Autenticacion fallas
class AuthError(BussinesError):
    pass

class InvalidPasswordError(AuthError):
    pass

class InvalidEmailError(AuthError):
    pass

class HashError(AuthError):
    pass

class CreateHashError(HashError):
    pass

class HashInvalidError(HashError):
    pass

class VerifyMatchHashError(HashError):
    pass

class EmailError(AuthError):
    pass

class PasswordError(AuthError):
    pass

# Datos requeridos

class RequiredDataError(BussinesError):
    pass

# Error de seguridad
class SecuritySystemError(BussinesError):
    pass

class DecryptionSystemError(SecuritySystemError):
    pass

class EncryptionSystemError(SecuritySystemError):
    pass

# Erro de cifrado de logging
class InternalLoggingError(BussinesError):
    pass

# Cuenta bloqueada
class UserBlockedError(BussinesError):
    pass