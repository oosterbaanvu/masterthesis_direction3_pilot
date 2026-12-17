# What the pilot studies showed

Four small pilot studies between September and November 2026 shaped the design of this thesis. They used
samples, small models and one run per setting, so their numbers are indications and not results of the
thesis. Their code, data and results stay in their own repositories: masterthesis_direction3_pilot and,
for the first pilot, a private repository. This repository uses none of them. This page records what the
pilots showed and what follows for the thesis.

| Finding | Consequence for the thesis |
|---|---|
| Error detectors on three public tables found 11 to 21 of 40 errors that simple rules missed, but flagged 520 to 900 correct values per 800 records. | A new check is judged by what it adds within a fixed alert budget, and the test data must come with real expert rules. |
| Two small models rewrote DQC rules from their documentation. Their code raised about 41% of the alerts of the real rules for 10 rules published before the models were released, but 3% and 13% for 6 rules published later. | Results are split by publication date, with enough tasks after the release of each model. |
| Writing the same rule again gave between 0% and 100% of the official alerts. | Every setup runs five times, and every model call is logged. |
| Sets of new rules that caught extra planted errors raised 450 to 1,000 alerts per correct report; the DQC rules raised about 1.8. Keeping only new rules with at most one extra alert per report left a single sub-rule, which caught 3 of 195 missed errors. | Every comparison is made at alert budgets of 0.5, 1 and 2 per report, and selection starts from the existing expert rules. |
| Of 20 changed numbers in amended reports, 9 originals were wrong: 7 because of accounting restatements and 2 because of reporting errors. In 3 cases the original was right, and in 8 the documents did not make clear whether it was. | D4 is labelled by hand from the documents, with emphasis on reporting errors, and uncertain cases are labelled as uncertain. |
| Labels that a model had pre-filled carried almost no evidence: 52 of 64 followed from the kind of change alone. | Only human labels count; pre-filled values stay in a separate column. |
| Of the DQC alerts on 22 past reports, 46% came from rules released after the report was filed, and none of 13 checked corrections was flagged by any rule. | The historical stress test and the replay with the rules of the time are kept apart, and RQ3 also measures the alert burden and a reviewed sample of alerts. |
| Of 652 reports from 2023 that were later amended, about half were amended within 90 days and 95% within a year. | Reports filed in the last year before the corrections are collected are reported separately. |
| Over three annual updates the DQC changed the logic of 62 sub-rules and added 56. A clean-up of variable names and bookkeeping lines in 2025 had first inflated the count. | Administrative changes are classified separately from changes to the logic. |
| 28 of the 62 logic changes followed from names that the taxonomy deprecated or removed. A search for those names found 23 of the 57 rules that changed, at a precision of 0.55; names in shared constant files were not yet linked to rules. | Constant files are linked to the rules that use them, and the search is the baseline for finding affected rules. |
| On 16 easy updates, find-and-replace was right in 10 cases and Qwen2.5-Coder-7B in 14. | Every AI method runs next to a method without AI; the informative tasks are the hard ones. |
| The EBA labels 1,406 formula changes in 1,094 rules, of which 266 only change the notation. Changes to report tables cannot be read from a formula alone. | Notation is normalised first, and the EBA data point model is part of the data. |
| A model answer was cut off at the token limit, and the container restarted during a run. | The finish reason is logged, a truncated answer counts as wrong, and every step can resume. |
| Rules written in Python on a table of facts missed information that only the taxonomy holds. | Rules run in Arelle on the full report. |
| A replay of about 2,000 reports with the DQC rules takes roughly 70 CPU hours. | The replay runs on the Hábrók cluster. |
