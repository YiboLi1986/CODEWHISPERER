import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

from typing import List

class SourceFileChecker:
    """
    A class to determine whether a file is a common code file based on its extension.
    """

    DEFAULT_EXTENSIONS = {
        '.py'
    }

    @classmethod
    def is_code_file(cls, file_path: str) -> bool:
        """
        Checks if a file is a code file based on its extension.

        Args:
            file_path (str): The path to the file to be checked.

        Returns:
            bool: True if the file is a recognized code file, False otherwise.
        """
        _, file_extension = os.path.splitext(file_path)
        return file_extension.lower() in cls.DEFAULT_EXTENSIONS

    @classmethod
    def list_supported_extensions(cls) -> List[str]:
        """
        Provides the full list of recognized code file extensions.

        Returns:
            List[str]: Sorted list of supported file extensions.
        """
        return sorted(cls.DEFAULT_EXTENSIONS)