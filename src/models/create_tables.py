from .base import BaseModels


class CreateTable(BaseModels):
    def _users(self):
        query = """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                role TEXT NOT NULL CHECK(role IN ('admin', 'user')),
                status INTEGER NOT NULL DEFAULT(0),
                failed_attempts INTEGER NOT NULL DEFAULT(0),
                last_failed_attempt TEXT,
                created TEXT DEFAULT(CURRENT_DATE)
            );
        """

        self._execute_query(query)

    def _datasets(self):
        query = """
            CREATE TABLE IF NOT EXISTS datasets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE,
                size INTEGER,
                accesdate TEXT NOT NULL,
                type TEXT NOT NULL,
                bits INTEGER NOT NULL,
                scale TEXT NOT NULL,
                anchor TEXT NOT NULL,
                GTCitation TEXT NOT NULL,
                srid INTEGER NOT NULL,
                path TEXT NOT NULL,
                created TEXT DEFAULT(CURRENT_DATE)
            );
        """

        self._execute_query(query)

    def _history(self):
        query = """
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                id_datasets INTEGER NOT NULL,
                name TEXT UNIQUE,
                size INTEGER,
                accesdate TEXT NOT NULL,
                type TEXT NOT NULL,
                bits INTEGER NOT NULL,
                scale TEXT NOT NULL,
                anchor TEXT NOT NULL,
                GTCitation TEXT NOT NULL,
                srid INTEGER NOT NULL,
                path TEXT NOT NULL,
                admin_name TEXT,
                type_operations TEXT,
                created TEXT NOT NULL DEFAULT(CURRENT_DATE)
            );
        """

        self._execute_query(query)
    
    def _trigger_history_update(self):
        query = """
            CREATE TRIGGER IF NOT EXISTS Audit_datasets_update
            BEFORE UPDATE ON datasets
            FOR EACH ROW
            BEGIN
                INSERT INTO history (
                    id_datasets, 
                    name, 
                    size,
                    accesdate, 
                    type, 
                    bits, 
                    scale, 
                    anchor, 
                    GTCitation, 
                    srid,
                    path,
                    admin_name,
                    type_operations
                )
                VALUES(
                    OLD.id,
                    OLD.name,
                    OLD.size,
                    OLD.accesdate,
                    OLD.type,
                    OLD.bits,
                    OLD.scale,
                    OLD.anchor,
                    OLD.GTCitation,
                    OLD.srid,
                    OLD.path,
                    'SYSTEM_ADMIN',
                    'UPDATE'
                );
            END;
        """
        self._execute_query(query)
    
    def _trigger_history_delete(self):
        query = """
            CREATE TRIGGER IF NOT EXISTS Audit_datasets_delete
            BEFORE DELETE ON datasets
            FOR EACH ROW
            BEGIN
                INSERT INTO history (
                    id_datasets, 
                    name, 
                    size,
                    accesdate, 
                    type, 
                    bits, 
                    scale, 
                    anchor, 
                    GTCitation, 
                    srid,
                    path,
                    admin_name,
                    type_operations
                )
                VALUES(
                    OLD.id,
                    OLD.name,
                    OLD.size,
                    OLD.accesdate,
                    OLD.type,
                    OLD.bits,
                    OLD.scale,
                    OLD.anchor,
                    OLD.GTCitation,
                    OLD.srid,
                    OLD.path,
                    'SYSTEM_ADMIN',
                    'DELETE'
                );
            END;
        """
        self._execute_query(query)
    
    def create_all_tables(self):
        self._users()
        self._datasets()
        self._history()
        self._trigger_history_update()
        self._trigger_history_delete