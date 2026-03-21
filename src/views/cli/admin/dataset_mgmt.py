
from src.utils.helpers import ViewHelper
from src.views.cli.components.admin_menu import MenuAdminViews
from src.views.cli.components.display import BaseDisplay, DisplayViews
from src.views.cli.forms.base import BaseForms
from src.core.exceptions import ModelsError, RequiredDataError, DatabaseSystemError, NoDatasetsFoundError
import time


class DatasetsManagement:
    """CLI Dashboard for administrators to manage TERRA-SYNC datasets and history."""
    def __init__(self, controller):
        self.controller = controller
        self.datasets_views = DatasetsView(controller)
        self.datasets_rollback = DatasetsRollback(controller)

    def run(self):
        while True:
            ViewHelper.clear_screen()
            DisplayViews.banner()
            MenuAdminViews.menu_datasets_mgmt()

            option = BaseForms.option_forms()

            match option:
                case 1:
                    self.datasets_views.run()
                case 2:
                    self.datasets_rollback.run()
                case 3:
                    break
                case _:
                    BaseDisplay.show_message("Invalid option. Please try again.")
                    time.sleep(2.5)

class DatasetsView:
    """CLI view sub-menu for geospatial dataset operations (scan, search, edit, delete)."""
    def __init__(self, controller):
        self.controller = controller

    def run(self):
        while True:
            ViewHelper.clear_screen()
            DisplayViews.banner()
            MenuAdminViews.menu_datasets_views()

            option = BaseForms.option_forms()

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
                    while True:
                        try:
                            try:
                                search_dataset = BaseForms.search_forms()
                                result = self.controller.terra.search_filename(search_dataset)
                                DisplayViews.show_table(result, title="Search Results")

                                id_dataset = BaseForms.id_forms()
                                new_filename = BaseForms.search_forms("New filename")
                                
                                try:
                                    if BaseForms.ask_forms("Are you sure you want to edit this dataset?") == "Y":
                                        self.controller.terra.edit((new_filename, id_dataset))
                                        BaseDisplay.show_message("Dataset updated successfully!")
                                except ModelsError as e:
                                    BaseDisplay.show_error(f"{str(e)}")
                            except (DatabaseSystemError, NoDatasetsFoundError) as e:
                                BaseDisplay.show_error(f"{str(e)}")
                        except RequiredDataError as e:
                            BaseDisplay.show_error(f"Error: {e}")
                        
                        if BaseForms.ask_forms("Do you want to edit another dataset?") != "Y":
                            break
                        
                case 3:
                    try:
                        result = self.controller.terra.get_all()
                        DisplayViews.show_table(result, title="All Datasets")
                    except (RequiredDataError, DatabaseSystemError, NoDatasetsFoundError) as e:
                        BaseDisplay.show_error(f"{str(e)}")
                    
                    BaseForms.ask_forms(question="Press Enter to return to menu")

                case 4:
                    while True:
                        try:
                            try:
                                search_dataset = BaseForms.search_forms()
                                result = self.controller.terra.search_filename(search_dataset)
                                DisplayViews.show_table(result, title="Search Results")

                                id_dataset = BaseForms.id_forms()
                                
                                try:
                                    if BaseForms.ask_forms("Are you sure you want to delete this dataset?") == "Y":
                                        self.controller.terra.delete(id_dataset)
                                        BaseDisplay.show_message("Dataset deleted successfully!")
                                except ModelsError as e:
                                    BaseDisplay.show_error(f"{str(e)}")
                            except (DatabaseSystemError, NoDatasetsFoundError) as e:
                                BaseDisplay.show_error(f"{str(e)}")
                        except RequiredDataError as e:
                            BaseDisplay.show_error(f"Error: {e}")
                        
                        if BaseForms.ask_forms("Do you want to delete another dataset?") != "Y":
                            break
                case 5:
                    break
                case _:
                    BaseDisplay.show_message("Invalid option. Please try again.")
                    time.sleep(2.5)


class DatasetsRollback:
    """CLI view sub-menu for examining dataset version history and triggering rollbacks."""
    def __init__(self, controller):
        self.controller = controller

    def run(self):
        while True:
            ViewHelper.clear_screen()
            DisplayViews.banner()
            MenuAdminViews.menu_datasets_rollback()

            option = BaseForms.option_forms()

            match option:
                case 1:
                    try:
                        result = self.controller.terra.get_all_history()
                        DisplayViews.show_table(result, title="Datasets History")
                    except (RequiredDataError, ModelsError, NoDatasetsFoundError) as e:
                        BaseDisplay.show_error(f"{str(e)}")
                    
                    BaseForms.ask_forms(question="Press Enter to return to menu")
                case 2:
                    try:
                        search_dataset = BaseForms.search_forms()
                        result = self.controller.terra.search_file_name_history(search_dataset)
                        DisplayViews.show_table(result, title="Search Results")

                        id_history = BaseForms.id_forms()

                        try:
                            if BaseForms.ask_forms("Are you sure you want to restore this dataset?") == "Y":
                                self.controller.terra.restore(id_history)
                                BaseDisplay.show_message("Dataset restored successfully!")
                        except ModelsError as e:
                            BaseDisplay.show_error(f"{str(e)}")
                    except (RequiredDataError, ModelsError, NoDatasetsFoundError) as e:
                        BaseDisplay.show_error(f"{str(e)}")
                    
                    BaseForms.ask_forms(question="Press Enter to return to menu")
                    
                case 3:
                    break
                case _:
                    BaseDisplay.show_message("Invalid option. Please try again.")
                    time.sleep(2.5)
