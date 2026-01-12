import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

from backend.src.services.retrieval.readme_summarizer import ReadmeSummarizer
from backend.src.services.retrieval.technical_question_mapper import TechnicalQuestionMapper
from backend.src.services.retrieval.query_with_related_code_builder import QueryWithRelatedCodeBuilder
from backend.src.services.data_io.file_reader import FileReader
from backend.src.services.data_io.file_writer import FileWriter
from backend.src.services.llm.chatgpt_client import ChatGPTClient


class RepoAnalysisPipeline:
    """
    A pipeline class that orchestrates README summarization, technical question generation & mapping,
    and function call tree construction with related code extraction.
    """

    def __init__(
        self,
        repo_path: str,
        nodes_file_path: str,
        edge_json_path: str,
        node_code_json_path: str,
        prompts: dict,
        output_dir: str,
        response_output_dir: str 
    ):
        """
        Initializes the full repository analysis pipeline.

        Args:
            repo_path (str): Path to the target GitHub repository.
            nodes_file_path (str): Path to JSON containing function nodes.
            edge_json_path (str): Path to JSON containing function edges.
            node_code_json_path (str): Path to JSON containing function code blocks.
            prompts (dict): Dictionary of all prompt file paths.
            output_dir (str): Output directory to save intermediate and final results.
            response_output_dir (str): Directory to save final LLM responses.
        """
        self.repo_path = repo_path
        self.nodes_file_path = nodes_file_path
        self.edge_json_path = edge_json_path
        self.node_code_json_path = node_code_json_path
        self.output_dir = output_dir
        self.response_output_dir = response_output_dir 

        # Prompt paths
        self.readme_sys_prompt = FileReader.read_prompt_template_from_txt(prompts["readme_system"])
        self.readme_user_prompt = FileReader.read_prompt_template_from_txt(prompts["readme_user"])
        self.qmap_sys_prompt = FileReader.read_prompt_template_from_txt(prompts["question_system"])
        self.qmap_user_prompt = FileReader.read_prompt_template_from_txt(prompts["question_user"])
        self.response_sys_prompt = FileReader.read_prompt_template_from_txt(prompts["response_system"])
        self.response_user_prompt = FileReader.read_prompt_template_from_txt(prompts["response_user"])

        # Sub-components
        self.summarizer = ReadmeSummarizer(model_name="gpt-4o-mini", temperature=0.0)
        self.mapper = TechnicalQuestionMapper(model_name="gpt-4o-mini", temperature=0.0)
        self.query_builder = QueryWithRelatedCodeBuilder(edge_json_path, node_code_json_path)
        self.llm = ChatGPTClient(model_name="gpt-4o-mini", temperature=0.0) 

    def run_pipeline(self):
        """
        Runs the full analysis pipeline: summarization, question mapping, and query processing.
        """
        print("[Step 1] Summarizing README...")
        readme_summary = self.summarizer.summarize_readme(
            self.repo_path,
            self.readme_sys_prompt,
            self.readme_user_prompt
        )
        print(f"README Summary:\n{readme_summary}\n")

        print("[Step 2] Generating technical questions and mapping them to files...")
        question_map = self.mapper.generate_and_map_questions(
            readme_summary,
            self.nodes_file_path,
            self.qmap_sys_prompt,
            self.qmap_user_prompt,
            self.output_dir,
            file_name="questions_to_files_mapping.json"
        )

        if not question_map:
            raise RuntimeError("Failed to generate question-to-file mapping.")

        print("[Step 3] Building code call trees for each question...")
        all_results = []
        for i, (query, node_ids_list) in enumerate(question_map.items(), start=1):
            result = self.query_builder.process_query(query, node_ids_list)
            if result:
                filename = f"query_result_{i:02d}.json"
                output_file = os.path.join(self.output_dir, filename)
                self.query_builder.save_query_result_to_file(result, output_file)
                print(f"Saved result #{i}: {output_file}")
                all_results.append(result)
            else:
                print(f"Skipped query #{i} (no nodes found): {query}")

        print("[Step 4] Generating LLM-based explanations for all results...")
        self.generate_llm_response(all_results)

    def generate_llm_response(self, all_results: list):
        """
        Given a list of all query results, generate LLM-based algorithm explanations
        and save them into a single JSON report.
        """

        def format_call_tree_with_semantics(node_id: str, node_data: dict, level: int = 0) -> str:
            """
            Recursively format the call tree structure into a human-readable string with indentation.

            Args:
                node_id (str): The current node ID.
                node_data (dict): Dict with 'code' and possibly 'calls'.
                level (int): Current indentation level.

            Returns:
                str: Formatted multi-line string representing the tree.
            """
            indent = "  " * level
            lines = []

            # Function signature header
            lines.append(f"{indent}Function {node_id}:")
            lines.append(f"{indent}{'-' * 20}")

            # Clean code and indent properly
            code = node_data.get("code", "No code found").strip().replace("\t", "    ")
            lines.extend([f"{indent}{line}" for line in code.splitlines()])
            lines.append(f"{indent}{'-' * 20}")

            # Recursively add called functions
            calls = node_data.get("calls", {})
            if calls:
                lines.append(f"{indent}Calls:")
                for child_id, child_data in calls.items():
                    lines.append(format_call_tree_with_semantics(child_id, child_data, level + 1))

            return "\n".join(lines)

        # Accumulate LLM explanations here
        response_report = []

        for idx, result in enumerate(all_results, start=1):
            query = result.get("query")
            call_tree = result.get("call_tree", {})

            if not call_tree:
                explanation = "No call tree available for this query."
            else:
                # Convert the tree into readable structured code text
                formatted_code_text = "\n\n".join([
                    format_call_tree_with_semantics(root_id, root_data)
                    for root_id, root_data in call_tree.items()
                ])

                # Prepare prompt for LLM
                user_prompt = self.response_user_prompt.format(
                    query=query,
                    code_snippet=formatted_code_text
                )

                # LLM call
                try:
                    explanation = self.llm.handle_chat(self.response_sys_prompt, user_prompt)
                except Exception as e:
                    explanation = f"[Error] Failed to get explanation: {str(e)}"

            # Append result
            response_report.append({
                "query_id": idx,
                "query": query,
                "explanation": explanation
            })

        # Save full explanation report
        output_file = os.path.join(self.response_output_dir, "llm_explanation_report.json")
        FileWriter.write_json(response_report, output_file)
        print(f"[Step 4 Completed] Saved LLM explanation report to: {output_file}")


