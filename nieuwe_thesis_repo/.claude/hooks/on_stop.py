"""When Claude stops with uncommitted changes, run the checks and hand any failure back to Claude once.
stop_hook_active is true when Claude already continued because of this hook; Claude may then stop."""

import json
import os
import shlex
import subprocess
import sys
from pathlib import Path

PROJECT = Path(os.environ["CLAUDE_PROJECT_DIR"]).resolve()
INSTRUCTION = "The final checks fail. Fix this before you stop, or tell the user why it cannot be fixed now."
CHECKS = [
    ["uv", "run", "--quiet", "ruff", "check", "."],
    ["uv", "run", "--quiet", "ruff", "format", "--check", "."],
    ["uv", "run", "--quiet", "python", "tools/check_style.py"],
    ["uv", "run", "--quiet", "pytest", "-q", "-m", "not slow"],
]


def output(command: list[str]) -> tuple[int, str]:
    result = subprocess.run(command, capture_output=True, text=True, cwd=PROJECT, check=False)
    return result.returncode, (result.stdout + result.stderr).strip()


def main() -> int:
    if json.load(sys.stdin)["stop_hook_active"]:
        return 0
    _, changes = output(["git", "status", "--porcelain"])
    if not changes:
        return 0
    failures = []
    for command in CHECKS:
        code, text = output(command)
        if code != 0:
            failures.append(f"$ {shlex.join(command)}\n{text}")
    if not failures:
        return 0
    print(INSTRUCTION, *failures, sep="\n\n", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
