# Writing style

The gold standard is my own writing: the thesis proposal of 9 November 2026 and the research project
proposal for the university. This file describes how they are written. Match their tone, structure and
vocabulary in documents, the thesis, slides, commit messages and docstrings. In the thesis the voice is
mine: suggest wording when I ask, and do not rewrite whole sections unasked.

## Tone and sentences

- Plain English for a reader who knows AI but not XBRL or banking supervision. Describe a thing in plain
  words first and then name it: "a corrected version of a report, called an amended report". Use the terms in
  docs/terms.md (Table 1 of the thesis proposal), each with that meaning and the same way everywhere.
- Short, declarative sentences with one idea each. In the proposals most sentences have 25 words or fewer;
  split a sentence of more than 35 words.
- A paragraph may open with a short bold run-in heading that names its topic: **Why validation matters.**,
  **Two problems.**, **Scope and risks.**
- Concrete before abstract. Show the real rule, the real change and the real number: DQC_0004 compares
  $340 million with $350 million, and EBA rule v6053_m gained column 0065 in release 3.0. Mark an invented
  example as invented: "To give an invented example: ...".
- Refer to the work as "the thesis" or "this project". Use "we" only for steps of the method ("we count",
  "we compare"). Never "I", and no contractions.

## Claims and numbers

- Every number has a source: a results file or a reference. Give exact counts ("23 of the 57 rules that
  changed") and write "about" when a number is rounded.
- Claims are no stronger than the evidence. Call preliminary results preliminary, say what a result does
  not show ("absence of a correction is not proof of correctness") and state a limitation next to the
  result it limits. A negative result is an outcome, not something to hide.
- Measured results in digits ("in 9 cases"); small counts in running text in words ("three experiments").
- Notation as in the proposals: 1,406 and 68,875 with a comma for thousands; 95% without a space; $340
  million; 0.21 alerts per report; dates as 9 November 2026.
- Never invent a citation. Every reference has a DOI, arXiv id or URL that has been opened and checked.

## Form

- British spelling, as in the proposals: organisation, labelled, optimising, favour, colour. Write "setup",
  as the proposals do.
- No serial comma in a simple list: "renamed, removed or added". When the items are clauses, a comma before
  the last one is fine: "should only be monitored, should warn, or may block data".
- A colon introduces an explanation or a list; a semicolon joins two closely related clauses. No em dashes.
  An en dash only in ranges: 2023–2026.
- In running text write "for example"; "e.g." only inside parentheses, without a comma after it.
- Headings in sentence case, and descriptive: "What the pilot studies showed".
- A caption starts with a short title, followed by the sentences a reader needs to read the figure or table
  on its own: "Figure 2: How a validation rule works. The numbers and the message text come from the DQC's
  documentation of rule DQC_0004 [5], not from a real company."
- A bullet list only for items that are truly parallel; otherwise write a paragraph.

## Words

- Avoid: delve, crucial, pivotal, seamless, landscape, realm, notably, furthermore, moreover, tapestry,
  intricate, showcase, paramount, utilise, holistic, "it is important to note" and "plays a key role".
  tools/check_style.py flags these in documents.
- Also avoid "novel", "state-of-the-art" without a citation, "leverage" as a verb, "comprehensive" outside
  "comprehensive income" and "significant" outside its statistical sense.
- No closing sentence that only repeats the paragraph.

## Two paragraphs from the gold standard

> **What a validation rule does.** Figure 2 shows a real rule. DQC rule DQC_0004 reads two numbers from a
> report, total assets and total liabilities plus equity, and checks that they are equal when they refer to
> the same company, date and unit. The DQC documents the rule with an example in which assets are $340
> million and liabilities plus equity $350 million. The rule then reports the $10 million difference so
> that an analyst can investigate [5]. Every rule has these three parts: the facts it reads, the condition
> it tests and the message it produces. The EBA publishes similar rules for European banks. These refer to
> numbered cells in standard report tables instead of named facts (Table 2).

> Two problems arise. First, reporting standards change over time: data items are renamed, removed or
> added, and report tables change. The European Banking Authority (EBA) publishes revised validation
> packages, and the US Financial Accounting Standards Board (FASB) releases updated accounting definitions
> [13, 12]. Existing rules may then stop working or produce incorrect alerts. Second, even a correctly
> maintained set of rules may miss errors. Writing additional rules is useful only if they catch those
> errors without creating excessive review work.
