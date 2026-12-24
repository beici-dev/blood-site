---
title: li-clay-db
tagline: "A sourced literature database of lithium grades in carbonate-hosted clay deposits, with an explicit evidence level for every record."
repo: https://github.com/beici-dev/li-clay-db
status: active
language: Python
topics: [lithium, clay, database, literature]
featured: true
order: 2
---

## Scientific context

Lithium grades for clay-type deposits are dispersed across abstracts, tables, figures and reports, and are reported in incompatible units (Li ppm versus Li2O wt%). Many records cannot be traced to a primary source. The database admits only values for which a source is available and records an explicit evidence level for each: `abstract`, `table`, `figure`, `report` or `unverified`.

## Data model

`data/seed.jsonl` contains one JSON object per line:

```json
{"deposit": "Thacker Pass", "region": "McDermitt caldera, Nevada", "country": "US",
 "li_ppm": 2900, "evidence": "report", "source": "https://...", "notes": "242 Mt @ 0.29% Li"}
```

Fields: `deposit`, `region`, `country`, `material`, `li_ppm`, `li_ppm_max`, `li2o_wt`, `method`, `evidence`, `source` and `notes`.

## Usage

```bash
PYTHONPATH=src python3 -m li_clay_db validate data/seed.jsonl --out data/processed/seed.csv
```

The full-text workflow is implemented in two scripts:

```bash
# Locate open-access copies by DOI (OpenAlex; no key required)
python3 scripts/find_fulltext.py --seed data/seed.jsonl

# Retrieve the text, cache it, and extract lithium candidates
python3 scripts/fulltext.py 10.31035/cg2022054
```

`fulltext.py` returns candidates with a line number, surrounding context and unit; it does not insert records. Values are added to `seed.jsonl` only after manual verification against the source.

## Applications

The database supports literature reviews that compare deposits at a stated evidence level, the construction of provenance-aware datasets for spatial or machine-learning models, and checks of unit conversion between Li and Li2O (the derived value is reported separately as `li_ppm_derived`).

## Limitations

Only public data are included. Abstract-level values may disagree with the tables of the same paper, and analytical methods differ across studies, so whole-rock and clay-fraction values are not directly comparable. The database is not a resource estimate and provides no geological interpretation.
