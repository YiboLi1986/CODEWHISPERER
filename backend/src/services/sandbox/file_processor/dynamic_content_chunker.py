import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

class DynamicContentChunker:
    """
    A class to dynamically chunk content based on max token limits while ensuring logical line breaks.
    """

    def __init__(self, max_tokens=128000, threshold_ratio=1):
        """
        Initializes the DynamicContentChunker with a maximum token limit and threshold ratio.

        Args:
            max_tokens (int): The maximum number of tokens allowed per chunk.
            threshold_ratio (float): The ratio to calculate the chunk size threshold.
        """
        self.max_tokens = max_tokens
        self.threshold = int(max_tokens * threshold_ratio)

    def calculate_divider(self, content):
        """
        Calculates the number of chunks needed based on the content length.

        Args:
            content (str): The content to be divided.

        Returns:
            int: Number of chunks to divide the content into.
        """
        content_length = len(content)
        return max(1, (content_length // self.threshold) + (1 if content_length % self.threshold else 0))

    def chunk_content(self, content):
        """
        Splits content into chunks based on the calculated divider.

        Args:
            content (str): The content to be split.

        Returns:
            list: A list of content chunks.
        """
        divider = self.calculate_divider(content)
        chunk_size = len(content) // divider
        chunks = [content[i:i+chunk_size].strip() for i in range(0, len(content), chunk_size)]
        return [chunk for chunk in chunks if chunk]

    def process_content(self, content):
        """
        Processes the content and splits it into chunks.

        Args:
            content (str): The content to be processed.

        Returns:
            list: A list of content chunks.
        """
        return self.chunk_content(content)


if __name__ == "__main__":
    chunker = DynamicContentChunker(max_tokens=120, threshold_ratio=2/3)

    test_content = """Section A: Introduction
        Subsection A1: Details
        Subsection A2: More Details
    Section B: Another Introduction
        Subsection B1: Some Details
        Subsection B2: Extra Details
    Section C: Third Introduction
        Subsection C1: Some Details
        Subsection C2: Extra Details"""

    chunks = chunker.process_content(test_content)
    print(f"Content split into {len(chunks)} chunks.")
    for i, chunk in enumerate(chunks):
        print(f"Chunk {i + 1} (Length: {len(chunk)}):\n{chunk}\n---")

