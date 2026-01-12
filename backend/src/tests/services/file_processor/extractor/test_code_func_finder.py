import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../../..")))

import json
import unittest
from backend.src.services.file_processor.extractor.code_func_finder import CodeFuncFinder

class TestCodeFuncFinder(unittest.TestCase):
    """
    Test class for CodeFuncFinder.
    """

    def setUp(self):
        """
        Initialize CodeFuncFinder before each test.
        """
        self.finder = CodeFuncFinder()
        self.base_path = "backend/data/git_repo/graphrag-main"
        self.input_json = "backend/src/services/output/graphrag-main/codeflow_processed/graphrag-main__dir.json"
        self.output_path = "backend/src/services/output/graphrag-main/code_graph_data"
        
        input_filename = os.path.splitext(os.path.basename(self.input_json))[0]
        self.output_json_file = os.path.join(self.output_path, f"{input_filename}_node.json")

    def test_process_json_and_extract_functions(self):
        """
        Test if process_json_and_extract_functions correctly extracts functions and saves JSON output.
        """
        result = self.finder.process_json_and_extract_functions(self.base_path, self.input_json, self.output_path)
        self.assertTrue(result, "Expected process_json_and_extract_functions() to return True.")
        self.assertTrue(os.path.exists(self.output_json_file), f"Expected JSON file {self.output_json_file} to be created.")

        with open(self.output_json_file, "r", encoding="utf-8") as file:
            data = json.load(file)

        self.assertIsInstance(data, dict, "Expected extracted function data to be a dictionary.")

        if data:
            for node_id, function_info in data.items():
                self.assertIn("func_name", function_info, f"Expected 'func_name' key in extracted function {node_id}.")
                self.assertIn("path", function_info, f"Expected 'path' key in extracted function {node_id}.")
                self.assertIn("code", function_info, f"Expected 'code' key in extracted function {node_id}.")
                self.assertIsInstance(function_info["func_name"], str, f"Expected 'func_name' to be a string for function {node_id}.")
                self.assertIsInstance(function_info["path"], str, f"Expected 'path' to be a string for function {node_id}.")
                self.assertIsInstance(function_info["code"], str, f"Expected 'code' to be a string for function {node_id}.")
        else:
            self.fail("Expected at least one function to be extracted.")

if __name__ == "__main__":
    unittest.main()
