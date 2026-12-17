# Plan

Status on 17 December 2026. Tasks are ticked off when they are done. The progress review is assumed to be
in the week of 25 January 2027, in line with the milestone of 31 January in the research project
proposal.

## Milestones

| Date | Milestone |
|---|---|
| 15 December 2026 | Initial monitoring and archiving |
| 31 January 2027 | RQ1 results, progress review, initial update methods frozen |
| 31 March 2027 | RQ2 results; rules and evaluation thresholds frozen |
| April to June 2027 | Prospective rule evaluation |
| 30 June 2027 | Experimental results and company demonstration |
| July 2027 | Final correction collection, thesis, handover and contingency |

## Deliverables for the progress review

Required:

1. Evaluation protocol v1. Its RQ1 part is frozen (tag `protocol-v1`) and approved by the supervisors
   before the final runs.
2. The data for RQ1, complete and verified: all DQC releases, the FASB taxonomies of 2023 to 2026, and the
   EBA validation rules and data point model of all releases.
3. RQ1 benchmark v1 for DQC and EBA. Each task holds the old rule, the change notice, the experts' new
   rule, the dates and the kind of change: name, logic or notation.
4. RQ1 results on DQC for both steps, finding and updating rules: the baselines without AI and at least
   one model, five runs per setup, with 95% confidence intervals, split by kind of change and by
   publication before or after the release of the model.
5. RQ1 on EBA: the baselines and one model on a sample.
6. A daily archive of DQC, FASB and EBA publications, the basis for the prospective RQ1 run from February.
7. A progress note and slides in which every number can be traced to a script and a results file.

If time permits:

8. A second model family on DQC.
9. D4 started: review protocol, review sheet and the first 30 to 50 items, with the second reviewer
   agreed.
10. The outline of the thesis and first drafts of the sections on data and methods.

After the review, with the agreement of the supervisors, the RQ1 method is frozen (tag `rq1-v1`) for the
prospective run.

### Deviations from the proposals

- Month 1 (November) of the thesis proposal planned the protocol with its thresholds, the rule-change
  benchmark, the extension of the SEC data and the rule register. The protocol is completed in the first
  week of January and the benchmark in the same week. The SEC data follows in December, and the rule
  register starts as the table of rule versions in the benchmark.
- Monitoring and archiving had the milestone of 15 December; they start in the week of 14 December.
- D4 was planned to start in months 2 and 3. It starts in January only if time permits, otherwise in
  February.
- The second model family and the full EBA model runs may move to February. That postpones them: RQ1 on DQC
  and EBA and two model families remain part of the minimum scope.

## Data

The repository holds code, manifests, data cards and derived data that this project produces or may
redistribute, such as the benchmark. Raw data and model weights are never committed: scripts download
them from the official sources, and `manifests/` records the URL, version, size and SHA256 of every file.
The full raw data is kept on Hábrók. "Full" means everything the protocol needs and the complete sources
from which samples are drawn, not all of EDGAR.

| Source | What exactly | Used for |
|---|---|---|
| DQC rules | all releases, from v1 to the newest, with rule code, constant files, documentation and official test cases | RQ1 to RQ3 |
| FASB US GAAP taxonomy | the years 2023 to 2026 with the deprecated-concepts files, and 2027 once it is published | RQ1, Arelle |
| EBA validation rules | the workbooks of all releases, with the label of each change | RQ1 |
| EBA data point model | the dictionary of the same releases | RQ1 |
| SEC Financial Statement Data Sets | every quarter from 2023 to the latest published one | RQ2, RQ3, D4 |
| SEC reports (XBRL) | the reports the protocol selects: development and test companies for RQ2, about 2,000 reports for the replay, and every pair of original and amended report from 2023 on (1,294 up to mid-2025) | RQ2, RQ3, D4 |
| EDGAR index | daily lists of new reports and amendments | prospective run |
| Models | Qwen2.5-Coder 7B and 32B, Qwen3 8B and 32B, gpt-oss-20B, OLMo 2 7B and 32B, at fixed revisions | RQ1, RQ2 |
| Arelle | one fixed version with the XULE plugin | running rules |

The models are the largest part. At 2 bytes per parameter (bf16), a 32B model takes about 64 GB and a 7B
or 8B model about 16 GB; gpt-oss-20B is distributed in a smaller format. Together they take about 250 GB.
The size of the SEC data is measured during the download.

