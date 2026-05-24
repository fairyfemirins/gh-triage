import os
from github import Github
from dotenv import load_dotenv
from rich.console import Console
from rich.table import Table

load_dotenv()
console = Console()

def classify_issue(title: str, body: str) -> str:
    """Classify an issue based on title and body."""
    text = f"{title}. {body}".lower()
    if "bug" in text or "error" in text or "crash" in text:
        return "bug"
    elif "feature" in text or "enhancement" in text or "add" in text:
        return "enhancement"
    elif "question" in text or "how to" in text or "help" in text:
        return "question"
    else:
        return "invalid"

def triage_repo(repo_name: str):
    """Triage issues for a GitHub repository."""
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        console.print("[red]Error: GITHUB_TOKEN not set in .env file.[/red]")
        return

    g = Github(token)
    try:
        repo = g.get_repo(repo_name)
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        return

    issues = repo.get_issues(state="open")
    table = Table(title=f"Triage Report for {repo_name}")
    table.add_column("Issue #", style="cyan")
    table.add_column("Title", style="magenta")
    table.add_column("Classification", style="green")
    table.add_column("Labels Added", style="blue")

    for issue in issues:
        if issue.pull_request:
            continue  # Skip PRs
        classification = classify_issue(issue.title, issue.body or "")
        issue.add_to_labels(classification)
        table.add_row(
            str(issue.number),
            issue.title,
            classification,
            classification,
        )
        issue.create_comment(f"Triage: This issue has been classified as `{classification}`.")

    console.print(table)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Autonomously triage GitHub issues.")
    parser.add_argument("--repo", required=True, help="GitHub repository in format owner/repo")
    args = parser.parse_args()
    triage_repo(args.repo)