import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

import shlex
from typing import Dict, List, Tuple, Optional

from backend.src.services.data_io.file_writer import FileWriter

class DotFileParser:
    """
    A class to parse and analyze .dot files without using regex.
    """
    
    def __init__(self) -> None:
        """
        Initializes the DotFileParser.
        """
        pass

    def parse_dot_file(self, dot_file_path: str) -> Tuple[Dict[str, str], List[Tuple[str, str]]]:
        """
        Parses the given .dot file to extract nodes and edges.

        Args:
            dot_file_path (str): The path to the .dot file to be analyzed.

        Returns:
            Tuple[Dict[str, str], List[Tuple[str, str]]]: 
                - nodes: A dictionary mapping node IDs to function names.
                - edges: A list of tuples representing function calls between nodes.
        """
        dot_file_path = os.path.abspath(dot_file_path)

        if not os.path.exists(dot_file_path):
            raise FileNotFoundError(f"Error: The dot file '{dot_file_path}' does not exist.")

        nodes = {}
        edges = []

        try:
            with open(dot_file_path, "r", encoding="utf-8", errors="ignore") as file:
                for line in file:
                    line = line.strip()

                    if line.startswith("}node_"):
                        line = line[1:]

                    try:
                        if line.startswith("node_") and "[" in line and "]" in line:
                            node_id, attributes = line.split("[", 1)
                            node_id = node_id.strip()
                            attributes = attributes.strip(" ];")

                            function_name = self._extract_name_attribute(attributes)
                            if function_name:
                                if node_id in nodes:
                                    print(f"⚠️ Warning: Duplicate node ID '{node_id}' detected.")
                                nodes[node_id] = function_name

                        if "->" in line and line.startswith("node_"):
                            parts = line.split("->")
                            node_from = parts[0].strip()
                            node_to = parts[1].split("[", 1)[0].strip()
                            edges.append((node_from, node_to))

                    except Exception as e:
                        print(f"⚠️ Error parsing line: {line} | Error: {e}")
        except Exception as e:
            print(f"⚠️ Error reading file {dot_file_path}: {e}")

        return nodes, edges

    def _extract_name_attribute(self, attributes: str) -> Optional[str]:
        """
        Extracts the function name from the attributes of a node.

        Args:
            attributes (str): The attribute string inside the brackets.

        Returns:
            Optional[str]: The extracted function name, or None if not found.
        """
        try:
            for attr in shlex.split(attributes):
                if attr.startswith('name='):
                    return attr.split('=', 1)[1].strip('"')
        except ValueError as e:
            print(f"⚠️ Malformed attribute: {attributes} | Error: {e}")
        except Exception as e:
            print(f"⚠️ Error extracting name attribute from: {attributes} | Error: {e}")
        return None

    def parse_dot_and_save_data(self, dot_file_path: str, output_dir: str) -> bool:
        """
        Parses the given .dot file and saves the extracted nodes and edges into a JSON file.

        Args:
            dot_file_path (str): The path to the .dot file.
            output_dir (str): The directory where the JSON file should be saved.

        Returns:
            bool: True if the data was successfully written, False otherwise.
        """
        dot_file_path = os.path.abspath(dot_file_path)
        output_dir = os.path.abspath(output_dir)

        nodes, edges = self.parse_dot_file(dot_file_path)

        try:
            os.makedirs(output_dir, exist_ok=True)
        except PermissionError:
            print(f"❌ Permission denied: Cannot create directory {output_dir}")
            return False

        json_filename = os.path.splitext(os.path.basename(dot_file_path))[0] + ".json"
        json_output_path = os.path.join(output_dir, json_filename)

        data = {"nodes": nodes, "edges": edges}

        success = FileWriter.write_json(data, json_output_path)
        if success:
            print(f"✅ Parsed data successfully saved to {json_output_path}")
        else:
            print(f"❌ Failed to save parsed data to {json_output_path}")

        return success
