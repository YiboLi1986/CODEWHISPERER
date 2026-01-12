import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

import openai
from backend.src.config.config import OPENAI_API_KEY

openai.api_key = OPENAI_API_KEY

class EmbeddingGenerator:
    def __init__(self, embedding_model="text-embedding-ada-002"):
        """
        Initialize the EmbeddingGenerator with a specified embedding model.

        Args:
            embedding_model (str): The model to use for generating embeddings (default is "text-embedding-ada-002").
        """
        self.embedding_model = embedding_model

    def generate_embedding(self, text):
        """
        Generate an embedding for a single text input.

        Args:
            text (str): The text to generate an embedding for.

        Returns:
            list: The generated embedding vector.
        """
        try:
            response = openai.Embedding.create(input=text, model=self.embedding_model)
            return response['data'][0]['embedding']
        except Exception as e:
            print(f"Failed to generate embedding: {e}")
            return None