if __name__ == "__main__":
    prompts = {
        "readme_system": "backend/src/services/prompt/system_prompt/system_prompt_for_readme_summary.txt",
        "readme_user": "backend/src/services/prompt/user_prompt/user_prompt_template_for_readme_summary.txt",
        "question_system": "backend/src/services/prompt/system_prompt/system_prompt_for_question_file_mapping.txt",
        "question_user": "backend/src/services/prompt/user_prompt/user_prompt_template_for_question_file_mapping.txt",
        "response_system": "backend/src/services/prompt/system_prompt/system_prompt_for_llm_explanation.txt",
        "response_user": "backend/src/services/prompt/user_prompt/user_prompt_template_for_llm_explanation.txt"
    }

    # Run the pipeline
    pipeline = RepoAnalysisPipeline(
        repo_path='backend/data/git_repo/ragflow-main',
        nodes_file_path="backend/src/services/output/function_extraction/graphrag-main_dir_nodes.json",
        edge_json_path="backend/src/services/output/function_extraction/graphrag-main_dir_edges.json",
        node_code_json_path="backend/src/services/output/function_extraction/graphrag-main_dir.json",
        prompts=prompts,
        output_dir="backend/src/services/retrieval/mappings",
        response_output_dir="backend/src/services/retrieval/results"
    )

    pipeline.run_pipeline()