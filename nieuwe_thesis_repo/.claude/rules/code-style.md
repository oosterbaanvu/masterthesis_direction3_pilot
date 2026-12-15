# Code style

The code should read as if one careful person wrote it by hand: short, plain and consistent. When the
repository already does something one way, do it that way. ruff (configured in pyproject.toml) checks part
of this after every edit; the rest is up to you.

## Comments

- Default: no comment. Comment only what the code cannot say: why, a domain fact, a source, a workaround.
  One plain sentence.
- Never narrate the code ("# Loop over the rules", "# Step 1: load the data", "# Return the result").
- No banner or section comments, no commented-out code, no TODO in committed code. To-dos go in
  docs/planning/stappenplan.md.

## Docstrings

- A script starts with a docstring of at most three lines: what it does, what it reads, what it writes.
- A function gets a one-line docstring only if its name and signature do not already say it all. No
  Args/Returns/Raises sections, no repeating the types.

## Type hints

- On the signatures of functions in src/ that other modules call. Not on local variables, not in tests;
  in scripts only where they help the reader.
- Built-in forms: list[str], dict[str, int], str | None. Never typing.List, Dict, Optional or Union, and no
  `from __future__ import annotations`.
- No TypedDict, Protocol, Generic, overload, cast or Any. ruff blocks these imports, and the future import
  above. If you think one is needed, ask me first.

## Structure

- Functions and plain data (dicts, tuples, DataFrames) first. A class only when several functions share
  state; a frozen dataclass when a record travels between modules.
- No abstract base classes, factories, registries, plugin systems, or config objects for a few values. No
  modules or classes called utils, helpers, manager, handler or processor.
- Solve the case at hand. A helper earns its place at its second caller; three similar lines are better
  than an early abstraction.
- No wrapper that only calls another function, no variable that is returned on the next line.
- Constants in UPPER_CASE at the top of the module. Paths come from src/dqrules/paths.py and are never
  written out in full elsewhere.

## Errors

- Let errors surface. Use try/except only for a specific exception that you handle in a specific way, for
  example a retry after HTTP 429. Never `except Exception`, never an except that passes.
- No checks for situations that cannot occur. Use assert for invariants that the results depend on.
- No silent defaults or fallbacks (`.get(key, 0)`, `or []`, a default model) where missing data is a bug.
  In research code a silent fallback ends up as a wrong number in the thesis.

## Output

- No emoji, no decorative output, no progress chatter. A script ends by printing what it wrote, with a few
  counts. Library code does not print.
- No argparse for a script without real options; constants at the top are enough.

## Names

- Use the thesis vocabulary: rule, sub-rule (a DQC assertion), taxonomy year, release, change notice,
  fact, filing, alert, planted error, answer key, baseline.
- Short and exact: `flagged`, `old_rule`, `notice`. Not `data`, `result`, `info`, `tmp`, `df2`, and no type
  in a name (`rules_list`, `rule_dict`).

## Tests

- Test what the numbers depend on: parsing, diffing, normalising, scoring, splitting, date filters. Not
  trivial getters.
- Small inline fixtures (a few lines of XULE or XBRL). No mocks of our own code.
- The test name states the behaviour: `test_find_replace_keeps_rule_when_name_has_no_successor`.

## Dependencies

- Standard library first, then what pyproject.toml already has. Ask before adding anything; pin exact
  versions.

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


def flag_rules(rules: dict[str, str], deprecated: set[str]) -> list[str]:
    """Rules whose code names a concept that the new taxonomy deprecates or removes."""
    return [rule_id for rule_id, code in rules.items() if deprecated & set(CONCEPT_NAME.findall(code))]
```

The first version is three times as long, hides a bug (`concept in code` also matches `AssetsCurrent`),
swallows every error and returns None where an empty list is the honest answer.
