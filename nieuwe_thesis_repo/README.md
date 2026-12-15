# Can AI help keep data validation rules up to date?

MSc Artificial Intelligence thesis at the University of Groningen, carried out at Avanade with Rabobank,
November 2026 to July 2027.

Validation rules check whether the numbers in a financial report are consistent. When the reporting
standard changes, rules that refer to it must be updated, and even up-to-date rules miss some errors. This
repository holds the code, the rule-change benchmark and the results for three questions:

1. RQ1: can language models find and update the rules that a change to the standard affects, compared
   with the updates the experts published and with simple methods that do not use AI?
2. RQ2: can generated rules catch errors that the expert rules miss, within a fixed number of alerts per
   report?
3. RQ3: do updated and new rules hold up on real reports over time?

All data is public: XBRL US Data Quality Committee rules, FASB US GAAP taxonomies, EBA validation rules and
SEC EDGAR filings. Nothing in this repository comes from Avanade or Rabobank.

Status: set-up, December 2026. The pilot studies are in
[masterthesis_direction3_pilot](https://github.com/oosterbaanvu/masterthesis_direction3_pilot).

## Set-up

Requires [uv](https://docs.astral.sh/uv/).

```
uv sync
uv run pytest
```
