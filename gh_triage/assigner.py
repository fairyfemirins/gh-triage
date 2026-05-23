from github import Github

def auto_assign(repo_name):
    g = Github()
    repo = g.get_repo(repo_name)
    issues = repo.get_issues(state="open", assignee="none")

    for issue in issues:
        if "bug" in [label.name for label in issue.labels]:
            issue.add_to_assignees("maintainer1")
        elif "enhancement" in [label.name for label in issue.labels]:
            issue.add_to_assignees("maintainer2")