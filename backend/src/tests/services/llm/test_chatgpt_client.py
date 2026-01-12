import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../..")))

import unittest
from backend.src.services.llm.chatgpt_client import ChatGPTClient

class TestChatGPTClient(unittest.TestCase):
    """
    Test class for ChatGPTClient.
    """
        
    def setUp(self):
        """
        Initialize ChatGPTClient.
        """
        self.chat_client = ChatGPTClient(model_name="gpt-4o-mini", temperature=0)

    def test_create_user_prompt(self):
        """
        Test if create_user_prompt runs without errors.
        """
        user_prompt_template = "User Inquiry: {user_inquiry}\nFile Content:\n{file_content}"
        user_inquiry = "Summarize the content."
        file_content = "This is a test document."

        expected_result = "User Inquiry: Summarize the content.\nFile Content:\nThis is a test document."
        result = self.chat_client.create_user_prompt(user_prompt_template, user_inquiry, file_content)
        
        self.assertEqual(result, expected_result)

    def test_handle_chat(self):
        """
        Test if handle_chat runs without errors.
        """
        system_prompt = "You are an assistant."
        user_prompt = "User Inquiry: Summarize the content.\nFile Content:\nThis is a test document."
        response = self.chat_client.handle_chat(system_prompt, user_prompt)
        self.assertIsInstance(response, str)

        try:
            print("ChatGPT Response:\n", response)
        except RuntimeError as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    unittest.main()
