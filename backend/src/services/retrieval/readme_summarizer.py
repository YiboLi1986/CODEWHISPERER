import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

from backend.src.services.llm.chatgpt_client import ChatGPTClient
from src.services.file_processor.readme.markdown_processor import MarkdownProcessor

class ReadmeSummarizer:
    """
    A class to extract and summarize README.md files from a repository using LLM.
    """

    def __init__(self, model_name: str = "gpt-4o-mini", temperature: float = 0.0) -> None:
        """
        Initializes ReadmeSummarizer.

        Args:
            model_name (str): The name of the LLM model to be used for summarization.
            temperature (float): The randomness of the model's output.
        """
        self.chat_client = ChatGPTClient(model_name=model_name, temperature=temperature)
        self.markdown_processor = MarkdownProcessor()

    def summarize_readme(self, repo_path: str, system_prompt: str, user_prompt_template: str) -> str:
        """
        Extracts and summarizes the README.md files from a given repository.

        Args:
            repo_path (str): The root path of the repository.
            system_prompt (str): The system prompt guiding the LLM's behavior.
            user_prompt_template (str): The template for the user prompt, where README content will be inserted.

        Returns:
            str: A summarized version of the README content.
        """
        readme_text = self.markdown_processor.process(repo_path)
        if not readme_text:
            return "No README file found."

        user_prompt = user_prompt_template.format(readme_text=readme_text)

        try:
            summary = self.chat_client.handle_chat(system_prompt, user_prompt)
            return summary
        except RuntimeError:
            return "Failed to summarize README."
