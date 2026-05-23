import os
import requests
from typing import Dict, List, Optional
from dotenv import load_dotenv

load_dotenv()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")


def auto_label_issue(issue: Dict) -> List[str]:
    """Auto-label an issue based on title/body using keyword matching."""
    title = issue.get("title", "").lower()
    body = issue.get("body", "").lower()
    labels = []

    if "bug" in title or "error" in title or "fix" in title:
        labels.append("bug")
    if "feature" in title or "request" in title or "add" in title:
        labels.append("enhancement")
    if "question" in title or "help" in title or "how" in body:
        labels.append("question")
    if "documentation" in title or "docs" in title:
        labels.append("documentation")

    return labels or ["triage"]


def auto_assign_issue(repo: str, issue: Dict) -> Optional[str]:
    """Auto-assign an issue based on historical activity."""
    # TODO: Fetch recent assignees via GitHub API
    return "femirins"  # Fallback


def auto_respond_issue(issue: Dict) -> str:
    """Auto-respond to common issue types."""
    title = issue.get("title", "").lower()
    body = issue.get("body", "").lower()

    if "question" in title or "how" in title or "help" in title or "forgot" in body:
        return "Thanks for your question! We'll respond soon."
    elif "bug" in title or "error" in title or "fix" in title:
        return "Thanks for reporting this bug! We'll investigate."
    else:
        return "Thanks for opening this issue! We'll triage it shortly."


def fetch_github_issues(repo: str, state: str = "open") -> List[Dict]:
    """Fetch GitHub issues via API."""
    url = f"https://api.github.com/repos/{repo}/issues?state={state}"
    headers = {"Authorization": f"token {GITHUB_TOKEN}"}
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()