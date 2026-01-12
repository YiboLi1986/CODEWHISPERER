import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

import unittest

from backend.src.services.data_io.file_reader import FileReader
from backend.src.services.retrieval.readme_summarizer import ReadmeSummarizer

class TestReadmeSummarizer(unittest.TestCase):
    """
    Simple integration test for ReadmeSummarizer.
    """

    def test_summarize_readme(self):
        """
        Test that the summarizer returns a non-empty string for a valid repository.
        """
        repo_path = 'backend/data/git_repo/ragflow-main'
        summarizer = ReadmeSummarizer(model_name="gpt-4o-mini", temperature=0.0)

        system_prompt_path = "backend/src/services/prompt/system_prompt/system_prompt_for_readme_summary.txt"
        user_prompt_template_path = "backend/src/services/prompt/user_prompt/user_prompt_template_for_readme_summary.txt"

        system_prompt = FileReader.read_prompt_template_from_txt(system_prompt_path)
        user_prompt_template = FileReader.read_prompt_template_from_txt(user_prompt_template_path)

        summary = summarizer.summarize_readme(repo_path, system_prompt, user_prompt_template)

        print("Summary Output:\n", summary)

        self.assertIsInstance(summary, str)
        self.assertGreater(len(summary.strip()), 0, "Summary should not be empty")

if __name__ == "__main__":
    unittest.main()
