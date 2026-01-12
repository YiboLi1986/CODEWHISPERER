import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

from typing import Dict, Any

from src.services.file_processor.utils.ignored_entry_checker import IgnoredEntryChecker
from src.services.file_processor.utils.source_file_checker import SourceFileChecker
from backend.src.services.data_io.file_writer import FileWriter

class RepoStructureExporter:
    """
    A class to traverse a repository directory and export its structure in JSON format.
    """
    
    def __init__(self) -> None:
        """
        Initializes the RepoStructureExporter without binding specific paths.
        The paths will be provided dynamically when calling methods.
        """
        pass

    def generate_structure(self, repo_path: str) -> Dict[str, Any]:
        """
        Generates the file structure of the given repository path.
        
        Args:
            repo_path (str): The root path of the repository.
        
        Returns:
            Dict[str, Any]: A dictionary representing the file structure.
        """
        if not os.path.exists(repo_path):
            raise FileNotFoundError(f"Error: The path '{repo_path}' does not exist.")
        
        return self._traverse_directory(repo_path)

    def _traverse_directory(self, directory: str) -> Dict[str, Any]:
        """
        Recursively traverses a directory and builds a dictionary structure.
        Only keeps directories that contain Python files.
        
        Args:
            directory (str): The directory path to traverse.
        
        Returns:
            Dict[str, Any]: A dictionary representing the directory structure.
        """
        structure = {}
        python_files = {}

        for entry in os.listdir(directory):
            entry_path = os.path.join(directory, entry)

            if IgnoredEntryChecker.is_ignored_entry(entry):
                continue

            if os.path.isdir(entry_path):
                sub_structure = self._traverse_directory(entry_path)
                if sub_structure:
                    structure[entry] = sub_structure
            elif SourceFileChecker.is_code_file(entry_path):
                python_files[entry] = {}

        if python_files:
            structure["files"] = python_files

        return structure if structure else {}

    def export_to_json(self, repo_path: str, output_dir: str) -> None:
        """
        Exports the repository structure to a JSON file using FileWriter.
        
        Args:
            repo_path (str): The root path of the repository.
            output_dir (str): The directory where the JSON output will be saved.
        """
        try:
            os.makedirs(output_dir, exist_ok=True)
        except PermissionError:
            print(f"❌ Permission denied: Cannot create directory {output_dir}")
            return
        
        repo_name = os.path.basename(os.path.normpath(repo_path))
        json_output_path = os.path.join(output_dir, f"{repo_name}.json")
        
        structure = self.generate_structure(repo_path)
        
        if FileWriter.write_json(structure, json_output_path):
            print(f"Repository structure has been successfully exported to {json_output_path}")
        else:
            print(f"Failed to export repository structure to {json_output_path}")