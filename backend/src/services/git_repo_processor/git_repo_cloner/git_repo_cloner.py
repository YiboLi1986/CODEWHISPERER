import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..')))

import git
from git import Repo
from typing import List

class GitRepoCloner:
    def __init__(self, git_links: List[str], local_path: str) -> None:
        """
        Initializes the GitRepoCloner object.

        Args:
            git_links (List[str]): List of Git repository URLs to be cloned.
            local_path (str): The local directory path where the repositories will be cloned.
        """
        self.git_links = git_links
        self.local_path = local_path

        # Ensure the local path exists
        if not os.path.exists(local_path):
            os.makedirs(local_path)

    def clone_repos(self) -> None:
        """
        Iterates over git_links and clones each repository to the specified path.
        """
        for link in self.git_links:
            repo_name = link.split('/')[-1].replace('.git', '')
            clone_path = os.path.join(self.local_path, repo_name)

            try:
                print(f"Cloning {link} into {clone_path}...")
                Repo.clone_from(link, clone_path)
                print(f"Successfully cloned {repo_name}!")
            except git.GitCommandError as e:
                print(f"Failed to clone {repo_name}: {e}")

    def list_cloned_repos(self) -> None:
        """
        Lists all repositories that have been cloned to the local path.
        """
        cloned_repos = os.listdir(self.local_path)
        print("Cloned repositories:")
        for repo in cloned_repos:
            print(f"- {repo}")


if __name__ == "__main__":
    '''
    git_links = [
        "https://github.com/microsoft/graphrag.git",
        "https://github.com/infiniflow/ragflow.git"
    ]
    '''
    git_links = [
        "https://github.com/HKUDS/LightRAG.git"
    ]

    local_path = "backend\\data\\git_repo"

    cloner = GitRepoCloner(git_links, local_path)
    cloner.clone_repos()
    cloner.list_cloned_repos()
