import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

class FileSystemHelper:
    """
    A helper class to perform file system-related operations, such as checking if a directory should be ignored.
    """

    IGNORED_FOLDERS = {
        ".git", ".vscode", ".idea", ".config",
        "node_modules", "dist", "build", "target", "__pycache__", "venv", ".venv"
    }

    IGNORED_FILES = {
        ".DS_Store", "Thumbs.db"
    }

    @staticmethod
    def is_ignored_entry(entry_name):
        """
        Checks if a file or folder should be ignored.

        Args:
            entry_name (str): The name of the file or folder.

        Returns:
            bool: True if the entry should be ignored, False otherwise.
        """
        return entry_name.startswith('.') or entry_name in FileSystemHelper.IGNORED_FOLDERS or entry_name in FileSystemHelper.IGNORED_FILES


if __name__ == "__main__":
    test_entries = [".git", "src", ".vscode", "docs", ".config", "project", "node_modules", "dist", "__pycache__", "Thumbs.db"]

    for entry in test_entries:
        if FileSystemHelper.is_ignored_entry(entry):
            print(f"'{entry}' should be ignored.")
        else:
            print(f"'{entry}' is a valid entry.")
