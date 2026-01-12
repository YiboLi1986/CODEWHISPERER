import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

import unittest

from backend.src.services.sandbox.file_processor.repo_structure_exporter import RepoStructureExporter

class TestRepoStructureExporter(unittest.TestCase):
    """
    Test class for RepoStructureExporter.
    """
    
    def setUp(self):
        """
        Initialize RepoStructureExporter before each test.
        """
        self.exporter = RepoStructureExporter()
        self.repo_path = "backend/data/git_repo/LightRAG"
        self.output_dir = "backend/src/services/output/repo_structure"

    def test_export_to_json(self):
        """
        Test exporting structure to a JSON file.
        """
        self.exporter.export_to_json(self.repo_path, self.output_dir)

        repo_name = os.path.basename(os.path.normpath(self.repo_path))
        json_output_path = os.path.join(self.output_dir, f"{repo_name}.json")

        self.assertTrue(os.path.exists(json_output_path), "Expected JSON output file to be created.")

if __name__ == "__main__":
    unittest.main()
