import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../../..")))

import json
import unittest
from backend.src.services.file_processor.parser.dot_file_parser import DotFileParser

class TestDotFileParser(unittest.TestCase):
    """
    Test class for DotFileParser.
    """

    def setUp(self):
        """
        Initialize DotFileParser before each test.
        """
        self.parser = DotFileParser()
        self.test_dot_file = "backend/src/services/output/graphrag-main/codeflow_raw/graphrag-main__dir.dot"
        self.output_dir = "backend/src/services/output/graphrag-main/codeflow_processed"
        self.output_json_file = os.path.join(self.output_dir, "graphrag-main__dir.json")

    def test_parse_dot_and_save_data(self):
        """
        Test if parse_dot_and_save_data correctly parses a .dot file and saves JSON output.
        """
        result = self.parser.parse_dot_and_save_data(self.test_dot_file, self.output_dir)
        self.assertTrue(result, "Expected parse_dot_and_save_data() to return True.")
        self.assertTrue(os.path.exists(self.output_json_file), f"Expected JSON file {self.output_json_file} to be created.")

        with open(self.output_json_file, "r", encoding="utf-8") as file:
            data = json.load(file)
        
        self.assertIn("nodes", data, "Expected 'nodes' key in JSON output.")
        self.assertIn("edges", data, "Expected 'edges' key in JSON output.")
        self.assertIsInstance(data["nodes"], dict, "Expected 'nodes' to be a dictionary.")
        self.assertIsInstance(data["edges"], list, "Expected 'edges' to be a list.")

if __name__ == "__main__":
    unittest.main()
