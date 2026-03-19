from src.utils.validators import validation_data_empty
from src.core.exceptions import RequiredDataError


class TerraController:
    def __init__(self, service):
        self.service = service
    
    # ----------- get -----------
    def get_all(self) -> list[dict]:
        return self.service.fetch_all()
    
    def search_filename(self, filename: str) -> list[dict]:
        if not validation_data_empty(filename):
            raise RequiredDataError("The file name is required")
        
        return self.service.search_file_name(filename)
    
    # ------------ add ------------------
    def add(self, params: list[dict], N_list: list):
        if not validation_data_empty(params):
            raise RequiredDataError ("No data is available to add")

        if not N_list:
            N_list = None
        
        self.service.create(params, N_list)
    
    # --------------- edit --------------------
    def edit(self, params: tuple):
        if not validation_data_empty(params):
            raise RequiredDataError("Name and ID of the datasets are required")
    
        self.service.modify(params)
    
    def restore(self, history_id: int):
        if not history_id:
            raise RequiredDataError("History ID is required")
        
        self.service.restore_from_history(history_id)
    
    # ----------------- delete ----------------- 
    def delete(self, id):
        if not id:
            raise RequiredDataError("Dataset ID required")
        
        self.service.remove(id)
    
    # ------------------- scan datasets -----------------
    
    def scanner_file_tif(self) -> dict:
        return self.service.scanner_tiff()
    
    # ----------------- rollback datasets -----------------

    def get_all_history(self) -> list[dict]:
        return self.service.fetch_all_history()

    def search_file_name_history(self, filename: str) -> list[dict]:
        if not validation_data_empty(filename):
            raise RequiredDataError("The file name is required")
        
        return self.service.search_filename_history(filename)