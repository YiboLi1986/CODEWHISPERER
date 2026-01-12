import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

from typing import List

class IgnoredEntryChecker:
    """
    A helper class to perform file system-related operations, such as checking if a directory should be ignored.
    """

    IGNORED_ENTRIES = {
        ".git", ".vscode", ".idea", ".config", "node_modules", "dist", "build", "target", "__pycache__", "venv", ".venv", ".DS_Store", "Thumbs.db"
    }

    @classmethod
    def is_ignored_entry(cls, entry_name: str) -> bool:
        """
        Checks if a file or folder should be ignored.

        Args:
            entry_name (str): The name of the file or folder.

        Returns:
            bool: True if the entry should be ignored, False otherwise.
        """
        return entry_name.startswith('.') or entry_name in cls.IGNORED_ENTRIES

    @classmethod
    def list_ignored_entries(cls) -> List[str]:
        """
        Returns a sorted list of ignored files and folders.

        Returns:
            List[str]: Sorted list of ignored entries.
        """
        return sorted(cls.IGNORED_ENTRIES)
