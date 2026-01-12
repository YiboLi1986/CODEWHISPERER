import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

import unittest

from backend.src.services.data_io.file_reader import FileReader
from backend.src.services.retrieval.readme_summarizer import ReadmeSummarizer
from backend.src.services.retrieval.technical_question_mapper import TechnicalQuestionMapper

class TestTechnicalQuestionMapper(unittest.TestCase):
    """
    Simple integration test for TechnicalQuestionMapper.
    """

    def test_generate_and_map_questions(self):
        """
        Test that the generate_and_map_questions method returns a valid result
        and saves it to a JSON file.
        """
        # generate README summary
        repo_path = 'backend/data/git_repo/ragflow-main'
        summarizer = ReadmeSummarizer(model_name="gpt-4o-mini", temperature=0.0)

        system_prompt_path = "backend/src/services/prompt/system_prompt/system_prompt_for_readme_summary.txt"
        user_prompt_template_path = "backend/src/services/prompt/user_prompt/user_prompt_template_for_readme_summary.txt"

        system_prompt = FileReader.read_prompt_template_from_txt(system_prompt_path)
        user_prompt_template = FileReader.read_prompt_template_from_txt(user_prompt_template_path)

        readme_summary = summarizer.summarize_readme(repo_path, system_prompt, user_prompt_template)

        # Paths to files
        nodes_file_path = "backend/src/services/output/function_extraction/graphrag-main_dir_nodes.json"
        system_prompt_path = "backend/src/services/prompt/system_prompt/system_prompt_for_question_file_mapping.txt"
        user_prompt_template_path = "backend/src/services/prompt/user_prompt/user_prompt_template_for_question_file_mapping.txt"
        output_dir = "backend/src/services/retrieval/mappings"
        file_name = "questions_to_files_mapping.json"

        # Load system and user prompt templates
        system_prompt = FileReader.read_prompt_template_from_txt(system_prompt_path)
        user_prompt_template = FileReader.read_prompt_template_from_txt(user_prompt_template_path)

        # Create an instance of the TechnicalQuestionMapper class
        question_mapper = TechnicalQuestionMapper()

        # Call the method to generate and map questions
        result = question_mapper.generate_and_map_questions(
            readme_summary,
            nodes_file_path,
            system_prompt,
            user_prompt_template,
            output_dir,
            file_name
        )

        # Print the result to the console
        print("Generated Questions and Mapped Files:\n", result)

        # Assert that the result is a dictionary
        self.assertIsInstance(result, dict)
        self.assertGreater(len(result), 0, "The result should not be empty")

        # Check if the file was created in the output directory
        output_file_path = os.path.join(output_dir, file_name)
        self.assertTrue(os.path.exists(output_file_path), f"Output file {output_file_path} was not created")

if __name__ == "__main__":
    unittest.main()