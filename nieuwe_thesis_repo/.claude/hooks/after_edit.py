"""After Claude edits a file: ruff and the style check for Python, the style check for documents.
Exit code 2 hands the findings to Claude. Keep RUFF in step with the version in pyproject.toml."""

import json
import os
import subprocess
import sys
from pathlib import Path

RUFF = ["uvx", "--quiet", "ruff@0.17.7"]
PROJECT = Path(os.environ["CLAUDE_PROJECT_DIR"]).resolve()
CHECKED = {".py", ".md", ".tex"}


def run(command: list[str]) -> str:
    result = subprocess.run(command, capture_output=True, text=True, cwd=PROJECT, check=False)
    return (result.stdout + result.stderr).strip()


def main() -> int:
    path = Path(json.load(sys.stdin)["tool_input"]["file_path"]).resolve()
    if PROJECT not in path.parents or path.suffix not in CHECKED:
        return 0
    findings = []
    if path.suffix == ".py":
        findings.append(run([*RUFF, "check", "--fix", "--quiet", str(path)]))
        run([*RUFF, "format", "--quiet", str(path)])
    findings.append(run([sys.executable, str(PROJECT / "tools" / "check_style.py"), str(path)]))
    report = "\n".join(finding for finding in findings if finding)
    if report:
        print(report, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
