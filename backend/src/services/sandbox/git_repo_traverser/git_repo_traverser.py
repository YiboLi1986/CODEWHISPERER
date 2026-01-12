import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

import json
import time 

from backend.src.services.data_io.file_reader import FileReader
from src.services.file_processor.utils.ignored_entry_checker import CodeFolderChecker

class GitRepoTraverser:
    def __init__(self, root_directory: str, llm_model="gemma2:latest", base_url="http://localhost:11434"):
        """
        Initializes the GitRepoTraverser with the given root directory and LLM model.
        :param root_directory: The root directory (e.g., git_repo) to traverse.
        :param llm_model: The LLM model name.
        :param base_url: The base URL for the LLM API.
        """
        self.root_directory = root_directory
        self.llm_model = llm_model
        self.base_url = base_url

        self.system_prompt = FileReader.read_file_as_string("backend/src/services/prompt/system_prompt/system_prompt_for_information_extraction.txt")
        self.user_prompt_template = FileReader.read_file_as_string("backend/src/services/prompt/user_prompt/user_prompt_template_for_information_extraction.txt")

    def traverse(self):
        """
        Traverses the root directory and returns a nested dictionary representing the file structure.
        :return: A dictionary where keys are folder/file names and values are nested structures or summaries.
        """
        return self._traverse_recursive(self.root_directory)

    def _traverse_recursive(self, current_directory: str):
        """
        Recursively traverses through the current directory and its subdirectories,
        creating a nested dictionary representation of the file structure.
        :param current_directory: The current directory being traversed.
        :return: A dictionary representation of the directory structure.
        """
        structure = {}

        try:
            with os.scandir(current_directory) as entries:
                for entry in entries:
                    if CodeFolderChecker.is_ignored_entry(entry.name):
                        continue

                    if entry.is_file():
                        structure[entry.name] = self._process_file(entry.path)
                    elif entry.is_dir():
                        structure[entry.name] = self._traverse_recursive(entry.path)
        except PermissionError:
            print(f"Permission denied: {current_directory}")
        except FileNotFoundError:
            print(f"Directory not found: {current_directory}")

        return structure
    
            
if __name__ == "__main__":
    start_time = time.time()
    pass
    end_time = time.time()
    print(f"\nTraversal completed! Total time taken: {end_time - start_time:.2f} seconds")