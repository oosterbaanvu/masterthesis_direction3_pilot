# Terms

The terms of Table 1 in the thesis proposal of 9 November 2026. The thesis, the code and every document use
each term with this meaning.

| Term | Meaning |
|---|---|
| Reporting standard | The dictionary of names that reports must use, with their meaning. For US company reports this is the US GAAP taxonomy (US GAAP are the US accounting rules; a taxonomy is a dictionary of reporting names), published every year by the Financial Accounting Standards Board (FASB). Each yearly version is a taxonomy year. For European banks it is the EBA reporting framework: numbered report tables with rows and columns. |
| Deprecated name | A name that a new version of the standard marks as outdated, often with a named successor. It is usually removed in a later version. |
| Change files | Files published with each US taxonomy year that list deprecated and removed names and, where one exists, the name that replaces them. A change notice is a short summary of these files that is given to a model. |
| Report, filing | A set of numbers that a company or bank submits to a supervisor. Each number is a fact: a name from the standard, a value, a date or period, and a unit. |
| XBRL | The digital format in which each number in a report is labelled with its name, date and unit. |
| Validation rule | A small program that checks a report. When the check fails, the rule raises an alert. Each DQC rule is one file that contains one or more checks, called sub-rules. |
| DQC | XBRL US Data Quality Committee. Publishes about 180 rules for US company reports, with their code and official test cases. |
| EBA | European Banking Authority. Publishes the report tables and validation rules for European banks. |
| Alert, alert budget | An alert is a value flagged for a person to review. The alert budget is the number of alerts per report that a team is willing to review. |
| Planted error | An error deliberately introduced into a copy of a report, at a recorded location. Used to test whether a rule catches it. A copy without planted errors is a clean copy. |
| Amended report | A corrected version of a report that a company files later. A changed number may reveal an error in the original. |
| Shadow mode | A new rule runs on real data and its alerts are stored, but it does not stop or change any data. |
| Monitor, warn, block | The three action levels of a rule: record alerts only; let data through with a warning; hold data for review. |
| Language model | An AI system that reads text and writes text or code. Open-weight models can be downloaded and run on one's own computers, so no data leaves the organisation. |
| Arelle | Open-source software that runs XBRL validation rules on reports. |
