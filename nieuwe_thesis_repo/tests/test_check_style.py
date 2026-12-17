from textwrap import dedent

from check_style import check_text

NARRATES = "comment narrates the code: state the reason instead"
SECTION = "section heading or banner in a comment"


def messages(source, in_tests=False):
    return [message for _, message in check_text(dedent(source), ".py", in_tests)]


def test_why_comment_and_one_line_docstring_that_adds_meaning_pass():
    source = '''
        import re

        # Whole names only: "Assets" must not match "AssetsCurrent".
        CONCEPT_NAME = re.compile(r"\\b[A-Z][A-Za-z0-9]*\\b")


        def flag_rules(rules, outdated):
            """Rules whose code names a concept that the new taxonomy deprecates or removes."""
            return [rule_id for rule_id, code in rules.items() if outdated & set(CONCEPT_NAME.findall(code))]
    '''
    assert messages(source) == []


def test_multi_line_function_docstring_is_flagged():
    source = '''
        def flag_rules(rules):
            """Flag the rules that use outdated names.

            The rules are checked one by one.
            """
    '''
    assert messages(source) == ["docstring longer than one line"]


def test_docstring_that_restates_the_name_is_flagged():
    source = '''
        def count_changed_rules(rules):
            """Count the number of changed rules."""
    '''
    assert messages(source) == ["docstring restates the name: drop it or say what the name cannot"]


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
    assert messages(source, in_tests=True) == ["docstring in a test: the name of the test says what it checks"]


def test_comment_that_gives_an_instruction_is_flagged_but_a_noun_phrase_is_not():
    assert messages("# Create a dictionary to hold the rules\nrules = {}\n") == [NARRATES]
    assert messages("# Loop over the rules\nx = 1\n") == [NARRATES]
    assert messages("# Load data\nrules = {}\n") == [NARRATES]
    assert messages("# Step 1: parse the filing\nx = 1\n") == [NARRATES]
    assert messages("# Set of sub-rules that the 2025 clean-up touched.\nTOUCHED = set()\n") == []
    assert messages("# Step 2 of RQ1 updates each flagged rule.\nSTEP = 2\n") == []
    assert messages("# Run 3 failed on a timeout.\nRUN = 3\n") == []


def test_short_docstring_that_adds_a_unit_or_an_order_passes():
    source = '''
        def total_assets(filing):
            """In USD millions."""


        def rules_by_date(rules):
            """Oldest first."""
    '''
    assert messages(source) == []


def test_section_comments_and_banners_are_flagged():
    assert messages("# Constants\nX = 1\n") == [SECTION]
    assert messages("# --- Helpers ---\nX = 1\n") == [SECTION]
    assert messages("# ==========\nX = 1\n") == [SECTION]


def test_todo_is_flagged():
    assert messages("# TODO: handle EBA\nX = 1\n") == ["TODO in committed code: put it in docs/planning/stappenplan.md"]


def test_two_comment_lines_pass_and_three_are_a_block():
    code = "".join(f"x{i} = {i}\n" for i in range(20))
    two = "# The 2025 taxonomy renamed this axis,\n# so both names are accepted.\n" + code
    three = "# One.\n# Two.\n# Three.\n" + code
    assert messages(two) == []
    assert messages(three) == ["comment block of three or more lines"]


def test_tool_directives_and_shebang_are_not_comments():
    assert messages("#!/usr/bin/env python\nimport os  # noqa: F401\n") == []


def test_dense_comments_are_flagged_but_two_comments_in_a_small_file_are_not():
    dense = "".join(f"value_{i} = {i}  # value {i}\n" for i in range(10))
    assert messages(dense) == ["10 comments on 10 lines of code: let names carry the meaning"]
    assert messages("# Whole names only.\nA = 1\n# The DQC rounds to the reported decimals.\nB = 2\n") == []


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
    assert messages(source, in_tests=True) == ["type hints in a test"]


def test_emoji_and_em_dash_are_flagged():
    assert messages('print("done \u2705")\n') == ["emoji or pictogram"]
    assert messages("x = 1  # one \u2014 two\n") == ["em dash: use a colon, a comma or a new sentence"]


def test_syntax_error_is_reported_as_a_finding():
    [(line, message)] = check_text("def broken(:\n", ".py")
    assert line == 1
    assert message.startswith("syntax error")


def test_prose_flags_avoided_words_but_not_domain_terms():
    text = "We delve into the landscape.\nOther comprehensive income and the leverage ratio are reported.\n"
    assert check_text(text, ".md") == [(1, "avoided word 'delve'"), (1, "avoided word 'landscape'")]


def test_latex_em_dash_is_flagged_outside_comments():
    text = "Rules --- old and new.\n% a --- comment\nRanges such as 2023--2026.\n"
    assert check_text(text, ".tex") == [(1, "em dash: use a colon, a comma or a new sentence")]


def test_latex_environments_and_options_are_not_prose_but_an_escaped_percent_is():
    text = "\\begin{landscape}\n\\usepackage[landscape]{geometry}\nUp 5\\% --- in 2026.\n"
    assert check_text(text, ".tex") == [(3, "em dash: use a colon, a comma or a new sentence")]
