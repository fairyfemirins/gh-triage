# gh-triage

**Autonomous GitHub issue triage CLI tool.**

## Features
- Auto-label issues (`bug`, `enhancement`, `question`, `documentation`).
- Auto-assign issues to team members.
- Auto-respond to common issue types.

## Installation
```bash
pip install -e .
```

## Usage
```bash
# Triage a specific issue
python -m gh_triage.cli triage <owner/repo> --issue-number 123

# Triage all open issues
python -m gh_triage.cli triage <owner/repo> --all
```

## Configuration
1. Create a `.env` file:
   ```bash
   GITHUB_TOKEN=your_github_token_here
   ```
2. Replace `your_github_token_here` with a [GitHub Personal Access Token](https://github.com/settings/tokens).

## License
MIT