Every source is acquired in the same way:

1. A download module with fixed versions, at most two requests per second to the SEC, retries after
   temporary errors, and the ability to resume after an interruption.
2. A manifest row for every file: URL, date, version, size and SHA256.
3. A check of completeness against the publisher's own figures, such as rules per release, reports per
   quarter and test cases per rule.
4. A check of use: every XBRL report loads in Arelle. A report that does not load is logged, never dropped
   silently.
5. A data card in `docs/data/`: origin, version, licence or terms of use, coverage and known problems.
6. Tests on small pieces, and the final check.

Two checks then cover the whole: downloading a random 1% again gives the same hashes, and `data/` can be
rebuilt on a clean machine with one command.

## Work plan

### Week 51 (14 to 18 December): foundation

- [x] Repository with conventions, checks and continuous integration.
- [x] What the pilot studies showed: `docs/pilot_studies.md`.
- [ ] Agree the date and format of the progress review with the supervisors, and a short meeting around 13
  January to approve the protocol before the final runs.
- [ ] Agree who the second reviewer is, for a sample of the benchmark classification and 100 D4 items.
- [ ] Check the items of month 1: ethics review, Hábrók account (GPU access and storage) and laptop.
- [ ] Check the rules of the programme on the use of AI, and agree with the supervisors how it is
  reported in the thesis.
- [ ] Decisions 1 to 7 below.
- [ ] First module, written or rewritten by hand: reading the DQC rule versions per taxonomy year and
  splitting them into sub-rules, with tests. It then becomes the reference in
  `.claude/rules/code-style.md`.
- [ ] Daily archive as a scheduled GitHub Action: the release pages of DQC, FASB and EBA; URL, time first
  seen, SHA256 and small texts in git; a new package is downloaded when its hash changes.

### Week 52 (21 to 24 December): data

- [ ] Download modules with manifests for DQC (all releases), the FASB taxonomies 2023 to 2026 with their
  deprecated-concepts files, and the EBA validation rules and data point model of all releases.
- [ ] Download modules for the SEC: the Financial Statement Data Sets from 2023 to the latest quarter, the
  EDGAR index, and XBRL reports by accession number.
- [ ] Download script for the models at fixed revisions, and a job script for Hábrók.
- [ ] Table of dates: the publication date of every DQC version and EBA release and the release date of
  every model, each with its source.
- [ ] Full downloads started on Hábrók; they run during the break.
- [ ] Protocol v1 in draft (decisions 8 to 11).

### Week 53 (28 December to 1 January): break

- [ ] Check once that the downloads and the archive ran.
- [ ] Optional: read the papers of 2026 (LeDQeR, AuDQ, Rehberger et al.) and build the BibTeX file with
  checked DOIs and arXiv identifiers.

### Week 1 (4 to 8 January): verification, benchmark and protocol

- [ ] Every source verified as described under Data, with one data card per source.
- [ ] Rule register v0: one table with every rule version (identifier, source, version, publication date
  and status).
- [ ] Benchmark v1 for DQC: administrative changes classified separately, constant files linked to rules.
- [ ] Benchmark v1 for EBA: notation normalised (three to four digits), changes to report tables linked to
  the data point model, at least for a sample.
- [ ] Baselines on DQC and EBA: search on names (with constant files), leaving the rule unchanged, and
  find-and-replace.
- [ ] Scoring code with tests: exact logical match after normalisation, the DQC test cases in Arelle,
  precision, recall and review load, bootstrap intervals.
- [ ] A sample of the classification checked by the second reviewer, with Cohen's kappa.
- [ ] Protocol v1 sent to the supervisors by Tuesday 5 January.

### Week 2 (11 to 15 January): RQ1 with models

- [ ] Models on Hábrók: fixed revisions with SHA256, one inference engine at a fixed version, every call
  logged. If vLLM does not run within a day, llama.cpp.
- [ ] Prompts developed on the development set and stored as text files in `prompts/`.
- [ ] Protocol approved and frozen (tag `protocol-v1`). The final runs start only after this.
- [ ] Prompts frozen (tag `rq1-prompts-v1`).
- [ ] Final runs on DQC with the first model, five runs per setup: step 1 (finding) and step 2 (updating,
  levels c to e).
- [ ] EBA: one model on a sample.
- [ ] If time permits: the second model family.

