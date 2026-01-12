import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../..")))

import unittest
from backend.src.services.llm.llm_coder_handler import LLMCoderHandler

class TestLLMCoderHandler(unittest.TestCase):
    """
    Test class for LLMCoderHandler.
    """

    def setUp(self):
        """
        Initialize LLMCoderHandler.
        """
        self.llm_handler = LLMCoderHandler(model_name="deepseek-coder-v2:16b", base_url="http://localhost:11434", temperature=0.0)

    def test_create_user_prompt(self):
        """
        Test if create_user_prompt runs correctly.
        """
        user_prompt_template = "Analyze the following code snippet:\n{code_snippet}"
        code_snippet = "def add(a, b):\n    return a + b"

        expected_result = "Analyze the following code snippet:\ndef add(a, b):\n    return a + b"
        result = self.llm_handler.create_user_prompt(user_prompt_template, code_snippet)
        self.assertEqual(result, expected_result)

    def test_handle_chat(self):
        """
        Test if handle_chat runs and returns a string.
        """
        system_prompt = "You are a helpful assistant that explains Python functions."
        user_prompt = "Analyze the following code snippet:\ndef add(a, b):\n    return a + b"
        response = self.llm_handler.handle_chat(system_prompt, user_prompt)
        self.assertIsInstance(response, str)

        try:
            print("LLM Response:\n", response)
        except RuntimeError as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    unittest.main()
