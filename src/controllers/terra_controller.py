from src.utils.validators import validation_data_empty
from src.core.exceptions import RequiredDataError


class TerraController:
    def __init__(self, service):
        self.service = service
    
    # ----------- get -----------
    def get_all(self) -> list[dict]:
        return self.service.fecth_all()
    
    def search_filename(self, filename: str) -> list[dict]:
        if not validation_data_empty(filename):
            raise RequiredDataError("The file name is required")
        
        return self.service.search_file_name(filename)
    
    # ------------ add ------------------
    def add(self, params: dict, N_list: str):
        if not validation_data_empty(params):
            raise RequiredDataError ("All data is required")

        if not N_list:
            N_list = None
        
        self.service.create(params, N_list)
    
    # --------------- edit --------------------
    def edit(self, params: tuple):
        if not validation_data_empty(params):
            raise RequiredDataError("Name and ID of the datasets are required")
    
        self.service.modify(params)
    
    # ----------------- delete ----------------- 
    def delete(self, id):
        if not id:
            raise RequiredDataError("Dataset ID required")
        
        self.service.remove(id)
    
    # -------------------- control de extraccion de matadatos

    def extract_metadata(self, data: dict, N_tif: list):
        if not data:
            raise RequiredDataError("There is no data to ingest.")
    
        self.service.extract_tif_metadata (data, N_tif)
    
    def scanner_file_tif(self) -> dict:
        return self.service.scanner_tiff()