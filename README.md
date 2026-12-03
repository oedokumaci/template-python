<div align="center">

This is a template Python repository to start a fresh project with a default setup.

![Tests](https://github.com/oedokumaci/template-python/actions/workflows/tests.yml/badge.svg)
![Quality](https://github.com/oedokumaci/template-python/actions/workflows/quality.yml/badge.svg)
[![Checked with mypy](https://www.mypy-lang.org/static/mypy_badge.svg)](https://mypy-lang.org/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![pdm-managed](https://img.shields.io/badge/pdm-managed-blueviolet)](https://pdm.fming.dev)
![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

</div>

The project setup includes:

- Python >= 3.13
- Ubuntu, MacOS, Windows latest OS versions
- [PDM](https://pdm.fming.dev/latest/) for dependency management
- [GitHub Actions](https://github.com/features/actions) and [pre-commit](https://pre-commit.com/) for linting, formatting, CI/CD
  - [Black](https://black.readthedocs.io/en/stable/#) for code formatting
  - [Mypy](https://mypy.readthedocs.io/en/stable/) for static type checking
  - [Pytest](https://docs.pytest.org/) for testing
- [MIT](https://en.wikipedia.org/wiki/MIT_License) license
- The above badges of this README.md

# Getting Started

1. Install [Python](https://www.python.org/downloads/) 3.13 in your local machine. For MacOS use
```zsh
brew install python@3.13
```
2. Click on the `Use this template` button [at this page](https://github.com/oedokumaci/template-python) to create a new repository from this template (you must be logged in to GitHub to see the button).
3. Name your repository and click `Create repository from template`. If the repository name is more than one word, make sure to use -hyphens- instead of spaces or underscores.
4. Git clone the repository to your local machine.
5. Cd into the repository directory.
6. Install PDM or uv. Set your Git author name and email, using a GitHub noreply address if preferred.
7. Run the initializer and review the repository and author it displays.

```bash
python3 template_setup.py
```

Use `--user-name ACCOUNT` to override the GitHub account inferred from the origin remote. Use `--user-email ADDRESS` to override the package author email. Confirmation renames the package, adapts the README and ownership files, installs the locked development dependencies, and installs the pre-commit hook. Existing Git identity settings are preserved.

Review `git status` and `git diff` and commit the files you want to publish. Keep machine-specific settings in the ignored `config/config.yaml`. The app uses `config/example_config.yaml` until you create a local config.
