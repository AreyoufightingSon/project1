"""Git repository health inspection."""

import subprocess
from pathlib import Path


def run_git(path: Path, *args: str) -> str | None:
    """Run a Git command and return its output, or None on failure."""
    try:
        result = subprocess.run(
            ["git", "-C", str(path), *args],
            capture_output=True,
            text=True,
            check=True,
        )
        return result.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def inspect_repository(directory: str = ".") -> dict:
    """Inspect a directory and return a Git health report."""
    path = Path(directory).resolve()

    if not path.is_dir():
        return {"error": f"Directory does not exist: {path}"}

    root = run_git(path, "rev-parse", "--show-toplevel")
    if root is None:
        return {"error": f"Not a Git repository: {path}"}

    branch = run_git(path, "branch", "--show-current") or "Detached HEAD"
    status = run_git(path, "status", "--porcelain")
    remote = run_git(path, "remote", "get-url", "origin")
    commit = run_git(path, "log", "-1", "--format=%h %s")

    return {
        "repository": root,
        "branch": branch,
        "working_tree": "Clean" if status == "" else "Changes detected",
        "remote": remote or "No origin remote configured",
        "latest_commit": commit or "No commits yet",
    }
