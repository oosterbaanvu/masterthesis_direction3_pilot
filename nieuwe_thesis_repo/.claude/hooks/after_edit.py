"""After Claude edits a file: ruff and the style check for Python, the style check for documents.
Exit code 2 hands the findings to Claude. ruff runs in the version that pyproject.toml pins."""

import json
import os
import subprocess
import sys
import tomllib
from pathlib import Path

PROJECT = Path(os.environ["CLAUDE_PROJECT_DIR"]).resolve()
CHECKED = {".py", ".md", ".tex"}


def pinned_ruff():
    dev = tomllib.loads((PROJECT / "pyproject.toml").read_text(encoding="utf-8"))["dependency-groups"]["dev"]
    version = next(spec.removeprefix("ruff==") for spec in dev if spec.startswith("ruff=="))
    return ["uvx", "--quiet", f"ruff@{version}"]


def run(command):
    completed = subprocess.run(
        command, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=PROJECT, check=False
    )
    return (completed.stdout + completed.stderr).strip()


def main():
    path = Path(json.load(sys.stdin.buffer)["tool_input"]["file_path"]).resolve()
    if PROJECT not in path.parents or path.suffix not in CHECKED:
        return 0
    findings = []
    if path.suffix == ".py":
        ruff = pinned_ruff()
        run([*ruff, "format", "--quiet", str(path)])
        # An import added before the code that uses it must survive, with its noqa; CI reports unused imports.
        findings.append(run([*ruff, "check", "--fix", "--quiet", "--ignore", "F401,RUF100", str(path)]))
        run([*ruff, "format", "--quiet", str(path)])
    findings.append(run([sys.executable, str(PROJECT / "tools" / "check_style.py"), str(path)]))
    report = "\n".join(finding for finding in findings if finding)
    if report:
        print(report, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
