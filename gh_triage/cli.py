import click
from gh_triage.triage import auto_label_issue, auto_assign_issue, auto_respond_issue

@click.group()
def cli():
    """Autonomous GitHub issue triage tool."""
    pass

@cli.command()
@click.argument("repo", type=str)
@click.option("--issue-number", type=int, help="Specific issue number to triage.")
@click.option("--all", is_flag=True, help="Triage all open issues.")
def triage(repo, issue_number, all):
    """Auto-label, auto-assign, and auto-respond to GitHub issues."""
    if issue_number:
        issue = {"number": issue_number, "title": "", "body": ""}
        labels = auto_label_issue(issue)
        assignee = auto_assign_issue(repo, issue)
        response = auto_respond_issue(issue)
        click.echo(f"Issue #{issue_number}: Labels={labels}, Assignee={assignee}, Response={response}")
    elif all:
        click.echo(f"Triage all open issues in {repo}...")
        # TODO: Fetch all open issues via GitHub API
    else:
        click.echo("Error: Specify --issue-number or --all.")

if __name__ == "__main__":
    cli()