#!/usr/bin/env python3
from setuptools import setup, find_packages

setup(
    name="gh-triage",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "click>=8.0",
        "pyyaml>=6.0",
        "requests>=2.31.0",
        "python-dotenv>=1.0.0",
    ],
    entry_points={
        "console_scripts": [
            "gh-triage=gh_triage.cli:cli",
        ],
    },
    author="Femirins",
    description="Autonomous GitHub issue triage CLI tool",
    license="MIT",
)