# Can AI help keep data validation rules up to date?

Maintaining and extending expert rules when data standards change. MSc Artificial Intelligence thesis at
the University of Groningen, carried out at Avanade with Rabobank, November 2026 to July 2027.

Validation rules check whether the numbers in a financial report are consistent. When the reporting
standard changes, the rules that refer to it must be updated, and even up-to-date rules miss some errors.
This repository holds the code, the benchmark of real rule changes and the results for three research
questions:

1. RQ1: the standard changed. Does AI find the rules that must change, and write the right new version?
2. RQ2: can AI add rules that catch errors the existing rules miss, without too many alerts?
3. RQ3: do the rules hold up on real reports over time, and are approval decisions still right later?

All data is public: XBRL US Data Quality Committee rules, FASB US GAAP taxonomies, EBA validation rules and
SEC EDGAR filings. Nothing in this repository comes from Avanade or Rabobank.

Status: set-up, December 2026. The pilot studies are in
[masterthesis_direction3_pilot](https://github.com/oosterbaanvu/masterthesis_direction3_pilot).

## Set-up and checks

Requires [uv](https://docs.astral.sh/uv/).

```
uv sync
uv run pytest
uv run ruff check . && uv run ruff format --check .
uv run python tools/check_style.py
```
