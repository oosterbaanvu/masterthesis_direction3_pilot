#!/usr/bin/env bash
# Runs after Claude edits or writes a file. Python files are linted and formatted with the ruff version
# pinned in pyproject.toml (keep the two in step). Exit code 2 hands the remaining findings to Claude.

for tool in jq uvx; do
    command -v "$tool" >/dev/null || { echo "ruff hook: $tool not found" >&2; exit 1; }
done

file=$(jq -r '.tool_input.file_path // empty')
[[ $file == *.py ]] || exit 0

findings=$(uvx --quiet ruff@0.17.7 check --fix --quiet "$file")
status=$?
uvx --quiet ruff@0.17.7 format --quiet "$file"
if [[ $status -ne 0 ]]; then
    echo "$findings" >&2
    exit 2
fi
