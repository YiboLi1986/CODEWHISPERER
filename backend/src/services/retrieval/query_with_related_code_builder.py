import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

import json
from backend.src.services.data_io.file_reader import FileReader
from backend.src.services.data_io.file_writer import FileWriter

class QueryWithRelatedCodeBuilder:
    """
    A class to build a function call tree for a given query and its associated node ids,
    and add the corresponding code for each node.
    """

    def __init__(self, edge_json_path: str, node_code_json_path: str):
        """
        Initializes the QueryWithRelatedCodeBuilder with edge information and node code information.

        Args:
            edge_json_path (str): Path to the JSON file containing the edge (call relationships) information.
            node_code_json_path (str): Path to the JSON file containing node-to-code mapping information.
        """
        self.edge_json_path = edge_json_path
        self.node_code_json_path = node_code_json_path
        
        # Load edge and node code JSON files
        self.edges_list = FileReader.load_json(edge_json_path)
        self.node_codes = FileReader.load_json(node_code_json_path)

    def collect_node_ids(self, query: str, node_ids_list: list) -> list:
        """
        Collects the node IDs from the given list of node ID dictionaries for the query.

        Args:
            query (str): The query for which the node IDs are being collected.
            node_ids_list (list): A list of dictionaries where each dictionary contains a single node ID and its associated file path.

        Returns:
            list: A list of node IDs associated with the query, or None if not found.
        """
        if not node_ids_list:
            return None  # If the list is empty, return None
        
        # Extract node ids from the list of dictionaries
        node_ids = [list(node.keys())[0] for node in node_ids_list]
        return node_ids if node_ids else None
    
    def build_call_tree(self, node_ids: list) -> dict:
        """
        Builds a tree of node calls starting from the provided node IDs by looking up the edges.

        Args:
            node_ids (list): List of node IDs to start building the tree from.

        Returns:
            dict: A tree structure representing the node calls, where keys are node IDs and values are their called node IDs.
        """
        call_tree = {}

        if not node_ids:
            return None

        # Iterate through each node ID and check for connections in the edges_list
        for node_id in node_ids:
            call_tree[node_id] = self.get_called_nodes(node_id)

        return call_tree

    def get_called_nodes(self, node_id: str) -> dict:
        """
        Retrieves all nodes that are called by the given node ID. This function recursively builds the call tree.

        Args:
            node_id (str): The node ID for which we want to find the called nodes.

        Returns:
            dict: A recursive tree structure of node calls, where keys are node IDs and values are further called node IDs.
        """
        # Initialize the subtree for the current node
        called_nodes = {}

        # Iterate through edges to find the nodes that are called by the current node
        for edge in self.edges_list:
            # If the current node is in the edge as the first element (caller)
            if edge[0] == node_id:
                called_node = edge[1]  # The second element is the node being called
                called_nodes[called_node] = self.get_called_nodes(called_node)  # Recursively find further calls
        
        return called_nodes

    def add_code_to_call_tree(self, call_tree: dict) -> dict:
        """
        Adds the corresponding code for each node in the call tree.

        Args:
            call_tree (dict): The call tree structure with node IDs and their called node IDs.

        Returns:
            dict: The call tree with each node having its corresponding code added.
        """
        tree_with_code = {}

        for node_id, called_nodes in call_tree.items():
            # Get the code for the current node
            node_code = self.node_codes.get(node_id, {}).get("code", "Code not found.")
            tree_with_code[node_id] = {
                "code": node_code,
                "calls": self.add_code_to_call_tree(called_nodes) if isinstance(called_nodes, dict) else {}
            }

        return tree_with_code

    def process_query(self, query: str, node_ids_list: list) -> dict:
        """
        Processes the given query and node IDs to return a full structure with the question, node calls, and code.

        Args:
            query (str): The question for which to process the node IDs and their calls.
            node_ids_list (list): List of dictionaries containing node IDs and their corresponding file paths.

        Returns:
            dict: A dictionary containing the query, node IDs, call tree, and associated code.
        """
        node_ids = self.collect_node_ids(query, node_ids_list)

        if not node_ids:
            return None

        # Build the call tree based on the starting node IDs
        call_tree = self.build_call_tree(node_ids)

        # Add code information to the call tree
        call_tree_with_code = self.add_code_to_call_tree(call_tree)

        # Return the final structure
        return {
            "query": query,
            "node_ids": node_ids,
            "call_tree": call_tree_with_code
        }
    
    def save_query_result_to_file(self, result: dict, output_path: str):
        """
        Saves the given query result dictionary to a JSON file.

        Args:
            result (dict): The query processing result to save.
            output_path (str): The path to the output JSON file.
        """
        if result is not None:
            FileWriter.write_json(result, output_path)
    