### Week 3 (18 to 22 January): analysis and writing

- [ ] Analysis script: tables and figures from the results files, with intervals, per kind of change and
  per stratum before and after the release of the model.
- [ ] Hand check of a sample of proposals that differ from the experts' version.
- [ ] A first reading of the results in the logbook, before writing.
- [ ] Progress note of two to three pages and slides in draft: planned against done (with the deviations),
  RQ1 results and limitations, the plan for February to July, and the decisions needed from the
  supervisors.
- [ ] If time permits: D4 candidates and review sheet, review protocol and the first 30 to 50 items.

### Week 4 (25 to 29 January): progress review

- [ ] Every number in the note and the slides checked against its source file.
- [ ] A dry run of the presentation with someone who does not know the topic.
- [ ] Note and slides sent at least two working days before the meeting.
- [ ] Code review of everything that produces results; the README explains how to reproduce the RQ1
  results.
- [ ] After the meeting: feedback in the change log of the protocol, and the RQ1 method frozen (tag
  `rq1-v1`).

## Slides for the progress review

1. The question in one figure: the workflow of the thesis proposal.
2. Progress against the plan, with the deviations.
3. The benchmark: tasks per source and per kind of change.
4. RQ1 step 1: precision, recall and review load per method.
5. RQ1 step 2: correct updates per method and per kind of change, with intervals.
6. Where AI does more than find-and-replace, and where it does not: two real examples.
7. Prior exposure of the models: results before and after the release of the model.
8. What did not work, and the limitations.
9. The plan for February to July: what is frozen, and the prospective run.
10. The decisions needed from the supervisors.

## Decisions

| # | Decision | Proposal |
|---|---|---|
| 1 | Storage on Hábrók | A folder that is kept after jobs end; ask which one and how much space it has. |
| 2 | Second reviewer | To be asked of the supervisors in week 51. |
| 3 | EBA releases | All releases with validation rules, including the newest. |
| 4 | SEC period | From 2023 to the latest published quarter. |
| 5 | Models for January | Qwen2.5-Coder-7B (comparable with the pilot) and gpt-oss-20B as a second developer; OLMo 2 after that, for the check of training data. |
| 6 | Inference on Hábrók | vLLM in an Apptainer container at a fixed version; llama.cpp if that does not run within a day. |
| 7 | Where the LaTeX source of the thesis lives | In this repository (`thesis/`), so that figures and tables come straight from the scripts; Overleaf only if the supervisors want to comment there. |
| 8 | Development and test set for RQ1 | Development: DQC 2023 to 2024 and the oldest EBA release pair; test: the rest, because the newest changes are the least likely to be in training data. DQC 2023 to 2024 holds only 1 of the 28 explained changes and 1 of the 16 update cases of the pilot. If that is too little to develop prompts on, a small fixed sample from every year pair becomes the development set. |
| 9 | Changes that count in step 2 | The main task is changes that follow from the standard. Corrections by the experts themselves, without a change notice, are a different task and are reported separately. |
| 10 | What counts as a correct update | First, an exact logical match after normalisation; second, passing the DQC test cases; and a hand check of a sample of differences. |
| 11 | Years in the RQ1 benchmark | 2023 to 2026, as in the proposal. The older DQC releases are downloaded anyway for the replay, and could later enlarge the benchmark. |
| 12 | ESEF (D3) | Decided in February. The source, filings.xbrl.org, cannot be reached from the cloud sessions. |

## If time runs short

Move to February, in this order: the second model family, the full EBA model runs (the EBA baselines and
the sample stay), the start of D4, and the drafts of thesis sections other than the outline. This
postpones work and does not drop it. When scope has to be cut, the proposal drops ESEF first, then the
number of models and then the length of the prospective run; the held-out evaluation stays.

Never postponed or dropped: the protocol before the final runs, the separation of development and test
data, the baselines, five runs per setup, the split before and after the release of the model, and the
traceability of every number.

If the progress review is earlier, around mid-January, it shows protocol v1, benchmark v1, the baselines
and the first model results on DQC, with EBA, the second model and D4 presented as started, each with a date
of completion.

## Routine

- Every working day: small commits, and a logbook entry at the end of the day.
- After every task: the final check, and the diff read before it is merged into `main`.
- Every Friday: this plan updated, the archive checked, and a five-line update to the external supervisor.
- Before every tag: also a code review, and the README brought up to date.
