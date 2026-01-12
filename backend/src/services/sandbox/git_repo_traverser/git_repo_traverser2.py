import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

import time
import json
from src.services.file_processor.utils.ignored_entry_checker import IgnoredEntryChecker
from src.services.file_processor.utils.source_file_checker import SourceFileChecker
from src.services.file_processor.flow.code_flow_analyzer import CodeFlowAnalyzer
from src.services.file_processor.parser.dot_file_parser import DotFileParser
from src.services.file_processor.extractor.code_func_finder import CodeFuncFinder

class RepoTraverser:
    """
    A class to traverse repositories in a given directory and process their structure.
    It filters ignored entries, analyzes function call relationships, parses .dot files, 
    and extracts function definitions.
    """

    def __init__(self, root_path: str, output_path: str):
        """
        Initializes the RepoTraverser with the given root path and output path.

        Args:
            root_path (str): The root directory containing multiple repositories.
            output_path (str): The directory where processed data will be stored.
        """
        self.root_path = root_path
        self.output_path = output_path

        self.analyzer = CodeFlowAnalyzer()
        self.dot_parser = DotFileParser()
        self.finder = CodeFuncFinder()

    def traverse(self):
        """
        Traverses the root directory and processes each repository.

        Returns:
            dict: A dictionary where keys are repository names and values are their structures.
        """
        repo_structure = {}
        repositories = self._get_directories(self.root_path)

        for repo in repositories:
            repo_path = os.path.join(self.root_path, repo)
            output_repo_path = os.path.join(self.output_path, f"output_{repo}")

            os.makedirs(output_repo_path, exist_ok=True)

            repo_structure[repo] = self._process_repo(repo, repo_path, output_repo_path)

        return repo_structure

    def _get_directories(self, path: str):
        """
        Retrieves all direct subdirectories (repositories) in the given path.

        Args:
            path (str): The root directory path.

        Returns:
            list: A list of repository names.
        """
        try:
            return [entry.name for entry in os.scandir(path) if entry.is_dir()]
        except PermissionError:
            print(f"⚠️ Permission denied: {path}")
            return []
        except FileNotFoundError:
            print(f"⚠️ Directory not found: {path}")
            return []

    def _process_repo(self, repo_name: str, repo_path: str, output_repo_path: str):
        """
        Processes a repository by analyzing its direct subdirectories and files.
        It filters out ignored entries, extracts function call relationships, and 
        triggers further analysis.

        Args:
            repo_name (str): The name of the repository.
            repo_path (str): The path to the repository.
            output_repo_path (str): The output directory for storing processed data.

        Returns:
            dict: A dictionary representing the repository structure.
        """
        repo_structure = {}

        try:
            repo_path = os.path.abspath(repo_path)  # ✅ 确保路径是绝对路径
            print(f"🔍 Processing repository: {repo_path}")

            if not os.path.exists(repo_path):
                print(f"❌ ERROR: The path '{repo_path}' does NOT exist!")
                return {}

            for entry_name in os.listdir(repo_path):  # ✅ 遍历当前目录
                entry_path = os.path.join(repo_path, entry_name)

                # **跳过被忽略的文件或文件夹**
                if IgnoredEntryChecker.is_ignored_entry(entry_name):
                    print(f"  ⏭️ Skipping ignored entry: {entry_name}")
                    continue

                # **如果是文件**
                if os.path.isfile(entry_path):
                    if not SourceFileChecker.is_code_file(entry_name):  # 仅处理 Python 文件
                        print(f"  ❌ Skipping non-code file: {entry_name}")
                        continue

                    print(f"  🚀 Processing Python file: {entry_path}")

                # **如果是文件夹**
                elif os.path.isdir(entry_path):
                    print(f"  📂 Processing directory: {entry_path}")

                # ✅ **运行 `run_analysis()` 但只对 Python 文件和目录调用**
                analysis_result = self.analyzer.run_analysis(entry_path, output_repo_path)

                # **如果 `run_analysis()` 返回 -1，完全跳过**
                if analysis_result == -1:
                    print(f"  ⚠️ Skipping {entry_path}, no Python files found or ignored.")
                    continue  

                # ✅ **正确生成 `.dot` 文件名**
                dot_file_name = f"{entry_name}_dir.dot" if os.path.isdir(entry_path) else f"{entry_name}.dot"
                dot_file_path = os.path.join(output_repo_path, "codeflow_raw", dot_file_name)

                # ✅ **在 `.dot` 存在时才执行解析**
                if os.path.exists(dot_file_path):
                    print(f"  📊 Parsing .dot file: {dot_file_path}")
                    self.dot_parser.save_parsed_data(dot_file_path, os.path.join(output_repo_path, "codeflow_processed"))

                    # ✅ **执行 `.json` 解析**
                    input_json = os.path.join(output_repo_path, "codeflow_processed", f"{dot_file_name.replace('.dot', '.json')}")
                    self.finder.process_json_and_extract_functions(repo_path, input_json, os.path.join(output_repo_path, "function_extraction"))
                else:
                    print(f"  ⚠️ No .dot file found for {entry_path}, skipping post-processing.")

        except PermissionError:
            print(f"⚠️ Permission denied: {repo_path}")
        except FileNotFoundError:
            print(f"⚠️ Repository not found: {repo_path}")
        except Exception as e:
            print(f"❌ Unexpected error: {e}")

        return repo_structure





if __name__ == "__main__":
    start_time = time.time()
    root_directory = "backend/data/git_repo"
    output_directory = "backend/data/output"

    traverser = RepoTraverser(root_directory, output_directory)
    repo_data = traverser.traverse()
    
    end_time = time.time()
    print(f"\n✅ Traversal completed! Total time taken: {end_time - start_time:.2f} seconds")
    print(json.dumps(repo_data, indent=4))
