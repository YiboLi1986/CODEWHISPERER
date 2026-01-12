import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../../..')))

import unittest
from src.services.file_processor.readme.markdown_processor import MarkdownProcessor 

class TestMarkdownProcessor(unittest.TestCase):
    """
    Simple test for MarkdownProcessor execution.
    """
    
    def test_run_processor(self):
        """
        Test the execution of the processor with a given repository path.
        """
        repo_path = 'backend/data/git_repo/ragflow-main'
        processor = MarkdownProcessor()

        result = processor.process(repo_path)
        
        if result:
            print("Found README files:")
            print(result)
        else:
            print("No README-like files found.")
        
        self.assertIsInstance(result, (str, type(None)))

        if result is not None:
            self.assertGreater(len(result.strip()), 0, "Extracted content should not be empty")

if __name__ == "__main__":
    unittest.main()
