"""Initialize a personal copy of this project template."""

import argparse
import json
import keyword
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def git_value(*arguments: str) -> str:
    """Read optional Git metadata without changing the repository."""
    result = subprocess.run(
        ["git", *arguments], cwd=ROOT, capture_output=True, text=True, check=False
    )
    return result.stdout.strip() if result.returncode == 0 else ""


def initialize(owner: str, author: str, email: str, project: str) -> None:
    """Apply the substitutions and restore the source files if installation fails."""
    package = project.replace("-", "_")
    source = ROOT / "src/template_python"
    destination = source.with_name(package)
    if destination != source and destination.exists():
        raise ValueError(f"{destination} already exists")

    pdm = ["pdm"] if shutil.which("pdm") else ["uvx", "--from", "pdm==2.29.8", "pdm"]
    subprocess.run([*pdm, "--version"], cwd=ROOT, check=True)

    readme = ROOT / "README.md"
    template_readme = ROOT / "README_main.md"
    manifest = ROOT / "pyproject.toml"
    files = [
        *source.rglob("*.py"),
        *(ROOT / "tests").rglob("*.py"),
        ROOT / "Makefile",
        ROOT / "Dockerfile",
        ROOT / ".github/CODEOWNERS",
        ROOT / ".github/auto_assign.yml",
        template_readme,
        readme,
        manifest,
    ]
    original = {path: path.read_bytes() for path in files}
    changes = {}
    for path in files:
        text = original[template_readme if path == readme else path].decode("utf-8")
        text = text.replace("template-python", project).replace(
            "template_python", package
        )
        if path in (
            readme,
            ROOT / ".github/CODEOWNERS",
            ROOT / ".github/auto_assign.yml",
        ):
            text = text.replace("oedokumaci", owner)
        if path == manifest:
            authors = {"name": author, "email": email}
            entry = ", ".join(
                f"{key} = {json.dumps(value, ensure_ascii=False)}"
                for key, value in authors.items()
            )
            newline = "\r\n" if "\r\n" in text else "\n"
            text = text.replace(
                "[project]", f"[project]{newline}authors = [{{{entry}}}]", 1
            )
        if path != template_readme and text.encode("utf-8") != original[path]:
            changes[path] = text

    moved = False
    try:
        for path, text in changes.items():
            path.write_bytes(text.encode("utf-8"))
        if source != destination:
            source.rename(destination)
            moved = True
        subprocess.run([*pdm, "lock", "--check"], cwd=ROOT, check=True)
        subprocess.run([*pdm, "sync", "-G", ":all"], cwd=ROOT, check=True)
        subprocess.run([*pdm, "run", "pre-commit", "install"], cwd=ROOT, check=True)
        template_readme.unlink()
        Path(__file__).unlink()
    except BaseException:
        if moved:
            destination.rename(source)
        for path in [*changes, template_readme]:
            path.write_bytes(original[path])
        raise


def main() -> int:
    """Read project details, confirm them, and initialize the checkout."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--user-name", help="GitHub account for repository links")
    parser.add_argument("--user-email", help="Email to include in package metadata")
    args = parser.parse_args()
    if (
        not shutil.which("git")
        or Path(git_value("rev-parse", "--show-toplevel")) != ROOT
    ):
        parser.error("run this script from a Git repository created from the template")
    if not (shutil.which("pdm") or shutil.which("uvx")):
        parser.error("install PDM or uv before initializing the project")

    project = ROOT.name
    if not re.fullmatch(
        r"[a-zA-Z][a-zA-Z0-9]*(?:[-_][a-zA-Z0-9]+)*", project
    ) or keyword.iskeyword(project.replace("-", "_")):
        parser.error("the directory name must be usable as a Python package name")

    remote = git_value("remote", "get-url", "origin")
    account = re.search(r"github\.com[:/]([A-Za-z0-9-]+)/[^/]+/?$", remote)
    owner = args.user_name or (account.group(1) if account else "")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", owner):
        parser.error("supply the GitHub account with --user-name")
    author = git_value("config", "user.name") or owner
    email = args.user_email or git_value("config", "user.email")
    if not email:
        parser.error(
            "set a Git email or pass --user-email (a GitHub noreply address works)"
        )

    print(f"Project: {owner}/{project}\nPackage author: {author} <{email}>")
    if input(
        "Initialize this checkout with those details? [y/N] "
    ).strip().lower() not in {"y", "yes"}:
        return 0
    initialize(owner, author, email, project)
    print("Setup complete. Review git status and git diff before committing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
