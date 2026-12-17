# CLAUDE.md

MSc Artificial Intelligence thesis at the University of Groningen, carried out at Avanade with Rabobank
(November 2026 to July 2027). The thesis asks three questions. Can language models keep financial data
validation rules up to date when a reporting standard changes (RQ1)? Do generated rules catch errors that
the expert rules miss, within a fixed alert budget (RQ2)? Do both hold up on real reports over time (RQ3)?
All data is public: XBRL US DQC rules, FASB US GAAP taxonomies, EBA validation rules and SEC EDGAR filings.

- Talk to me in Dutch. Everything in the repository is in English with British spelling, except
  docs/planning/.
- The plan and the to-do list are in docs/planning/stappenplan.md. If I start a session without a task,
  read it and propose the next open item.
- The evaluation protocol is docs/protocol.md; the research logbook is docs/logbook.md.
- Code style: .claude/rules/code-style.md. Writing style: .claude/rules/writing.md. Terms: docs/terms.md.
- My two proposals are the gold standard for writing and the reference for terms and study design.
  writing.md describes how they are written, with excerpts. They are not in the repository because they
  contain personal data; ask me for them when you need the full text.
- The pilot repository (oosterbaanvu/masterthesis_direction3_pilot) is background. When a pilot script
  solved a problem, rewrite that part here, cleanly and with tests. Do not copy files over.

## Layout

```
src/dqrules/      library code; scripts import from here
scripts/          one entry point per experiment step, numbered: rq1_01_build_tasks.py, rq1_02_...
tests/            pytest
tools/            repository checks: check_style.py, used by the hooks and by CI
prompts/          prompt templates as text files, versioned like code
results/<exp>/    outputs written by scripts; committed when small (under 5 MB per file)
data/             downloads, model weights and large intermediates; never committed
manifests/        one row per download: URL, retrieval date, SHA256 and version
docs/             protocol.md, logbook.md, terms.md and planning/
thesis/           LaTeX source of the thesis
```

Create a folder when its first file is needed, not before.

## Commands

```
uv sync                                              # install (Python 3.12)
uv run pytest                                        # tests
uv run ruff check --fix . && uv run ruff format .    # lint and format
uv run python tools/check_style.py                   # docstrings, comments, type hints, word choice
```

After every edit, a hook runs ruff and the style check on the file and reports what is left. Fix that
before you continue.

## How we work

- One small task at a time. For anything larger than a single function, first say in a few lines what you
  will change and in which files, and wait for my OK.
- Also wait for my OK before you touch docs/protocol.md, data splits, evaluation code, frozen prompts or
  anything in results/.
- Change only what the task needs: no refactoring on the side, and no files, modules or dependencies that
  I did not ask for. Do not write documentation files (READMEs in subfolders, guides, summaries of your
  work) unless I ask for them.
- Explanations go in the chat, not in the code.
- Never invent numbers, references, file formats or library behaviour. Check the source (the DQC
  repository, the EBA workbook, the Arelle documentation or the paper) or say that it is unverified.
- I have to be able to explain every line at my defence. Prefer the version I can explain over the clever
  one.
- When I say "logboek": add a dated entry to docs/logbook.md with what was done, the decisions and their
  reasons, and the open questions. At most ten lines.
- Tick off items in docs/planning/stappenplan.md only after I confirm that they are done.

## Final check

Every task that changes files ends with the final check, before you report the task as done. Run
/controle: it runs ruff, the style check and the tests, asks the reviewer subagent for an independent
review, and ends your reply with a short section "Controle". Skip the reviewer when a change only touches
docs/logbook.md or docs/planning/; the checks still run. When you stop with uncommitted changes, a hook
runs the checks again and hands any failure back to you. Passing the checks is the minimum; the review asks
whether the work is right.

## Research rules

These rules protect the validity of the results. Do not bend them, not even temporarily or for a quick test.

1. The answer keys of the final tests never reach a method under test. They are the experts' updated rule
   and its DQC test cases (RQ1), the planted errors in the final test reports and the held-out error type
   (RQ2), and the hand labels of D4 (RQ3). Only evaluation code reads them. In RQ2 the gap-guided model may
   see planted errors that the existing rules missed on development reports, and the selection methods use
   the development reports with their planted errors.
2. Protocol before results. Splits, metrics, thresholds, alert budgets and the number of runs are fixed in
   docs/protocol.md before the final runs. A change made after a result was seen goes into the change log
   of the protocol, with the date and the reason. Nothing is tuned on test data.
3. Development and test data are separated by a fixed rule in the code. For RQ2 the split is by company (a
   hash of the CIK), so that no company is in both. For RQ1 the protocol fixes which year pairs and
   releases are development data. The held-out error type of RQ2 (wrong reporting period) never appears in
   development.
4. Time is part of every result. Each row records when the rule version was published and which model,
   with its release date, produced the result; for SEC data also when the report was filed and when it was
   corrected. A model-written rule counts as a clean result only on reports filed after the release of the
   model. Earlier results are a stress test and are reported separately.
5. Every AI method runs next to a baseline without AI on exactly the same tasks.
6. Every model call is logged to results/<exp>/calls.jsonl: the model and its revision, all generation
   parameters including the seed, the prompt template and its version, the full prompt, the response, the
   finish reason and a timestamp. Each setup runs five times unless the protocol says otherwise.
7. Results files are written by scripts and never edited by hand. Every number in a document, a slide or
   the thesis can be traced to a script and a results file. Tables and figures are generated.
8. Negative results stay in. A method that by design cannot handle a task, such as find-and-replace when
   no successor is named, is reported as not applicable. A missing, invalid or truncated model answer
   counts as wrong. No case is dropped without a logged reason.
9. Hand labels are mine. You may pre-fill a review sheet, but pre-filled values go in their own column,
   marked as model output, and never count as human labels.
10. Model-generated code runs only in the sandbox: no network, read-only access to its inputs, writes only
    to a temporary folder, and limits on time and memory.
11. Pin everything: package versions in pyproject.toml and uv.lock, model revisions with their SHA256, and
    every download in manifests/.

## Data

- Public sources only. Nothing from Avanade or Rabobank goes into this repository, a prompt or a log.
- data/ is never committed. Record every download in manifests/.
- SEC: send the User-Agent from the environment variable SEC_USER_AGENT, at most two requests per second.
- No secrets and no personal data in the repository; tokens come from environment variables.
- DQC rule text keeps its copyright notice when we redistribute it. Check the terms of a source before
  publishing data derived from it.

## Git

- Commit to your working branch only after the final check. Never commit to main: I merge after reading
  the diff. Small commits, one logical change each.
- Commit message: `<area>: <what changed>`, in sentence case, without a full stop, a prefix such as feat:
  or an emoji. For example `RQ1: add find-and-replace baseline` or
  `Sources: read DQC rule versions per taxonomy year`.
- Never commit data/, model weights, notebook output or secrets.
- A frozen state gets an annotated tag: protocol-v1, rq1-prompts-v1, rq1-v1. Never move or delete a tag.
- Never rewrite history that has been pushed.
