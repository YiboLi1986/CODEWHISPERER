import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

from backend.src.services.data_io.file_reader import FileReader
from backend.src.services.sandbox.file_processor.code_file_checker import CodeFileChecker
from backend.src.services.sandbox.file_processor.dynamic_content_chunker import DynamicContentChunker
from src.services.llm.llm_coder_handler import LLMChatHandler

class FileProcessor:
    """
    A class to handle processing of a file by reading its contents and using an LLM (Large Language Model) 
    to extract key information based on a system prompt and user inquiry.
    """
     
    def __init__(self, file_path, model_name="llama3.2:3b-instruct-fp16", base_url="http://localhost:11434", temperature=0):
        """
        Initializes the FileProcessor instance.

        Args:
            file_path (str): The path of the file to be processed.
            model_name (str): The name of the LLM model to use for interaction. Defaults to "llama3.2:3b-instruct-fp16".
            base_url (str): The base URL for accessing the LLM service. Defaults to "http://localhost:11434".
            temperature (float): The temperature parameter to control the randomness of the LLM's response. Defaults to 0.
        """
        self.file_path = file_path
        self.code_file_checker = CodeFileChecker()
        self.chat_handler = LLMChatHandler(model_name=model_name, base_url=base_url, temperature=temperature)

    def extract_key_information_with_llm(self, system_prompt, user_prompt_template, user_inquiry):
        """
        Extracts key information from the file using an LLM.

        Args:
            system_prompt (str): The system prompt providing context for the LLM.
            user_prompt_template (str): The user prompt template with placeholders for inquiry and file content.
            user_inquiry (str): The specific user question.

        Returns:
            str: The final summarized response from the LLM.
        """
    
        if not self.code_file_checker.is_code_file(self.file_path):
            return None

        file_content = FileReader.read_file_as_string(self.file_path)
        if file_content is None:
            return None
        
        chunker = DynamicContentChunker()
        file_chunks = chunker.process_content(file_content)
        #print(file_chunks)

        # Case 1: If only one chunk, process directly
        if len(file_chunks) == 1:
            user_prompt = self.chat_handler.create_user_prompt(user_prompt_template, user_inquiry, file_content)
            #print("Single chunk user prompt:\n", user_prompt)
            return self.chat_handler.handle_chat(system_prompt, user_prompt)

        # Case 2: Multiple chunks, process separately and summarize later
        chunk_responses = []
        for i, file_chunk in enumerate(file_chunks):
            user_prompt = self.chat_handler.create_user_prompt(user_prompt_template, user_inquiry, file_chunk)
            #print(f"Chunk {i + 1} user prompt:\n{user_prompt}\n")

            response = self.chat_handler.handle_chat(system_prompt, user_prompt)
            #print(f"Chunk {i + 1} response:\n{response}\n")

            chunk_responses.append(response)

        # Generate final summary
        summary_prompt = "Summarize the following extracted information from multiple parts of a file:\n\n"
        summary_prompt += "\n\n".join(chunk_responses)

        final_summary = self.chat_handler.handle_chat(system_prompt, summary_prompt)
        return final_summary
    
if __name__ == "__main__":
    file_processor = FileProcessor("backend\\data\\git_repo\\graphrag\\graphrag\\api\\query_api.py")

    system_prompt = FileReader.read_file_as_string("backend\\src\\services\\sandbox\\prompt\\system_prompt\\system_prompt_for_information_extraction.txt")
    print(system_prompt)
    user_prompt_template = FileReader.read_file_as_string("backend\\src\\services\\sandbox\\prompt\\user_prompt\\user_prompt_template_for_information_extraction.txt")
    print(user_prompt_template)
    user_inquiry = "Summarize the purpose and key functionalities of this code in no more than four sentences."

    summary = file_processor.extract_key_information_with_llm(system_prompt, user_prompt_template, user_inquiry)
    print("\nFinal Summary:\n", summary)