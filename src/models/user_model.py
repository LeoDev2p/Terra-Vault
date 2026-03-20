from src.models.base import BaseModels


class UserModels(BaseModels):
    # ---------- select ------------
    def all_users(self) -> list[tuple]:
        query = """
            SELECT
                id,
                username,
                email,
                role,
                status,
                created
            FROM users
        """

        return self._execute_query(query, is_select=True)

    def exists_user(self, email: str) -> tuple:
        query = "SELECT * FROM users WHERE email = ?"

        return self._execute_query(query, (email,), is_select=True, single=True)

    def search_users(self, keyword: str) -> list[tuple]:
        query = """
            SELECT
                id,
                username,
                email,
                role,
                status,
                created
            FROM users
            WHERE username LIKE ?
        """

        return self._execute_query(query, (f"%{keyword}%",), is_select=True)

    # ----------- insert -----------

    def insert(self, params: tuple):
        query = """
            INSERT INTO users (username, email, password, role)
            VALUES (?, ?, ?, ?);
        """

        self._execute_query(query, params)

    # ---------- update --------------

    def update(self, id_user: int, **kwargs):
        ALLOWED_COLUMNS = {
            "username",
            "email",
            "password",
            "role",
            "status",
            "failed_attempts",
            "last_failed_attempt"
        }

        updates = {k: v for k, v in kwargs.items() if k in ALLOWED_COLUMNS}

        set_query = ", ".join([f"{k} = ?" for k in updates.keys()])

        params = [v for v in updates.values()]
        params.append(id_user)

        query = f"""
            UPDATE users
            SET {set_query}
            WHERE id = ?
        """

        self._execute_query(query, params)

    # ----------- delete --------------

    def delete(self, id_user: int):
        query = "DELETE FROM users WHERE id = ?"

        self._execute_query(query, (id_user,))
