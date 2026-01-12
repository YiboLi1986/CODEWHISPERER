import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

import json
import unittest

from backend.src.services.data_io.file_reader import FileReader
from backend.src.services.data_io.file_writer import FileWriter
from backend.src.services.retrieval.query_with_related_code_builder import QueryWithRelatedCodeBuilder

class TestQueryWithRelatedCodeBuilder(unittest.TestCase):
    """
    Integration test for QueryWithRelatedCodeBuilder class.
    """

    def test_process_query_and_call_tree_with_code(self):
        """
        Test the full pipeline from node ID collection, call tree construction,
        and code assignment for a sample query and node list.
        """
        # Setup file paths (use test fixtures or mocked test files)
        edge_json_path = "backend/src/services/output/function_extraction/graphrag-main_dir_edges.json"
        node_code_json_path = "backend/src/services/output/function_extraction/graphrag-main_dir.json"
        output_json_path = "backend/src/services/retrieval/mappings/query_result_output.json"

        # Load or mock test files
        self.assertTrue(os.path.exists(edge_json_path), f"Missing edge file at {edge_json_path}")
        self.assertTrue(os.path.exists(node_code_json_path), f"Missing node code file at {node_code_json_path}")

        # Instantiate the class
        builder = QueryWithRelatedCodeBuilder(edge_json_path, node_code_json_path)

        # Sample input
        query = "What is the architecture of the RAGFlow system, and how do its components interact to support retrieval-augmented generation?"
        node_ids_list = [
            {"node_f8853fc9": "graphrag\\query\\structured_search\\drift_search\\action.py\\DriftAction.__init__"},
            {"node_fad4999c": "graphrag\\utils\\api.py\\MultiVectorStore.__init__"},
            {"node_18a3ceee": "graphrag\\storage\\blob_pipeline_storage.py\\BlobPipelineStorage.__init__"}
        ]

        # Run the method under test
        result = builder.process_query(query, node_ids_list)

        # Output for manual inspection (can be removed in production)
        print(json.dumps(result, indent=4))

        # Assertions
        self.assertIsInstance(result, dict)
        self.assertIn("query", result)
        self.assertIn("node_ids", result)
        self.assertIn("call_tree", result)
        self.assertGreater(len(result["node_ids"]), 0)
        self.assertIsInstance(result["call_tree"], dict)

        # Check structure of the tree
        for node_id, value in result["call_tree"].items():
            self.assertIn("code", value)
            self.assertIn("calls", value)
            self.assertIsInstance(value["calls"], dict)

        # Save result to file
        builder.save_query_result_to_file(result, output_json_path)

        # Validate file write
        self.assertTrue(os.path.exists(output_json_path), "The output file was not created.")

if __name__ == "__main__":
    unittest.main()
