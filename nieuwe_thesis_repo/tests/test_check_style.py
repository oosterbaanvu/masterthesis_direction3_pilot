from pathlib import Path
from textwrap import dedent

from check_style import prose_problems, python_problems


def messages(source, path="src/dqrules/example.py"):
    return [message for _, message in python_problems(dedent(source), Path(path))]


def test_one_line_docstring_and_why_comment_pass():
    source = '''
        import re

        # Whole names only: "Assets" must not match "AssetsCurrent".
        CONCEPT_NAME = re.compile(r"\\b[A-Z][A-Za-z0-9]*\\b")


        def flag_rules(rules: dict[str, str], outdated: set[str]) -> list[str]:
            """Rules whose code names a concept that the new taxonomy deprecates or removes."""
            return [rule_id for rule_id, code in rules.items() if outdated & set(CONCEPT_NAME.findall(code))]
    '''
    assert messages(source) == []


def test_multi_line_function_docstring_is_flagged():
    source = '''
        def flag_rules(rules):
            """Flag rules.

            The rules are checked one by one.
            """
    '''
    assert messages(source) == ["docstring longer than one line"]


def test_args_and_returns_sections_are_flagged():
    source = '''
        def flag_rules(rules):
            """Args: rules"""
    '''
    assert messages(source) == ["docstring with Args/Returns-style sections"]


def test_module_docstring_may_have_two_lines_but_not_three():
    assert messages('"""Builds the RQ1 tasks.\nWrites results/rq1/tasks.csv."""\n') == []
    assert messages('"""One.\nTwo.\nThree."""\n') == ["module docstring longer than two lines"]


def test_docstring_in_a_test_is_flagged():
    source = '''
        def test_flag_rules():
            """Checks that rules are flagged."""
    '''
    assert messages(source, path="tests/test_radar.py") == [
        "docstring in a test: the name of the test says what it checks"
    ]


def test_narrating_comment_banner_and_todo_are_flagged():
    source = """
        # Loop over the rules
        x = 1
        # ==========
        y = 2
        # TODO: handle EBA
    """
    assert messages(source) == [
        "comment narrates the code",
        "banner comment",
        "TODO in committed code: put it in docs/planning/stappenplan.md",
    ]


def test_two_comment_lines_pass_and_three_are_a_block():
    two = "# The 2025 taxonomy renamed this axis,\n# so both names are accepted.\nx = 1\n"
    three = "# One.\n# Two.\n# Three.\nx = 1\n"
    assert messages(two) == []
    assert messages(three) == ["comment block of three or more lines"]


def test_tool_directives_and_shebang_are_not_comments():
    assert messages("#!/usr/bin/env python\nimport os  # noqa: F401\n") == []


def test_dense_comments_are_flagged():
    source = "".join(f"value_{i} = {i}  # set value {i}\n" for i in range(30))
    assert messages(source) == ["30 comments on 30 lines of code: let names carry the meaning"]


def test_type_hint_on_a_local_variable_is_flagged():
    source = """
        def count(rules):
            flagged: list[str] = []
            return len(flagged)
    """
    assert messages(source) == ["type hint on a local variable"]


def test_type_hints_in_a_test_are_flagged():
    source = """
        def test_count(tmp_path: Path) -> None:
            assert tmp_path
    """
    assert messages(source, path="tests/test_count.py") == ["type hints in a test"]


def test_emoji_and_em_dash_are_flagged():
    assert messages('print("done \u2705")\n') == ["emoji or pictogram"]
    assert messages("x = 1  # one \u2014 two\n") == ["em dash: use a colon, a comma or a new sentence"]


def test_prose_flags_avoided_words_but_not_domain_terms():
    text = "We delve into the landscape.\nOther comprehensive income and the leverage ratio are reported.\n"
    assert prose_problems(text) == [(1, "avoided word 'delve'"), (1, "avoided word 'landscape'")]
