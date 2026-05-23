from setuptools import setup

setup(
    name="gh-triage",
    version="0.1.0",
    packages=["gh_triage"],
    install_requires=["gh", "click", "pygithub", "python-dotenv"],
    entry_points={"console_scripts": ["gh-triage=gh_triage.cli:main"]},
)