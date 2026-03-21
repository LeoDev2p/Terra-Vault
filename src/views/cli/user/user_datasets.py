from src.utils.helpers import ViewHelper
from src.views.cli.components.user_menu import MenuUserViews
from src.views.cli.components.display import BaseDisplay, DisplayViews
from src.views.cli.forms.base import BaseForms
import time
from src.core.exceptions import RequiredDataError, ModelsError, DatabaseSystemError, NoDatasetsFoundError


class DatasetsUser:
    """CLI dashboard for standard users to scan and ingest geospatial .tif assets into TERRA-SYNC."""
    def __init__(self, controller):
        self.controller = controller

    def run(self):
        while True:
            ViewHelper.clear_screen()
            DisplayViews.banner()
            MenuUserViews.menu_datasets()

            option = BaseForms.option_forms()
            BaseDisplay.show_message("\n")

            match option:
                case 1:
                    while True:
                        try:
                            data = self.controller.terra.scanner_file_tif()
                            DisplayViews.show_table(data, title="Scanned Datasets")

                            id_list = []
                            BaseDisplay.show_message("Enter the ID of the dataset to add (or press Enter to finish):")
                            while True:
                                id_tif = BaseForms.id_forms()
                                if id_tif is None or id_tif < 0:
                                    break
                                id_list.append(id_tif)
                        
                            try:
                                self.controller.terra.add(data, id_list)
                                BaseDisplay.show_message("Datasets added successfully!")
                            except RequiredDataError as e:
                                BaseDisplay.show_error(f"Error: {e}")
                        except (ModelsError, FileNotFoundError) as e:
                            BaseDisplay.show_error(f"{str(e)}")
                            if BaseForms.ask_forms("Do you want to try scanning again?") != "Y":
                                break
                        
                        else:
                            if BaseForms.ask_forms("Do you want to add more datasets?") == "Y":
                                continue
                            else:
                                break
                case 2:
                    try:
                        result = self.controller.terra.get_all()
                        DisplayViews.show_table(result, title="All Datasets")
                    except (RequiredDataError, DatabaseSystemError, NoDatasetsFoundError) as e:
                        BaseDisplay.show_error(f"{str(e)}")
                    
                    BaseForms.ask_forms(question="Press Enter to return to menu")
                    
                case 3:
                    break
                case _:
                    BaseDisplay.show_message("Invalid option. Please try again.")
                    time.sleep(2.5)
