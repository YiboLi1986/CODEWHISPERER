import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

class CodeFileChecker:
    """
    A class to determine whether a file is a common code file based on its extension.
    """

    DEFAULT_EXTENSIONS = {
        '.py', '.java', '.cpp', '.c', '.js', '.ts', '.html', '.css', '.json', '.yaml', '.yml', '.xml',
        '.sh', '.bat', '.rb', '.php', '.go', '.swift', '.kt', '.m', '.pl', '.rs', '.scala', '.cs',
    }

    def __init__(self, custom_extensions=None):
        """
        Initializes the CodeFileChecker with a set of supported extensions.

        Args:
            custom_extensions (set or None): Custom extensions to extend the default list. Defaults to None.
        """
        self.supported_extensions = self.DEFAULT_EXTENSIONS.union(custom_extensions or set())

    def is_code_file(self, file_path):
        """
        Checks if a file is a code file based on its extension.

        Args:
            file_path (str): The path to the file to be checked.

        Returns:
            bool: True if the file is a recognized code file, False otherwise.
        """
        _, file_extension = os.path.splitext(file_path)
        return file_extension.lower() in self.supported_extensions

    def list_supported_extensions(self):
        """
        Provides the full list of recognized code file extensions.

        Returns:
            list: Sorted list of supported file extensions.
        """
        return sorted(self.supported_extensions)


if __name__ == "__main__":
    checker = CodeFileChecker()

    test_files = ["example.py", "example.java", "example.txt", "example.exe", "example.md",]

    for file in test_files:
        if checker.is_code_file(file):
            print(f"'{file}' is a recognized code file.")
        else:
            print(f"'{file}' is not a recognized code file.")

    print("Supported extensions:", checker.list_supported_extensions())