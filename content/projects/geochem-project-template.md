---
title: geochem-project-template
tagline: "A project template that establishes a reproducible structure, tests and source documentation from the first commit."
repo: https://github.com/beici-dev/geochem-project-template
status: toolkit
language: Python
topics: [template, project-layout]
order: 10
tests: 3
---

## Scientific context

Research projects often begin as an unstructured collection of files, and the cost is paid later, when an analysis must be reproduced or transferred to another person. The template establishes a directory structure, tests, source documentation and a reproducible entry point from the first commit.

## Usage

```bash
python3 create_project.py my-project
# or into a chosen directory
python3 create_project.py my-project ~/work/my-project
```

The generated project carries `README.md`, `CITATION.cff`, `LICENSE`,
`environment.yml`, a `Makefile` with `test / figures / clean`, `data/raw` and
`data/processed` with a data dictionary, `code/make_figures.py`, `results/`
(tables and figures), `docs/log.md`, `docs/decisions.md`, a smoke test and a
CI workflow. Then:

```bash
conda env create -f environment.yml
conda activate my-project
make test
make figures
```

It enforces two rules: every number traces to `results/`, and every figure can
be redrawn with `make figures`.

## Applications

The template is intended for starting new data-analysis projects, for standardising collaboration within a small group, and for combining with shared components such as beici-core or an audit layer such as assay.

## Limitations

- It is not cookiecutter: a zero-dependency Python script that a reader can modify.
- It does not choose the analysis: `code/` holds one runnable plotting example.
- The template does not make scientific decisions, and its three tests cover only the structure of the template itself.
