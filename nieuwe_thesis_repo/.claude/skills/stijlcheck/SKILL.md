---
name: stijlcheck
description: Check uncommitted changes against the code, writing and research rules of this repository before a commit
disable-model-invocation: true
---

Review the changes that are not committed yet (`git diff HEAD` plus new untracked files), or the commit
range in $ARGUMENTS if one is given, against CLAUDE.md, .claude/rules/code-style.md and
.claude/rules/writing.md.

Look in particular for:

- comments that narrate the code, banner comments, commented-out code, TODOs
- docstrings with Args/Returns sections, or docstrings that repeat the signature
- typing imports, Any, cast, TypedDict, Protocol, annotations on local variables
- classes, wrappers, helpers or config objects that the task did not need
- broad or silent exception handling, defaults that hide missing data
- emoji or chatter in output, log lines, messages or documents
- answer keys, test data or the held-out error type reachable from a method under test
- numbers in documents without a traceable source

Report each finding as `file:line`, the rule it breaks and the smallest fix. Change nothing yourself. End
with one line: ready to commit, or not.
