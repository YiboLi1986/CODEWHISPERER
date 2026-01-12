import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

import re
from typing import Optional, Tuple

from backend.src.services.data_io.file_reader import FileReader
from backend.src.services.data_io.file_writer import FileWriter

class CodeFuncFinder:
    """
    A class to locate and extract function definitions from Python source files.
    """

    def __init__(self) -> None:
        """
        Initializes the CodeFuncFinder without binding a specific base path.
        The base path will be provided dynamically when calling process_json_and_extract_functions().
        """
        pass

    def parse_function_name(self, function_name: str) -> Tuple[Optional[str], Optional[str], Optional[str]]:
        """
        Parses a function name in the format `module::class.function` or `module::function`.

        Args:
            function_name (str): The function name string from the `.dot` file.

        Returns:
            Tuple[Optional[str], Optional[str], Optional[str]]: 
                - filename (Optional[str]): The Python file where the function is located.
                - class_name (Optional[str]): The class name (if exists), otherwise None.
                - function_name (Optional[str]): The actual function name.
        """
        if "::" not in function_name:
            return None, None, None

        module_class_func = function_name.split("::")
        module = module_class_func[0]
        class_func_part = module_class_func[1]

        parts = class_func_part.rsplit(".", 1)
        if len(parts) == 2:
            class_name, func_name = parts
        else:
            class_name, func_name = None, parts[0]

        return f"{module}.py", class_name, func_name

    def find_function_code(self, function_name: str, base_path: str) -> Tuple[Optional[str], Optional[str]]:
        """
        Searches for the given function in the corresponding Python file.

        Args:
            function_name (str): The function name extracted from the `.dot` file.
            base_path (str): The base directory where Python source files are located.

        Returns:
            Tuple[Optional[str], Optional[str]]: 
                - file_path (Optional[str]): The path of the file containing the function.
                - function_code (Optional[str]): The extracted function code.
        """
        base_path = os.path.abspath(base_path)
        filename, class_name, func_name = self.parse_function_name(function_name)

        if not filename or not func_name:
            return None, None

        function_pattern = re.compile(rf"^\s*(?:@.*\s*)*\b(async\s+)?def\s+{re.escape(func_name)}\b")
        matched_file_path = None

        for root, _, files in os.walk(base_path):
            if filename in files:
                file_path = os.path.join(root, filename)
                
                try:
                    with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
                        for line in file:
                            if function_pattern.match(line):
                                matched_file_path = file_path
                                break
                except Exception as e:
                    print(f"⚠️ Error reading {file_path}: {e}")
                    continue

            if matched_file_path:
                break

        if not matched_file_path:
            return None, None

        function_code = []
        inside_function = False
        param_block_open = False
        indent_level = None

        try:
            with open(matched_file_path, "r", encoding="utf-8", errors="ignore") as file:
                for line in file:
                    stripped_line = line.rstrip()
                    current_indent = len(line) - len(line.lstrip())

                    if function_pattern.match(stripped_line) and not inside_function:
                        inside_function = True
                        indent_level = current_indent
                        function_code.append(line)

                        if "(" in stripped_line and ")" in stripped_line:
                            param_block_open = False
                        else:
                            param_block_open = True
                        continue

                    if inside_function:
                        function_code.append(line)

                        if param_block_open and ")" in stripped_line and ":" in stripped_line:
                            param_block_open = False
                            continue

                        if not param_block_open and current_indent == indent_level:
                            break
        except Exception as e:
            print(f"⚠️ Error extracting function from {matched_file_path}: {e}")

        return matched_file_path, "\n".join(function_code[:-1]) if function_code else None

    def process_json_and_extract_functions(self, base_path: str, json_file_path: str, json_output_dir: str) -> bool:
        """
        Reads a JSON file, extracts function code for each node, and saves the results.

        Args:
            base_path (str): The root directory where Python source files are located.
            json_file_path (str): Path to the input JSON file.
            json_output_dir (str): Path to the output JSON directory.

        Returns:
            bool: True if successful, False otherwise.
        """
        base_path = os.path.abspath(base_path)
        json_file_path = os.path.abspath(json_file_path)
        json_output_dir = os.path.abspath(json_output_dir)

        data = FileReader.load_json(json_file_path)
        if not data:
            return False

        nodes = data.get("nodes", {})
        processed_data = {}

        for node_id, function_name in nodes.items():
            print(f"🔍 Processing function: {function_name}")
            file_path, function_code = self.find_function_code(function_name, base_path)

            if file_path and function_code:
                processed_data[node_id] = {
                    "func_name": function_name.split("::")[-1].split(".")[-1],
                    "path": file_path,
                    "code": function_code
                }

        try:
            os.makedirs(json_output_dir, exist_ok=True)
        except PermissionError:
            print(f"❌ Permission denied: Cannot create directory {json_output_dir}")
            return False

        file_name, ext = os.path.splitext(os.path.basename(json_file_path))
        json_filename = f"{file_name}_node{ext}"
        json_output_path = os.path.join(json_output_dir, json_filename)

        return FileWriter.write_json(processed_data, json_output_path)