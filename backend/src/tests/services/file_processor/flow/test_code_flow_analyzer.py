import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../../..")))

import unittest
from backend.src.services.file_processor.flow.code_flow_analyzer import CodeFlowAnalyzer

class TestCodeFlowAnalyzer(unittest.TestCase):
    """
    Test class for CodeFlowAnalyzer.
    """

    def setUp(self):
        """
        Initialize CodeFlowAnalyzer before each test.
        """
        self.analyzer = CodeFlowAnalyzer()
        # self.test_input_path = "backend/data/git_repo/LightRAG"
        self.test_input_path = "backend/data/git_repo/graphrag-main"
        # self.test_input_path = "backend/data/git_repo/ragflow-main"
        self.test_input_path_2 = "backend/data/git_repo/LightRAG/lightrag/llm.py"
        self.test_input_path_3 = "backend/data/git_repo/LightRAG/docs"
        self.output_path = "backend/src/services/output/graphrag-main/codeflow_raw"

    def test_run_analysis_directory(self):
        """
        Test CodeFlowAnalyzer with a valid Python directory.
        """
        result = self.analyzer.run_analysis(self.test_input_path, self.output_path)
        self.assertIsNone(result, "Expected None for successful analysis of a Python directory.")

    def test_run_analysis_file(self):
        """
        Test CodeFlowAnalyzer with a single Python file.
        """
        result = self.analyzer.run_analysis(self.test_input_path_2, self.output_path)
        self.assertIsNone(result, "Expected None for successful analysis of a single Python file.")

    def test_run_analysis_non_python_directory(self):
        """
        Test CodeFlowAnalyzer with a non-Python directory.
        """
        result = self.analyzer.run_analysis(self.test_input_path_3, self.output_path)
        self.assertEqual(result, -1, "Expected -1 for a non-Python directory.")

if __name__ == "__main__":
    unittest.main()