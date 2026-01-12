import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

import subprocess
import shutil
from typing import Optional

from backend.src.services.file_processor.utils.ignored_entry_checker import IgnoredEntryChecker
from backend.src.services.file_processor.utils.source_file_checker import SourceFileChecker

class CodeFlowAnalyzer:
    """
    A class to analyze the function call relationships in a given Python file or directory using code2flow.
    """

    def __init__(self) -> None:
        """
        Initializes the CodeFlowAnalyzer without binding specific paths.
        The paths will be provided dynamically when calling run_analysis().
        """
        pass

    def run_analysis(self, target_code_path: str, output_dir: str) -> Optional[int]:
        """
        Runs code2flow to generate a .dot file representing the function call relationships.
        
        Args:
            target_code_path (str): The path to the Python file or directory to be analyzed.
            output_dir (str): The directory where the output files will be stored.

        Returns:
            Optional[int]: Returns -1 if analysis should not proceed (invalid path, ignored entry, or no valid files).
                           Returns None if the function completes successfully.
        """
        target_code_path = os.path.abspath(target_code_path)

        if not os.path.exists(target_code_path):
            raise FileNotFoundError(f"Error: The path '{target_code_path}' does not exist (check case sensitivity).")
        
        if os.path.isdir(target_code_path):
            if IgnoredEntryChecker.is_ignored_entry(os.path.basename(target_code_path)):
                return -1

            py_files = []
            for root, _, files in os.walk(target_code_path):
                py_files.extend(os.path.join(root, f) for f in files if f.endswith('.py'))

            if not py_files:
                return -1

        elif os.path.isfile(target_code_path):
            if not SourceFileChecker.is_code_file(target_code_path):
                return -1

        output_dir = self._setup_output_directory(output_dir)
        dot_file = os.path.join(output_dir, self._generate_dot_filename(target_code_path))

        venv_bin_path = os.path.join(os.path.dirname(sys.executable), "Scripts" if os.name == "nt" else "bin")
        code2flow_cmd = shutil.which("code2flow") or os.path.join(venv_bin_path, "code2flow")

        command = [code2flow_cmd, "--language", "py", "-o", dot_file, target_code_path]

        try:
            if os.name == "nt":
                command = [f'"{arg}"' if " " in arg else arg for arg in command]
                subprocess.run(" ".join(command), shell=True, check=True, text=True) # if you do not want to see running status, use "stdout=subprocess.PIPE, stderr=subprocess.DEVNULL"
            else:
                subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)

            print(f".dot file has been generated: {dot_file}")
        except subprocess.CalledProcessError as e:
            print(f"Error: Failed to run code2flow!\n{e.stderr}")

    def _setup_output_directory(self, output_dir: str) -> str:
        """
        Ensures that the output directory exists. If it does not exist, it is created.
        
        Args:
            output_dir (str): The directory where the output files should be stored.

        Returns:
            str: The absolute path of the output directory.
        """
        output_dir = os.path.abspath(output_dir)
        os.makedirs(output_dir, exist_ok=True)
        return output_dir

    def _generate_dot_filename(self, target_code_path: str) -> str:
        """
        Generates a unique .dot file name based on the target_code_path.
        If the target is a directory, appends '_dir' to the name to avoid conflicts.

        Args:
            target_code_path (str): The path to the Python file or directory.

        Returns:
            str: The filename for the .dot file.
        """
        base_name = os.path.basename(target_code_path)
        return f"{base_name}__dir.dot" if os.path.isdir(target_code_path) else f"{os.path.splitext(base_name)[0]}__file.dot"
