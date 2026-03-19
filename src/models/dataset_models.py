from .base import BaseModels

class DatasetsModels(BaseModels):
    # -------------- select ---------------------------
    def select_all(self) -> list[tuple]:
        query = """
            SELECT
                id,
                name, 
                size,
                type,
                scale,
                GTCitation,
                created
            FROM datasets
        """
        return self._execute_query(query, is_select=True)

    def exists_tif(self, name_datasets: str):
        query = """
            SELECT 
                id, 
                name 
            FROM datasets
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

        return self._execute_query(query, (f"%{filename}%",), is_select=True)

    # -------------- insert ----------------------------
    def insert(self, params: tuple | list[tuple]):
        query = """
            INSERT INTO datasets (name, size, accesdate, type, bits, scale, anchor, GTCitation, srid, path)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        self._execute_query(query, params, is_many = True)
    
    # -------------- update -----------------------------
    def update(self, params):
        print(f"Params in model: {params}")
        query = """
            UPDATE datasets
            SET name = ?
            WHERE id = ?
        """

        self._execute_query(query, params)
    
    def update_from_history(self, params):
        query = """
            UPDATE datasets
            SET name = ?, size = ?, accesdate = ?, type = ?, bits = ?, scale = ?, anchor = ?, GTCitation = ?, srid = ?, path = ?, created = ?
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
    
    # ---------------------- History Datasets ----------------------

    def select_all_history(self) -> list[tuple]:
        query = """
            SELECT 
                id,
                name, 
                size,
                type,
                created
            FROM history
        """

        return self._execute_query(query, is_select=True)

    def search_by_filename_history(self, filename: str) -> list[tuple]:
        query = """
            SELECT 
                id, 
                name, 
                size, 
                type,
                created
            FROM history
            WHERE name like ?
        """

        return self._execute_query(query, (f"%{filename}%",), is_select=True)
    
    def select_by_id_history(self, id: int) -> list[tuple]:
        query = """
            SELECT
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
                created,
                id_datasets
            FROM history
            WHERE id = ?
        """

        return self._execute_query(query, (id,), is_select=True, single=True)