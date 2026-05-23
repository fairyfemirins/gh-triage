import pytest
from unittest.mock import MagicMock, patch
from gh_triage.labeler import auto_label

@patch("gh_triage.labeler.Github")
def test_auto_label(mock_github):
    mock_issue = MagicMock()
    mock_issue.title = "Bug: Fix crash on startup"
    mock_issue.labels = []
    mock_issue.add_to_labels = MagicMock()
    mock_repo = MagicMock()
    mock_repo.get_issues.return_value = [mock_issue]
    mock_github.return_value.get_repo.return_value = mock_repo

    auto_label("owner/repo")
    mock_issue.add_to_labels.assert_called_with("bug")