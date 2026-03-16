from .base import BaseModels

class DatasetsModels(BaseModels):
    # -------------- select ---------------------------
    def select_all(self) -> list[tuple]:
        query = "SELECT * FROM datasets"

        return self._execute_query(query, is_select=True)

    def exists_tif(self, name_datasets: str):
        query = """
            SELECT 
                id, 
                name 
            FROM datsets
            WHERE name = ?
        """

        return self._execute_query(query, (name_datasets,), is_select=True, single=True)
    
    def select_by_filename(self, filename: str) -> list[tuple]:
        query = """
            SELECT 
                id, 
                name, 
                size, 
                type
            FROM datasets
            WHERE name like ?
        """

        self._execute_query(query, (f"%{filename}%"), is_select=True)

    # -------------- insert ----------------------------
    def insert(self, params: tuple | list[tuple], is_many = False):
        query = """
            INSERT INTO datasets (name, size, accesdate, type, bits, scale, anchor, datum, projection, utm_zone, srid, path)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        self._execute_query(query, params, is_many)
    
    # -------------- update -----------------------------
    def update(self, params):
        query = """
            UPDATE datasets
            SET name = ?
            WHERE id = ?
        """

        self._execute_query(query, params)
    
    # ---------------- delete  ---------------------
    def delete(self, id):
        query = """
            DELETE FROM datasets
            WHERE id = ?
        """

        self._execute_query(query, (id,))