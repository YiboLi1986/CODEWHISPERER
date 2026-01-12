import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

import unittest

from backend.src.services.sandbox.file_processor.repo_structure_flattener import RepoStructureFlattener

class TestRepoStructureFlattener(unittest.TestCase):
    """
    Test class for RepoStructureFlattener.
    """

    def setUp(self):
        """
        Initialize RepoStructureFlattener before each test.
        """
        self.flattener = RepoStructureFlattener()
        self.input_json_path = "backend/src/services/output/repo_structure/graphrag-main.json"
        self.output_dir = "backend/src/services/output/flat_structure"

    def test_flatten_and_export(self):
        """
        Test converting a nested structure into a flat list and exporting it to JSON.
        """
        self.flattener.export_flat_list_to_json(self.input_json_path, self.output_dir)

        repo_name = os.path.splitext(os.path.basename(self.input_json_path))[0]
        output_path = os.path.join(self.output_dir, f"{repo_name}_flat.json")

        self.assertTrue(os.path.exists(output_path), "Expected flat JSON output file to be created.")

if __name__ == "__main__":
    unittest.main()
