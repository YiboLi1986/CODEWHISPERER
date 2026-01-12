import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

from backend.src.services.data_io.file_writer import FileWriter
from backend.src.services.sandbox.file_processor.code_file_checker import CodeFileChecker
from backend.src.services.sandbox.file_processor.file_system_helper import FileSystemHelper

class RepoStructureTraverser:
    def __init__(self, root_directory: str):
        """
        Initializes the RepoStructureTraverser with the given root directory.
        :param root_directory: The root directory to traverse.
        """
        self.root_directory = root_directory

    def traverse(self):
        """
        Traverses the root directory and returns a simplified nested dictionary representing the directory structure.
        :return: A dictionary where keys are folder/file names and values represent their hierarchical structure.
        """
        return self._traverse_recursive(self.root_directory)

    def _traverse_recursive(self, current_directory: str):
        """
        Recursively traverses through the directory structure.
        :param current_directory: The current directory being processed.
        :return: A nested dictionary representation of the directory structure.
        """
        structure = {}

        try:
            with os.scandir(current_directory) as entries:
                for entry in entries:
                    if FileSystemHelper.is_ignored_entry(entry.name):
                        continue
            
                    if entry.is_file() and CodeFileChecker().is_code_file(entry.path):
                        structure[entry.name] = {}
                    elif entry.is_dir():
                        structure[entry.name] = self._traverse_recursive(entry.path)
        except PermissionError:
            print(f"Permission denied: {current_directory}")
        except FileNotFoundError:
            print(f"Directory not found: {current_directory}")

        return structure

    def save_to_json(self, repo_structure, output_path="backend/src/services/git_repo_processor/repo_structure.json"):
        """
        Saves the provided repo_structure as a JSON file.
        :param repo_structure: The traversed directory structure to be saved.
        :param output_path: The output file path for the JSON structure.
        """
        FileWriter.write_json(repo_structure, output_path)

if __name__ == "__main__":
    repo_path = "backend/data/git_repo/graphrag"

    traverser = RepoStructureTraverser(repo_path)
    repo_structure = traverser.traverse()
    traverser.save_to_json(repo_structure)