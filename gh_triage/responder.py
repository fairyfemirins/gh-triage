from github import Github

def auto_respond(repo_name):
    g = Github()
    repo = g.get_repo(repo_name)
    issues = repo.get_issues(state="open")

    for issue in issues:
        if "question" in [label.name for label in issue.labels]:
            issue.create_comment("Thanks for your question! We'll respond soon.")