import os 
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')))

import json
from typing import Union

class FileWriter:
    """
    A utility class for writing data to JSON file.
    """

    @staticmethod
    def write_json(data: Union[dict, list], output_file: str) -> bool:
        """
        Writes the provided data to a JSON file.

        Args:
            data (list or dict): The data to write to the JSON file.
            output_file (str): The path to the JSON file where data will be written.

        Returns:
            bool: True if writing was successful, False otherwise.
        """
        try:
            os.makedirs(os.path.dirname(output_file), exist_ok=True)
            with open(output_file, 'w', encoding='utf-8') as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            return True
        except FileNotFoundError:
            print(f"Error: The file at {output_file} was not found.")
        except IOError:
            print(f"Error: An error occurred while writing to the file at {output_file}.")
        return False