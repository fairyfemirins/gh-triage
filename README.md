# gh-triage

Autonomously triage GitHub issues for small repositories or personal projects.

## Features
- Fetches open issues from a GitHub repository.
- Classifies issues as `bug`, `enhancement`, `question`, or `invalid`.
- Labels issues and posts a summary comment.
- Outputs a CLI report for review.

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
python gh_triage.py --repo owner/repo
```

## Environment Variables
Create a `.env` file with your GitHub token:
```
GITHUB_TOKEN=your_github_token_here
```

## License
MIT