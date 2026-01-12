import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

import json
from backend.src.services.data_io.file_reader import FileReader
from backend.src.services.data_io.file_writer import FileWriter
from backend.src.services.llm.chatgpt_client import ChatGPTClient


class TechnicalQuestionMapper:
    """
    A class to generate technical questions based on README summary and file structure,
    and map each question to potentially relevant files. Saves the result to a JSON file.
    """

    def __init__(self, model_name: str = "gpt-4o-mini", temperature: float = 0.0) -> None:
        """
        Initializes the TechnicalQuestionMapper with a specified LLM model and temperature.
        """
        self.model_name = model_name
        self.temperature = temperature
        self.chat_client = ChatGPTClient(model_name=self.model_name, temperature=self.temperature)

    def generate_and_map_questions(
        self,
        readme_summary: str,
        nodes_file_path: str,
        system_prompt: str,
        user_prompt_template: str,
        output_dir: str = None,
        file_name: str = "questions_to_files_mapping.json"
    ) -> str:
        """
        Generates technical/research questions based on the README summary and file structure,
        and maps each question to potentially relevant files. Saves the result to a JSON file.

        Args:
            readme_summary (str): Summary of the README file.
            nodes_file_path (str): JSON string containing the file paths and node mappings.
            system_prompt (str): System prompt to guide the LLM.
            user_prompt_template (str): User prompt template with placeholders for the README summary and file paths.
            output_dir (str): Directory where the result should be saved (optional).
            file_name (str): The name of the output file (default is "questions_to_files_mapping.json").

        Returns:
            str: The generated response from the LLM (typically a JSON-like question-to-file map).
        """
        try:
            nodes_data = FileReader.load_json(nodes_file_path)

            user_prompt = user_prompt_template.format(readme_summary=readme_summary, nodes_data=nodes_data)
            result = self.chat_client.handle_chat(system_prompt, user_prompt)

            if isinstance(result, str):
                try:
                    result = json.loads(result)
                except json.JSONDecodeError:
                    print("Error: The output from LLM is not a valid JSON object.")
                    return None

            if output_dir is None:
                output_dir = os.path.dirname(os.path.abspath(__file__))
            output_file_path = os.path.join(output_dir, file_name)

            success = FileWriter.write_json(result, output_file_path)

            if success:
                print(f"Result saved to {output_file_path}")
            else:
                print(f"Failed to save the result to {output_file_path}")

            return result
        except KeyError as e:
            raise ValueError(f"Missing placeholder in template: {e}")
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON format in nodes_file_path: {e}")
