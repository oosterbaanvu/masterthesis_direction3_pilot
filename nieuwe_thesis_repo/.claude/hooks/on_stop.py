"""When Claude stops with uncommitted changes, run the checks and hand any failure back to Claude once.
stop_hook_active is true when Claude already continued because of this hook; Claude may then stop."""

import json
import os
import shlex
import subprocess
import sys
from pathlib import Path

PROJECT = Path(os.environ["CLAUDE_PROJECT_DIR"]).resolve()
INSTRUCTION = (
    "The checks fail. If you stopped to wait for the user, change nothing and list what fails in one line. "
    "Otherwise fix what fails in files that you changed in this task, and report anything else unchanged."
)
CHECKS = [
    ["uv", "run", "--locked", "--quiet", "ruff", "check", "."],
    ["uv", "run", "--locked", "--quiet", "ruff", "format", "--check", "."],
    ["uv", "run", "--locked", "--quiet", "python", "tools/check_style.py"],
    ["uv", "run", "--locked", "--quiet", "pytest", "-q", "-m", "not slow"],
]


def run(command, check):
    return subprocess.run(
        command, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=PROJECT, check=check
    )


def main():
    if json.load(sys.stdin.buffer)["stop_hook_active"]:
        return 0
    if not run(["git", "status", "--porcelain"], check=True).stdout.strip():
        return 0
    failures = []
    for command in CHECKS:
        completed = run(command, check=False)
        if completed.returncode != 0:
            failures.append(f"$ {shlex.join(command)}\n{completed.stdout}{completed.stderr}".strip())
    if not failures:
        return 0
    print(INSTRUCTION, *failures, sep="\n\n", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
