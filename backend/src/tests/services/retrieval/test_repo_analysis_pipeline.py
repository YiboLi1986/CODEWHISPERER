import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

import unittest

from backend.src.services.retrieval.repo_analysis_pipeline import RepoAnalysisPipeline

class TestRepoAnalysisPipeline(unittest.TestCase):
    def test_full_pipeline(self):
        prompts = {
            "readme_system": "backend/src/services/prompt/system_prompt/system_prompt_for_readme_summary.txt",
            "readme_user": "backend/src/services/prompt/user_prompt/user_prompt_template_for_readme_summary.txt",
            "question_system": "backend/src/services/prompt/system_prompt/system_prompt_for_question_file_mapping.txt",
            "question_user": "backend/src/services/prompt/user_prompt/user_prompt_template_for_question_file_mapping.txt",
            "response_system": "backend/src/services/prompt/system_prompt/system_prompt_for_llm_explanation.txt",
            "response_user": "backend/src/services/prompt/user_prompt/user_prompt_template_for_llm_explanation.txt"
        }

        pipeline = RepoAnalysisPipeline(
            repo_path='backend/data/git_repo/ragflow-main',
            nodes_file_path="backend/src/services/output/function_extraction/graphrag-main_dir_nodes.json",
            edge_json_path="backend/src/services/output/function_extraction/graphrag-main_dir_edges.json",
            node_code_json_path="backend/src/services/output/function_extraction/graphrag-main_dir.json",
            prompts=prompts,
            output_dir="backend/src/services/retrieval/mappings/query_result_outputs",
            response_output_dir="backend/src/services/retrieval/results"
        )

        pipeline.run_pipeline()

        expected_output = os.path.join("backend/src/services/retrieval/results", "llm_explanation_report.json")
        self.assertTrue(os.path.exists(expected_output), "LLM explanation report was not generated.")

if __name__ == "__main__":
    unittest.main()
