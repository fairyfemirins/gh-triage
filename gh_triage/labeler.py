import os
from github import Github
from dotenv import load_dotenv

load_dotenv()

def auto_label(repo_name):
    g = Github(os.getenv("GITHUB_TOKEN"))
    repo = g.get_repo(repo_name)
    issues = repo.get_issues(state="open")

    for issue in issues:
        if "bug" in issue.title.lower() or "error" in issue.title.lower():
            issue.add_to_labels("bug")
        elif "feature" in issue.title.lower() or "enhancement" in issue.title.lower():
            issue.add_to_labels("enhancement")
        elif "question" in issue.title.lower() or "help" in issue.title.lower():
            issue.add_to_labels("question")