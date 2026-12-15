---
name: controle
description: Final check of changed files against the rules of this repository. Run it at the end of every task that changed files, and whenever the user asks for a check.
---

Run the final check on the changes that are not committed yet, or on the commit range in $ARGUMENTS.

1. Run the checks from the repository root and fix what fails: `uv run ruff check .`,
   `uv run ruff format --check .`, `uv run python tools/check_style.py` and `uv run pytest -q`.
2. Ask the reviewer subagent for an independent review. Give it the task in the user's words and the list
   of changed files, but not your own assessment: it should judge the work without it.
3. Fix each finding that breaks a clear rule. Bring findings that need a decision to the user. After a fix,
   run step 1 again.
4. End your reply with a short section "Controle": the checks and their results, the findings of the
   reviewer and what you did with each, and what is still open or unverified.
