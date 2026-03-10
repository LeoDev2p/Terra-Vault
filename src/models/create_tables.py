from src.core.base import BaseModels


class CreateTable(BaseModels):
    def users(self):
        query = """"
        C   REATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY key AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('Admin', 'User')),
            status INTEGER,
            created TEXT DEFAULT(CURRENT_DATE)
        );
        """

        self._execute_query(query)

    def datasets(self):
        query = """"
            CREATE TABLE IF NOT EXISTS datasets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            path TEXT NOT NULL,
            name TEXT UNIQUE,
            size INTEGER,
            accesdate TEXT NOT NULL,
            type TEXT NOT NULL,
            bits INTEGER NOT NULL,
            scale TEXT NOT NULL,
            anchor TEXT NOT NULL,
            datum TEXT NOT NULL,
            projection TEXT NOT NULL,
            utm_zone TEXT NOT NULL,
            srid INTEGER NOT NULL,
            created TEXT DEFAULT(CURRENT_DATE)
        );
        """

        self._execute_query(query)

    def history(self):
        query = """""
            CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            path TEXT NOT NULL,
            name TEXT UNIQUE,
            size INTEGER,
            accesdate TEXT NOT NULL,
            type TEXT NOT NULL,
            bits INTEGER NOT NULL,
            scale TEXT NOT NULL,
            anchor TEXT NOT NULL,
            datum TEXT NOT NULL,
            projection TEXT NOT NULL,
            utm_zone TEXT NOT NULL,
            srid INTEGER NOT NULL,
            created TEXT NOT NULL
        );
        """

        self._execute_query(query)
