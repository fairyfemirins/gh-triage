# gh-triage

Autonomous GitHub issue triage CLI.

## Features
- Auto-label issues (`bug`, `enhancement`, `question`).
- Auto-assign issues based on labels.
- Auto-respond to common issue types.

## Installation
```bash
pip install gh-triage
```

## Usage
```bash
# Set GitHub token
echo "GITHUB_TOKEN=your_token_here" > .env

# Triage issues
gh-triage triage --repo owner/repo
```

## License
MIT