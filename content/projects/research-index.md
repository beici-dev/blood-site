---
title: research-index
tagline: "A machine-readable index of research questions, repositories, status and archival identifiers."
repo: https://github.com/beici-dev/research-index
status: active
language: Markdown
topics: [index, research]
order: 12
---

## Scientific context

Questions, datasets and outputs accumulate faster than they can be remembered. research-index records each item as a structured entry (identifier, question, status, related repositories, DOI, thesis chapter) in JSON, and renders a Markdown report from it.

## Usage

```bash
./ri add --id assay --question "Verifiable research stack" \
    --repo https://github.com/beici-dev/assay \
    --status published --priority P0

./ri update --id assay --doi 10.5281/zenodo.25430550

./ri list
./ri report --out INDEX.md
```

In a source checkout the CLI requires `PYTHONPATH=src`.

## Applications

The index is used to track active questions and their repositories, to locate the source of a dataset or paper, and to maintain a research dashboard that can be reviewed at the end of a term.

## Limitations

The index is not a database; consistency is maintained manually.
