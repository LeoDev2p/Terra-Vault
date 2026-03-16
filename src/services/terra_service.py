from src.core.exceptions import NoDatasetsFoundError
from src.core.logger import auditar
from src.utils.helpers import TextHelper
from src.core.setting import RAW_DATA_PATH
from exiftool import ExifToolHelper
import os

class TerraService:
    def __init__(self, models):
        self.models = models
    
    @auditar
    def fetch_all(self) -> list[dict]:
        data = [
            {
                "id": d[0],
                "name": d[1], 
                "size": d[2], 
                "accesdate": d[3], 
                "type": d[4], 
                "bits": d[5], 
                "scale": d[6], 
                "anchor": d[7], 
                "datum": d[8], 
                "projection": d[9], 
                "utm_zone": d[10], 
                "srid": d[11], 
                "path": d[12]
            } for d in self.models.select_all()
        ]

        if not data:
            raise NoDatasetsFoundError("The dataset is empty. No geospatial assets have been ingested into the system yet.")
        
        return data
    
    @auditar
    def search_file_name(self, filename: str) -> list[tuple]:
        return [
            {
                "id": r[0],
                "filename": r[1],
                "size": r[2],
                "type": r[3]
            } for r in self.models.select_by_filename(filename)
        ]

    @auditar
    def create(self, data: dict, N_tif: list):
        params = self._extract_tif_metadata(data, N_tif)
        normalized = TextHelper.normalize(params)
        data = normalized.values()
        self.models.insert(data)
    
    @auditar
    def modify(self, params: tuple):
        normalized = TextHelper.normalize(params)
        self.models.update(normalized)
    
    @auditar
    def remove(self, id):
        self.models.delete(id)

    # funciones del manejo y logica de extracion de metadatos

    def _extract_tif_metadata(self, data: dict, N_tif: list):
        with ExifToolHelper() as et:
            params = []
            for key, file in data.items():
                if key in N_tif or N_tif is None:
                    tif = RAW_DATA_PATH / file

                    tgs = ["File:FileName", "File:FileSize", "File:FileAccessDate", "File:FileType", "EXIF:BitsPerSample", "EXIF:PixelScale", "EXIF:ModelTiePoint", "GeoTiff:GTCitation", "GeoTiff:ProjectedCSType", "SourceFile"]
                    data = et.get_tags(tif, tgs)

                    params.append(tuple([v for v in data[0].values()]))

        
            return params
        

    def scanner_tiff(self) -> dict:
        path_tif_free = {}
        try:
            list_dir = os.listdir(RAW_DATA_PATH)
        except FileNotFoundError as e:
            raise e
        
        count = 0
        for filename in list_dir:
            file_tif = filename.lower()
            if file_tif.endswith((".tif", ".tiff")):
                try:
                    if not self.models.exists_tif(file_tif):
                        path_tif_free.update({count: file_tif})
                        count += 1
                except Exception as e:
                    print(f"Error en la base de datos: {e}")

                
        return path_tif_free

# GeoTiff:GTCitation: WGS 84 / UTM zone 18N
        
        
