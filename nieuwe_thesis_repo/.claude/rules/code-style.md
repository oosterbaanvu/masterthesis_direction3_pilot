# Code style

The code must read as if one careful person wrote it by hand: plain, short and consistent. Names and
structure carry the meaning, not docstrings or comments. When the repository already does something one
way, do it that way.

Two tools check this after every edit: ruff (configured in pyproject.toml) and tools/check_style.py, which
checks docstrings, comments, type hints, emoji and em dashes. Passing both is the minimum, not the goal.

## Docstrings

- No docstring by default. A good name and a clear signature come first.
- A function or class gets a docstring only when its name cannot carry the meaning, for example a unit,
  an ordering or what is left out. The docstring is then one line.
- Never Args, Returns, Raises or Examples sections, never a repeat of the signature and never a sentence
  that only restates the name ("Count the number of changed rules." on `count_changed_rules`).
- A script starts with a docstring of at most two lines: what it does, and what it reads and writes.
- Tests have no docstrings: the name of the test says what it checks.

## Comments

- No comment by default. A comment says what the code cannot say: why, a domain fact, a source or a
  workaround. One plain sentence, two lines at most.
- Write a comment as a statement ("Whole names only: ...", "The 2025 taxonomy renamed this axis."), never as
  an instruction that narrates the code ("# Loop over the rules", "# Create a dictionary for the rules",
  "# Step 1: load the data").
- No section comments ("# Constants", "# Helpers"), no banners, no commented-out code and no TODO. To-dos go
  in docs/planning/stappenplan.md.

## Type hints

- On the signatures of functions in src/ that other modules call. Not on local variables and not in tests;
  in scripts only where they help the reader.
- Built-in forms: list[str], dict[str, int], str | None. Never typing.List, Dict, Optional or Union, and no
  `from __future__ import annotations`.
- No TypedDict, Protocol, Generic, overload, cast or Any. ruff blocks these imports. Ask me first if you
  think one is needed.

## Readability

- A function does one thing and fits on one screen. Control flow stays flat: return early instead of
  nesting. ruff limits the complexity of a function.
- A comprehension for a simple map or filter; a loop when there is more than one condition or a nested
  loop.
- Name intermediate results instead of writing long pandas chains.
- Constants in UPPER_CASE at the top of the module. Paths come from src/dqrules/paths.py and are never
  written out in full elsewhere.

## Structure

- Functions and plain data (dicts, tuples, DataFrames) first. A class only when several functions share
  state; a frozen dataclass when a record travels between modules.
- No abstract base classes, factories, registries, plugin systems or config objects for a few values. No
  modules or classes called utils, helpers, manager, handler or processor.
- Solve the case at hand. A helper earns its place at its second caller; three similar lines are better
  than an early abstraction.
- No wrapper that only calls another function, and no variable that is returned on the next line.

## Errors

- Let errors surface. Use try/except only for a specific exception that you handle in a specific way, for
  example a retry after HTTP 429. Never `except Exception`, and never an except that passes.
- No checks for situations that cannot occur. Use assert for invariants that the results depend on.
- No silent defaults or fallbacks (`.get(key, 0)`, `or []`, a default model) where missing data is a bug.
  In research code a silent fallback ends up as a wrong number in the thesis.

## Output

- No emoji, no decorative output and no progress chatter. A script ends by printing what it wrote, with a
  few counts. Library code does not print.
- No argparse for a script without real options; constants at the top are enough.

## Names

- Use the vocabulary of the thesis (docs/terms.md): rule, sub-rule (a DQC assertion), taxonomy year,
  release, change notice, fact, filing, alert, planted error, answer key, baseline.
- Short and exact: `flagged`, `old_rule`, `notice`. Not `data`, `result`, `info`, `tmp` or `df2`, and no
  type in a name (`rules_list`, `rule_dict`).

## Tests

- Test what the numbers depend on: parsing, diffing, normalising, scoring, splitting and date filters. Not
  trivial getters.
- Small inline fixtures, such as a few lines of XULE or XBRL. No mocks of our own code.
- The name of a test states the behaviour: `test_find_replace_keeps_rule_when_name_has_no_successor`.
- Mark a test that takes more than a few seconds with `@pytest.mark.slow`.

## Dependencies

- The standard library first, then what pyproject.toml already has. Ask before adding anything, and pin
  exact versions.

## Example

Not like this:

```python
from typing import Dict, List, Optional


def find_affected_rules(rules: Dict[str, str], deprecated_concepts: List[str]) -> Optional[List[str]]:
    """
    Find rules that are affected by deprecated concepts.

    Args:
        rules (Dict[str, str]): A dictionary mapping rule IDs to rule code.
        deprecated_concepts (List[str]): A list of deprecated concept names.

    Returns:
        Optional[List[str]]: The affected rule IDs, or None if there are none.
    """
    # Initialize an empty list to store the affected rules
    affected_rules: List[str] = []
    try:
        # Iterate over each rule and check for deprecated concepts
        for rule_id, code in rules.items():
            for concept in deprecated_concepts:
                if concept in code:
                    affected_rules.append(rule_id)
                    break
    except Exception as e:
        print(f"❌ Error while checking rules: {e}")
        return None
    # Return the result
    return affected_rules if affected_rules else None
```

Like this:

```python
import re

# Whole names only: "Assets" must not match "AssetsCurrent".
CONCEPT_NAME = re.compile(r"\b[A-Z][A-Za-z0-9]*\b")


def flag_rules(rules: dict[str, str], outdated: set[str]) -> list[str]:
    return [rule_id for rule_id, code in rules.items() if outdated & set(CONCEPT_NAME.findall(code))]
```

The first version is more than three times as long, hides a bug (`concept in code` also matches
`AssetsCurrent`), swallows every error and returns None where an empty list is the honest answer. The
second needs no docstring: the names say what it does, and the one comment says why.
