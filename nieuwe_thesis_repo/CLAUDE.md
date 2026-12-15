# CLAUDE.md

MSc Artificial Intelligence thesis, University of Groningen, carried out at Avanade with Rabobank
(November 2026 to July 2027). The question: can language models keep financial data validation rules up
to date when a reporting standard changes (RQ1), add rules that catch errors the expert rules miss within
a fixed alert budget (RQ2), and do both hold up on real reports over time (RQ3)? Public data only: XBRL US
DQC rules, FASB US GAAP taxonomies, EBA validation rules and SEC EDGAR filings.

- Talk to me in Dutch. Everything in the repository is in English with British spelling (organisation,
  labelled, modelling), except docs/planning/.
- Plan and to-do list: docs/planning/stappenplan.md. If I start a session without a task, read it and
  propose the next open item.
- Evaluation protocol: docs/protocol.md. Research logbook: docs/logbook.md.
- Code style: .claude/rules/code-style.md. Writing style: .claude/rules/writing.md.
- The pilot repository (oosterbaanvu/masterthesis_direction3_pilot) is background. When a pilot script
  solved a problem, rewrite that part here, cleanly and with tests. Do not copy files over.

## Layout

```
src/dqrules/      library code; scripts import from here
scripts/          one entry point per experiment step, numbered: rq1_01_build_tasks.py, rq1_02_...
tests/            pytest
prompts/          prompt templates as text files, versioned like code
results/<exp>/    outputs written by scripts; committed when small (under 5 MB per file)
data/             downloads, model weights, large intermediates; never committed
manifests/        one row per download: URL, retrieval date, SHA256, version
docs/             protocol.md, logbook.md, planning/
thesis/           LaTeX source of the thesis
```

Create a folder when its first file is needed, not before.

## Commands

```
uv sync                                              # install (Python 3.12)
uv run pytest                                        # tests
uv run ruff check --fix . && uv run ruff format .    # lint and format
```

A hook runs ruff on every Python file you edit and reports what is left. Fix that before you continue.

## How we work

- One small task at a time. For anything larger than a single function, first say in a few lines what you
  will change and in which files, and wait for my OK.
- Also wait for my OK before you touch docs/protocol.md, data splits, evaluation code, frozen prompts or
  anything in results/.
- Change only what the task needs: no refactoring on the side, and no files, modules or dependencies that
  I did not ask for.
- Explanations go in the chat, not in the code.
- Before you call something done, run ruff and pytest and report failures as they are.
- Never invent numbers, references, file formats or library behaviour. Check the source (the DQC
  repository, the EBA workbook, the Arelle documentation, the paper) or say that it is unverified.
- I have to be able to explain every line at my defence. Prefer the version I can explain over the clever
  one.
- When I say "logboek": add a dated entry to docs/logbook.md with what was done, the decisions and their
  reasons, and open questions. At most ten lines.
- Tick off items in docs/planning/stappenplan.md only after I confirm they are done.

## Research rules

These protect the validity of the results. Do not bend them, also not temporarily or for a quick test.

1. Answer keys never reach a method under test. The experts' updated rule (RQ1), the locations of planted
   errors (RQ2) and the hand labels of D4 (RQ3) are read by evaluation code only. They are never part of
   a prompt, of a method's input, or of development material shown to a model.
2. Protocol before results. Splits, metrics, thresholds, alert budgets and the number of runs are fixed in
   docs/protocol.md before the final runs. A change made after a result was seen goes into the protocol's
   change log with date and reason. Nothing is tuned on test data.
3. Development and test data are separated by a fixed rule in the code (for example a hash of the company
   or accession number). The held-out error type of RQ2 (wrong reporting period) never appears in
   development.
4. Time is part of every result. Each row records when the rule version was published and which model,
   with its release date, produced it; for SEC data also when the report was filed and when it was
   corrected. A model-written rule counts as a clean result only on reports filed after the model's
   release. Earlier results are a stress test and are reported separately.
5. Every AI method runs next to a non-AI baseline on exactly the same tasks.
6. Every model call is logged to results/<exp>/calls.jsonl: model and revision, all generation parameters
   including the seed, prompt template and version, full prompt, response, finish reason, timestamp. Each
   setup runs five times unless the protocol says otherwise.
7. Results files are written by scripts, never edited by hand. Every number in a document, a slide or the
   thesis can be traced to a script and a results file. Tables and figures are generated.
8. Negative results stay in. A method that cannot handle an input is reported as not applicable, not as
   zero, and no case is dropped without a logged reason.
9. Hand labels are mine. You may pre-fill a review sheet, but pre-filled values go in their own column,
   marked as model output, and never count as human labels.
10. Model-generated code runs only in the sandbox: no network, no file access outside a temporary folder,
    limits on time and memory.
11. Pin everything: package versions in pyproject.toml and uv.lock, model revisions with SHA256, and every
    download in manifests/.

## Data

- Public sources only. Nothing from Avanade or Rabobank goes into this repository, a prompt or a log.
- data/ is never committed. Record every download in manifests/.
- SEC: send the User-Agent from the environment variable SEC_USER_AGENT, at most two requests per second.
- No secrets in the repository; tokens come from environment variables.
- DQC rule text keeps its copyright notice when we redistribute it. Check a source's terms before
  publishing data derived from it.

## Git

- Small commits, one logical change each. Message: `<area>: <what changed>`, sentence case, no full stop,
  no prefixes such as feat: or fix:, no emoji. For example `RQ1: add find-and-replace baseline` or
  `Sources: read DQC rule versions per taxonomy year`.
- Never commit data/, model weights, notebook output or secrets.
- Frozen states get an annotated tag: protocol-v1, rq1-prompts-v1, rq1-v1. Never move or delete a tag.
- Never rewrite history that has been pushed.
