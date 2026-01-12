import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

from typing import List

from backend.src.services.data_io.file_reader import FileReader
from backend.src.services.data_io.file_writer import FileWriter

class RepoStructureFlattener:
    """
    A class to convert a nested repository structure JSON into a flat list of file paths.
    """

    def __init__(self) -> None:
        """
        Initializes the RepoStructureFlattener without binding specific paths.
        The input and output paths are provided dynamically through method calls.
        """
        pass

    def flatten_structure(self, structure: dict, current_path: str = "") -> None:
        """
        Recursively traverses the nested structure and flattens file paths.

        Args:
            structure (dict): The nested repository structure.
            current_path (str): The current path prefix during recursion.
        """
        for key, value in structure.items():
            if key == "files":
                for file_name in value:
                    full_path = os.path.join(current_path, file_name)
                    self.flat_paths.append(full_path.replace("\\", "/")) 
            else:
                nested_path = os.path.join(current_path, key)
                self.flatten_structure(value, nested_path)

    def convert_to_flat_list(self, json_path: str) -> List[str]:
        """
        Converts a nested JSON repository structure into a flat list of file paths.

        Args:
            json_path (str): Path to the JSON file containing the nested structure.

        Returns:
            List[str]: A list of flat file paths.
        """
        structure = FileReader.load_json(json_path)
        self.flat_paths = []
        self.flatten_structure(structure)
        return self.flat_paths

    def export_flat_list_to_json(self, input_json_path: str, output_dir: str) -> None:
        """
        Converts and exports the flat path list to a JSON file using FileWriter.

        Args:
            input_json_path (str): Path to the input nested structure JSON file.
            output_dir (str): Directory to save the output flat list JSON file.
        """
        try:
            os.makedirs(output_dir, exist_ok=True)
        except PermissionError:
            print(f"❌ Permission denied: Cannot create directory {output_dir}")
            return

        flat_list = self.convert_to_flat_list(input_json_path)

        repo_name = os.path.splitext(os.path.basename(input_json_path))[0]
        output_path = os.path.join(output_dir, f"{repo_name}_flat.json")

        if FileWriter.write_json(flat_list, output_path):
            print(f"Flat file list has been successfully exported to {output_path}")
        else:
            print(f"Failed to export flat file list to {output_path}")
