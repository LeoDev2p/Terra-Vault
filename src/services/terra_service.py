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
        result = self.models.select_all()
        if not result:
            raise NoDatasetsFoundError("The dataset is empty. No geospatial assets have been ingested into the system yet.")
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
                "GTCitation": d[8],
                "srid": d[9], 
                "path": d[10]
            } for d in result
        ]

        if not data:
            raise NoDatasetsFoundError("The dataset is empty. No geospatial assets have been ingested into the system yet.")
        
        return data
    
    @auditar
    def search_file_name(self, filename: str) -> list[tuple]:
        result = self.models.select_by_filename(filename)
        if not result:
            raise NoDatasetsFoundError(f"No datasets found matching the filename: {filename}")
        
        return [
            {
                "id": r[0],
                "filename": r[1],
                "size": r[2],
                "type": r[3]
            } for r in result
        ]

    @auditar
    def create(self, data: dict, N_tif: list):
        params = self._extract_tif_metadata(data, N_tif)
        normalized = TextHelper.normalize(params)

        self.models.insert(normalized)
    
    @auditar
    def modify(self, params: tuple):
        normalized = TextHelper.normalize(params)
        self.models.update(normalized)
    
    @auditar
    def remove(self, id):
        self.models.delete(id)

    # funciones del manejo y logica de extracion de metadatos

    def _extract_tif_metadata(self, data: list[dict], N_tif: list):
        with ExifToolHelper() as et:
            params = []
            for item in data:
                key = item.get("id")
                file = item.get("filename")

                if N_tif is None or key in N_tif:
                    tif = RAW_DATA_PATH + file

                    tgs = ["File:FileName", "File:FileSize", "File:FileAccessDate", "File:FileType", "EXIF:BitsPerSample", "EXIF:PixelScale", "EXIF:ModelTiePoint", "GeoTiff:GTCitation", "GeoTiff:ProjectedCSType", "SourceFile"]

                    raw_data = et.get_tags(tif, tgs)[0] 
                    row = (
                        raw_data.get("File:FileName"),
                        raw_data.get("File:FileSize"),
                        raw_data.get("File:FileAccessDate"),
                        raw_data.get("File:FileType"),
                        raw_data.get("EXIF:BitsPerSample"),
                        raw_data.get("EXIF:PixelScale"),
                        raw_data.get("EXIF:ModelTiePoint"),
                        raw_data.get("GeoTiff:GTCitation"),
                        raw_data.get("GeoTiff:ProjectedCSType"),
                        raw_data.get("SourceFile")
                    )

                    params.append(row)

        
            return params
        

    def scanner_tiff(self) -> list[dict]:
        path_tif_free = []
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
                        path_tif_free.append({"id": count, "filename": file_tif})
                        count += 1
                except Exception as e:
                    print(f"Error en la base de datos: {e}")

                
        return path_tif_free if path_tif_free else []

# GeoTiff:GTCitation: WGS 84 / UTM zone 18N
        
        
