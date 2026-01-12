import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

from typing import Optional

from backend.src.services.data_io.file_reader import FileReader
from backend.src.services.data_io.file_writer import FileWriter

class CodeEdgeExtractor:
    """
    A class to extract edge (function call relationships) from a codeflow JSON file.
    """
    
    def __init__(self) -> None:
        """
        Initializes the CodeEdgeExtractor without binding a specific base path.
        The base path will be provided dynamically when calling extract_and_save_edges().
        """
        pass

    def extract_edges(self, data: dict) -> Optional[dict]:
        """
        Extracts the 'edges' part from the given data.

        Args:
            data (dict): The original data containing 'edges'.

        Returns:
            Optional[dict]: A dictionary containing only the 'edges' part of the data.
        """
        if "edges" not in data:
            print("❌ 'edges' key not found in the data.")
            return None
        return data["edges"]

    def extract_and_save_edges(self, json_file_path: str, output_dir: str) -> bool:
        """
        Reads a JSON file, extracts the 'edges' section, and saves it to a new JSON file.

        Args:
            json_file_path (str): Path to the input JSON file.
            output_dir (str): Directory to save the extracted edges.

        Returns:
            bool: True if successful, False otherwise.
        """
        json_file_path = os.path.abspath(json_file_path)
        output_dir = os.path.abspath(output_dir)

        data = FileReader.load_json(json_file_path)
        if not data:
            print("❌ Failed to load JSON data.")
            return False

        edges_data = self.extract_edges(data)
        if not edges_data:
            return False

        try:
            os.makedirs(output_dir, exist_ok=True)
        except PermissionError:
            print(f"❌ Permission denied: Cannot create directory {output_dir}")
            return False

        name, ext = os.path.splitext(os.path.basename(json_file_path))
        output_filename = f"{name}_edge{ext}"
        output_path = os.path.join(output_dir, output_filename)

        return FileWriter.write_json(edges_data, output_path)
