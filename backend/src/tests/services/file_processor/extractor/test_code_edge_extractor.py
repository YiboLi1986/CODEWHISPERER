import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../../..")))

import json
import unittest
from backend.src.services.file_processor.extractor.code_edge_extractor import CodeEdgeExtractor

class TestCodeEdgeExtractor(unittest.TestCase):
    """
    Test class for CodeEdgeExtractor.
    """

    def setUp(self):
        """
        Initialize CodeEdgeExtractor before each test.
        """
        self.extractor = CodeEdgeExtractor()
        self.input_json = "backend/src/services/output/graphrag-main/codeflow_processed/graphrag-main__dir.json"
        self.output_path = "backend/src/services/output/graphrag-main/code_graph_data"

        input_filename = os.path.splitext(os.path.basename(self.input_json))[0]
        self.output_json_file = os.path.join(self.output_path, f"{input_filename}_edge.json")

    def test_extract_and_save_edges(self):
        """
        Test if extract_and_save_edges correctly extracts edge data and saves JSON output.
        """
        result = self.extractor.extract_and_save_edges(self.input_json, self.output_path)
        self.assertTrue(result, "Expected extract_and_save_edges() to return True.")
        self.assertTrue(os.path.exists(self.output_json_file), f"Expected JSON file {self.output_json_file} to be created.")

        with open(self.output_json_file, "r", encoding="utf-8") as file:
            edges = json.load(file)

        self.assertIsInstance(edges, list, "Expected output JSON to be a list of edges.")

        if edges:
            for edge in edges:
                self.assertIsInstance(edge, list, "Each edge should be a list.")
                self.assertEqual(len(edge), 2, "Each edge should be a pair of nodes.")
                self.assertTrue(all(isinstance(node, str) for node in edge), "Each node in edge should be a string.")
        else:
            self.fail("Expected at least one edge to be extracted.")

if __name__ == "__main__":
    unittest.main()
