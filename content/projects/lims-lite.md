---
title: lims-lite
tagline: "A local sample ledger for registration, chain of custody, batches, measurements and quality-control summaries."
repo: https://github.com/beici-dev/lims-lite
status: active
language: Python
topics: [lab, samples, ledger]
order: 9
tests: 8
---

## Scientific context

Sample registries in small laboratories are often maintained in spreadsheets and correspondence. lims-lite provides a local, single-file ledger for sample registration, chain of custody, instrument batches, measurements, quality-control summaries and export.

## Implementation

The ledger is a SQLite database with no runtime dependencies. Sample coordinates are stored in a separate table and excluded from export by default; they are included only with `--include-location`. Quality-control flags (`ok`, `duplicate`, `blank`, `crm`) are summarised per batch and analyte, and certified reference material results are reported with their mean and standard deviation.

## Usage

```bash
./lims init lab.db

./lims sample lab.db --id S-001 --kind clay --lat 0.0 --lon 0.0 --region "EXAMPLE"
./lims batch lab.db --instrument ICP-MS --standard "NIST 610" --operator me
./lims measure lab.db --sample S-001 --batch 1 --analyte Li --value 42 --unit ppm
./lims measure lab.db --sample S-001 --batch 1 --analyte Li --value 42.3 --unit ppm --qc crm
./lims custody lab.db --sample S-001 --action registered --actor me

./lims show lab.db --sample S-001
./lims qc lab.db
./lims export lab.db --out measurements.csv
```

Eight tests, all driven through the command-line interface, cover registration, export, quality control, chain of custody and a complete end-to-end workflow.

## Applications

The tool is intended for individual researchers or small groups that need a traceable local registry, for offline environments where no laboratory server is available, and as a data source for a later LIMS.

## Limitations

It is not a web LIMS: there is no user system, access control, audit log or backup service. It does not manage file attachments or raw instrument data, performs no statistical testing, and is a single file that the user must back up.
