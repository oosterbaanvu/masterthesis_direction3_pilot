"""Checks the style rules that ruff cannot: docstrings, comments, type hints, emoji, em dashes and avoided words.
Usage: uv run python tools/check_style.py [file ...]. Without files it checks the whole repository."""

import ast
import io
import re
import sys
import tokenize
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODE_FOLDERS = ["src", "scripts", "tests", "tools", ".claude/hooks"]
PROSE_PATTERNS = ["*.md", "docs/**/*.md", "thesis/**/*.tex"]
SKIPPED = ("CLAUDE.md", ".claude/agents/", ".claude/rules/", ".claude/skills/", "docs/planning/", "docs/reference/")

DEFINITIONS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
NOT_CODE = {tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.ENDMARKER}
SECTION = re.compile(
    r"^\s*(Args|Arguments|Parameters|Returns?|Yields?|Raises|Examples?|Attributes|Notes?):|:(param|returns?|rtype|raises)\b",
    re.MULTILINE,
)
NARRATION = re.compile(r"(step \d|initiali[sz]e|iterate|loop (over|through)|return|define|import)\b", re.IGNORECASE)
BANNER = re.compile(r"([=\-*#~_+])\1{3,}")
DIRECTIVE = re.compile(r"(noqa|type:|pragma|fmt:|ruff:)")
TODO = re.compile(r"(todo|fixme|xxx)\b", re.IGNORECASE)
EMOJI = re.compile("[\u2600-\u27bf\u2b00-\u2bff\ufe0f\U0001f300-\U0001faff]")
EM_DASH = "\u2014"
# Domain terms stay allowed: "comprehensive income" and "leverage ratio" are accounting terms.
AVOIDED = re.compile(
    r"\b(delve\w*|crucial\w*|pivotal|seamless\w*|landscape|realm|notably|furthermore|moreover|tapestry|intricate\w*"
    r"|showcas\w*|paramount|utili[sz]\w*|holistic\w*|it is important to note|plays? an? (key|crucial|pivotal) role)\b",
    re.IGNORECASE,
)
MAX_COMMENT_SHARE = 0.15
MIN_CODE_LINES = 30


def docstring_problems(tree: ast.Module, in_tests: bool) -> list[tuple[int, str]]:
    problems = []
    for node in [tree, *(node for node in ast.walk(tree) if isinstance(node, DEFINITIONS))]:
        doc = ast.get_docstring(node)
        if doc is None:
            continue
        line = node.body[0].lineno
        length = sum(1 for text in doc.splitlines() if text.strip())
        is_module = isinstance(node, ast.Module)
        if SECTION.search(doc):
            problems.append((line, "docstring with Args/Returns-style sections"))
        elif in_tests and not is_module:
            problems.append((line, "docstring in a test: the name of the test says what it checks"))
        elif is_module and length > 2:
            problems.append((line, "module docstring longer than two lines"))
        elif not is_module and length > 1:
            problems.append((line, "docstring longer than one line"))
    return problems


def comment_problems(source: str) -> list[tuple[int, str]]:
    tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    comments = [
        token
        for token in tokens
        if token.type == tokenize.COMMENT
        and not token.string.startswith("#!")
        and not DIRECTIVE.match(token.string.lstrip("#").strip())
    ]
    problems = []
    block_start, block_length, previous = 0, 0, 0
    for token in comments:
        line = token.start[0]
        text = token.string.lstrip("#").strip()
        if BANNER.search(text):
            problems.append((line, "banner comment"))
        elif TODO.match(text):
            problems.append((line, "TODO in committed code: put it in docs/planning/stappenplan.md"))
        elif NARRATION.match(text):
            problems.append((line, "comment narrates the code"))
        if token.line[: token.start[1]].strip():
            continue
        if line == previous + 1:
            block_length += 1
        else:
            block_start, block_length = line, 1
        if block_length == 3:
            problems.append((block_start, "comment block of three or more lines"))
        previous = line
    code_lines = {token.start[0] for token in tokens if token.type not in NOT_CODE}
    if len(code_lines) >= MIN_CODE_LINES and len(comments) > MAX_COMMENT_SHARE * len(code_lines):
        problems.append(
            (1, f"{len(comments)} comments on {len(code_lines)} lines of code: let names carry the meaning")
        )
    return problems


def annotation_problems(tree: ast.Module, in_tests: bool) -> list[tuple[int, str]]:
    functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)]
    local_hints = {
        node.lineno for function in functions for node in ast.walk(function) if isinstance(node, ast.AnnAssign)
    }
    problems = [(line, "type hint on a local variable") for line in sorted(local_hints)]
    if in_tests:
        problems += [(function.lineno, "type hints in a test") for function in functions if has_hints(function)]
    return problems


def has_hints(function: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    arguments = function.args
    every = [*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs, arguments.vararg, arguments.kwarg]
    return function.returns is not None or any(argument and argument.annotation for argument in every)


def character_problems(text: str) -> list[tuple[int, str]]:
    problems = []
    for number, line in enumerate(text.splitlines(), start=1):
        if EMOJI.search(line):
            problems.append((number, "emoji or pictogram"))
        if EM_DASH in line:
            problems.append((number, "em dash: use a colon, a comma or a new sentence"))
    return problems


def python_problems(source: str, path: Path) -> list[tuple[int, str]]:
    tree = ast.parse(source)
    in_tests = "tests" in path.parts
    return sorted(
        docstring_problems(tree, in_tests)
        + comment_problems(source)
        + annotation_problems(tree, in_tests)
        + character_problems(source)
    )


def prose_problems(text: str) -> list[tuple[int, str]]:
    problems = character_problems(text)
    for number, line in enumerate(text.splitlines(), start=1):
        problems += [(number, f"avoided word {match.group(0)!r}") for match in AVOIDED.finditer(line)]
    return sorted(problems)


def is_checked(path: Path) -> bool:
    relative = path.relative_to(ROOT).as_posix()
    return path.suffix in {".py", ".md", ".tex"} and not relative.startswith(SKIPPED)


def repository_files() -> list[Path]:
    code = [path for folder in CODE_FOLDERS for path in (ROOT / folder).rglob("*.py")]
    prose = [path for pattern in PROSE_PATTERNS for path in ROOT.glob(pattern)]
    return code + prose


def main() -> int:
    paths = [Path(argument).resolve() for argument in sys.argv[1:]] or repository_files()
    findings = []
    for path in sorted(path for path in set(paths) if is_checked(path)):
        text = path.read_text(encoding="utf-8")
        problems = python_problems(text, path) if path.suffix == ".py" else prose_problems(text)
        findings += [f"{path.relative_to(ROOT)}:{line}: {message}" for line, message in problems]
    for finding in findings:
        print(finding)
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
