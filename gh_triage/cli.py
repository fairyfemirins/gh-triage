import click
from gh_triage.labeler import auto_label
from gh_triage.assigner import auto_assign
from gh_triage.responder import auto_respond

@click.group()
def main():
    """Autonomous GitHub issue triage CLI."""
    pass

@main.command()
@click.option("--repo", required=True, help="GitHub repo (e.g., 'owner/repo')")
def triage(repo):
    """Triage all open issues in a repo."""
    auto_label(repo)
    auto_assign(repo)
    auto_respond(repo)
    click.echo("Triage complete!")

if __name__ == "__main__":
    main()