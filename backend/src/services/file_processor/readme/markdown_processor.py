import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

import re
from pathlib import Path
from typing import Optional, List

class MarkdownProcessor:
    """
    A class to process Markdown files within a repository.
    It searches for README-like files based on specific naming patterns.
    """
    
    def __init__(self) -> None:
        """
        Initializes the MarkdownProcessor without binding specific paths.
        The paths will be provided dynamically when calling methods.
        """
        pass

    def find_readme_files(self, repo_path: str) -> List[Path]:
        """
        Searches for README-like Markdown files in the given repository path.

        Args:
            repo_path (str): The root path of the repository.
        
        Returns:
            List[Path]: A list of detected README file paths.
        """
        repo_path = Path(repo_path)
        if not repo_path.is_dir():
            raise ValueError(f"Invalid repository path: {repo_path}")

        pattern = re.compile(r"read[^a-zA-Z0-9]*me", re.IGNORECASE)
        return [file for file in repo_path.iterdir() if file.is_file() and file.suffix.lower() == ".md" and pattern.search(file.stem)]

    def extract_text(self, file_path: Path) -> str:
        """
        Reads a Markdown file and extracts only textual content.

        Args:
            file_path (Path): The path to the Markdown file.

        Returns:
            str: Extracted text content.
        """
        with file_path.open("r", encoding="utf-8") as file:
            content = file.read()

        # Remove Markdown elements: images, links, code blocks, special characters, and HTML tags
        content = re.sub(r"(!?\[.*?\]\(.*?\))", "", content)  # Remove images and links
        content = re.sub(r"(`{1,3}.*?`{1,3})", "", content, flags=re.DOTALL)  # Remove code blocks
        content = re.sub(r"[#*>\-]+", "", content)  # Remove special Markdown characters
        content = re.sub(r"<[^>]+>", " ", content)  # Remove HTML tags
        return re.sub(r"\s+", " ", content).strip()  # Normalize whitespace

    def process(self, repo_path: str) -> Optional[str]:
        """
        Processes a given repository to find README files and extract their text content.

        Args:
            repo_path (str): The root path of the repository.

        Returns:
            Optional[str]: Extracted text content from README files, or None if no README file is found.
        """
        readme_files = self.find_readme_files(repo_path)
        if not readme_files:
            return None

        return "\n\n".join(f"## {file.name}\n\n{self.extract_text(file)}" for file in readme_files)