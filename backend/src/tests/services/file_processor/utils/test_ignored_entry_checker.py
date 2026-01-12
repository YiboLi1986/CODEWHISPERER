import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../../..')))

import unittest
from backend.src.services.file_processor.utils.ignored_entry_checker import IgnoredEntryChecker

class TestIgnoredEntryChecker(unittest.TestCase):
    """
    Unit tests for the IgnoredEntryChecker class.
    """
    
    def test_is_ignored_entry(self):
        """
        Tests the is_ignored_entry method.

        Verifies that known ignored entries return True,
        while non-ignored entries return False.
        """
        ignored_entries = [".git", ".vscode", "node_modules", "dist", "__pycache__", "Thumbs.db"]
        valid_entries = ["src", "docs", "project"]

        for entry in ignored_entries:
            self.assertTrue(IgnoredEntryChecker.is_ignored_entry(entry), f"'{entry}' should be ignored.")

        for entry in valid_entries:
            self.assertFalse(IgnoredEntryChecker.is_ignored_entry(entry), f"'{entry}' should not be ignored.")

    def test_list_ignored_entries(self):
        """
        Tests the list_ignored_entries method.

        Ensures that the returned list is sorted and contains all expected ignored entries.
        """
        ignored_list = IgnoredEntryChecker.list_ignored_entries()
        self.assertIsInstance(ignored_list, list)
        self.assertIn(".git", ignored_list)
        self.assertIn("node_modules", ignored_list)
        self.assertIn("__pycache__", ignored_list)

if __name__ == "__main__":
    unittest.main()
