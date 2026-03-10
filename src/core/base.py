import sqlite3

from core.setting import DB_PATH
from src.core.exceptions import (
    CheckError,
    DatabaseLockedError,
    DatabaseSystemError,
    DataIntegrityError,
    ForeingKeyError,
    NotnullError,
    ProjectsError,
    UniqueError,
)


class BaseModels:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path

        # Creamos las talas al iniciar la aplicacion
        from src.models.create_tables import CreateTable

        if isinstance(self, CreateTable):
            CreateTable().users()
            CreateTable().datasets()
            CreateTable().history()

    def _execute_query(
        self, query, params=(), is_select=False, single=False, is_many=False
    ):
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()

                if is_many:
                    cursor.executemany(query, params)
                else:
                    cursor.execute(query, params)

                if is_select:
                    return cursor.fetchone() if single else cursor.fetchall()

                conn.commit()
        except sqlite3.Error as e:
            self.handle_sqlite_error(e)

    def handle_sqlite_error(self, e):
        msg = str(e).lower()

        # -- insert, update
        if isinstance(e, sqlite3.IntegrityError):
            if "unique" in msg:
                raise UniqueError("This record already exists.")
            if "not null" in msg:
                raise NotnullError("There are required fields that are empty.")
            if "foreign key" in msg:
                raise ForeingKeyError("The related resource does not exist.")
            if "check" in msg:
                raise CheckError("The data does not comply with the validation rules.")

            raise DataIntegrityError(f"integrity error: {msg}")

        # -- insert select, delete, update
        if isinstance(
            e,
            (sqlite3.OperationalError, sqlite3.ProgrammingError, sqlite3.DatabaseError),
        ):
            if "database is locked" in msg:
                # insert, delete, update
                raise DatabaseLockedError(msg)
                # raise DatabaseLockedError("The file is busy, try again in a moment.")

            # Para todo lo demás (tablas, columnas, sintaxis, bindings)
            raise DatabaseSystemError(msg)
            # ModelsError("Technical error in the data server. Contact support.")

        # --- ERROR DESCONOCIDO ---
        raise ProjectsError("An unexpected error has occurred.")
