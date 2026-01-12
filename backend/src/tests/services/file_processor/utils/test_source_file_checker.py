import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../../..")))

import unittest
from src.services.file_processor.utils.source_file_checker import SourceFileChecker

class TestSourceFileChecker(unittest.TestCase):
    """
    Unit tests for the SourceFileChecker class.
    """
    
    def test_is_code_file(self):
        """
        Tests the is_code_file method.

        Ensures that .py files are recognized as code files,
        while other extensions are not.
        """
        code_files = ["example.py", "script.py"]
        non_code_files = ["example.java", "example.txt", "example.exe", "example.md"]

        for file in code_files:
            self.assertTrue(SourceFileChecker.is_code_file(file), f"'{file}' should be recognized as a code file.")

        for file in non_code_files:
            self.assertFalse(SourceFileChecker.is_code_file(file), f"'{file}' should NOT be recognized as a code file.")

    def test_list_supported_extensions(self):
        """
        Tests the list_supported_extensions method.

        Ensures that the method returns the expected list of supported extensions.
        """
        expected_extensions = ['.py']
        self.assertEqual(SourceFileChecker.list_supported_extensions(), expected_extensions, "Supported extensions list is incorrect.")

if __name__ == "__main__":
    unittest.main()
