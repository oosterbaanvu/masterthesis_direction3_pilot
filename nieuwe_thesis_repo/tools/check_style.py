"""Checks the style rules that ruff cannot: docstrings, comments, type hints, emoji, em dashes and avoided words.
Usage: uv run python tools/check_style.py [path ...]. Without paths it checks the whole repository."""

import ast
import io
import re
import sys
import tokenize
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODE_FOLDERS = ["src", "scripts", "tests", "tools", ".claude/hooks"]
PROSE_PATTERNS = ["*.md", ".claude/**/*.md", "docs/**/*.md", "thesis/**/*.tex"]
SKIPPED = (".claude/rules/", "docs/planning/")

DEFINITIONS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
NOT_CODE = {tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.ENDMARKER}
SECTION = re.compile(
    r"^\s*(Args|Arguments|Parameters|Returns?|Yields?|Raises|Examples?|Attributes|Notes?):|:(param|returns?|rtype|raises)\b",
    re.MULTILINE,
)
FILLER = set(
    "a an the of to in on for from by with and or this that is are it its as at into all each given return returns "
    "function method".split()
)
VERBS = (
    "loop iterate return define import create make build get fetch load read open parse extract convert compute "
    "calculate count check validate verify ensure filter sort group merge combine add append update set save write "
    "store print call run apply handle process prepare generate use split remove drop keep skip"
).split()
# "Set of sub-rules" and "Run 3 failed" describe things; "Load data" and "Step 1: parse" narrate.
NARRATION = re.compile(rf"(step \d+:|note\b|initiali[sz]e|({'|'.join(VERBS)}) (?!of\b|\d))", re.IGNORECASE)
SECTION_TITLE = re.compile(
    r"(constants?|globals?|imports?|config(uration)?|setup|helpers?( functions)?|utilit(y|ies)( functions)?"
    r"|main( (function|execution|program|entry point))?|classes|functions|types)",
    re.IGNORECASE,
)
BANNER = re.compile(r"([=\-*#~_+])\1{2,}")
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
LATEX_COMMENT = re.compile(r"(?<!\\)%.*")
LATEX_MARKUP = re.compile(r"\\(begin|end)\{[^}]*\}|\[[^\]]*\]")
MAX_COMMENT_SHARE = 0.15
MIN_COMMENTS = 5


def docstring_problems(tree, in_tests):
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
        elif not is_module and restates_name(node.name, doc):
            problems.append((line, "docstring restates the name: drop it or say what the name cannot"))
    return problems


def restates_name(name, doc):
    named = {word.lower().removesuffix("s") for word in re.findall(r"[A-Z]?[a-z0-9]+", name)}
    words = {word.removesuffix("s") for word in re.findall(r"[a-z0-9]+", doc.lower()) if word not in FILLER}
    return len(words - named) <= 2 and len(words & named) >= min(2, len(named))


def comment_problems(source):
    tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    comments = [token for token in tokens if token.type == tokenize.COMMENT and is_prose(token.string)]
    problems = []
    for token in comments:
        message = comment_message(token.string)
        if message:
            problems.append((token.start[0], message))
    problems += block_problems(comments)
    code_lines = {token.start[0] for token in tokens if token.type not in NOT_CODE}
    if len(comments) >= MIN_COMMENTS and len(comments) > MAX_COMMENT_SHARE * len(code_lines):
        message = f"{len(comments)} comments on {len(code_lines)} lines of code: let names carry the meaning"
        problems.append((1, message))
    return problems


def is_prose(comment):
    return not comment.startswith("#!") and not DIRECTIVE.match(comment.lstrip("#").strip())


def comment_message(comment):
    text = comment.lstrip("#").strip()
    if BANNER.search(text) or SECTION_TITLE.fullmatch(text.rstrip(":")):
        return "section heading or banner in a comment"
    if TODO.match(text):
        return "TODO in committed code: put it in docs/planning/stappenplan.md"
    if NARRATION.match(text):
        return "comment narrates the code: state the reason instead"
    return None


def block_problems(comments):
    problems = []
    block_start, block_length, previous = 0, 0, 0
    for token in comments:
        line = token.start[0]
        if token.line[: token.start[1]].strip():
            continue
        if line == previous + 1:
            block_length += 1
        else:
            block_start, block_length = line, 1
        if block_length == 3:
            problems.append((block_start, "comment block of three or more lines"))
        previous = line
    return problems


def annotation_problems(tree, in_tests):
    functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)]
    local_hints = {
        node.lineno for function in functions for node in ast.walk(function) if isinstance(node, ast.AnnAssign)
    }
    problems = [(line, "type hint on a local variable") for line in sorted(local_hints)]
    if in_tests:
        problems += [(function.lineno, "type hints in a test") for function in functions if has_hints(function)]
    return problems


def has_hints(function):
    arguments = function.args
    parameters = [*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs, arguments.vararg, arguments.kwarg]
    return function.returns is not None or any(parameter and parameter.annotation for parameter in parameters)


def character_problems(text):
    problems = []
    for number, line in enumerate(text.splitlines(), start=1):
        if EMOJI.search(line):
            problems.append((number, "emoji or pictogram"))
        if EM_DASH in line:
            problems.append((number, "em dash: use a colon, a comma or a new sentence"))
    return problems


def prose_problems(text, latex):
    problems = character_problems(text)
    for number, line in enumerate(text.splitlines(), start=1):
        prose = LATEX_MARKUP.sub("", LATEX_COMMENT.sub("", line)) if latex else line
        problems += [(number, f"avoided word {match.group(0)!r}") for match in AVOIDED.finditer(prose)]
        if latex and "---" in prose:
            problems.append((number, "em dash: use a colon, a comma or a new sentence"))
    return sorted(problems)


def check_text(text, suffix, in_tests=False):
    if suffix != ".py":
        return prose_problems(text, latex=suffix == ".tex")
    try:
        tree = ast.parse(text)
    except SyntaxError as error:
        return [(error.lineno or 1, f"syntax error: {error.msg}")]
    return sorted(
        docstring_problems(tree, in_tests)
        + comment_problems(text)
        + annotation_problems(tree, in_tests)
        + character_problems(text)
    )


def repository_files():
    code = [*ROOT.glob("*.py"), *(path for folder in CODE_FOLDERS for path in (ROOT / folder).rglob("*.py"))]
    prose = [path for pattern in PROSE_PATTERNS for path in ROOT.glob(pattern)]
    return [path for path in code + prose if not path.relative_to(ROOT).as_posix().startswith(SKIPPED)]


def selected_files(arguments):
    known = repository_files()
    if not arguments:
        return known
    selected = []
    for argument in arguments:
        path = Path(argument).resolve()
        if not path.is_relative_to(ROOT):
            sys.exit(f"{argument} is outside the repository")
        selected += [file for file in known if file.is_relative_to(path)] if path.is_dir() else [path]
    return [path for path in selected if path in known]


def main():
    findings = []
    for path in sorted(set(selected_files(sys.argv[1:]))):
        relative = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8-sig")
        problems = check_text(text, path.suffix, in_tests=relative.parts[0] == "tests")
        findings += [f"{relative}:{line}: {message}" for line, message in problems]
    for finding in findings:
        print(finding)
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
