---
title: beici-core
tagline: "A shared core for data models, units, provenance, export and uncertainty propagation across the beici tools."
repo: https://github.com/beici-dev/beici-core
status: toolkit
language: Python
topics: [data-model, units, provenance, uncertainty]
order: 5
tests: 15
---

## Scientific context

Independent geoscience tools tend to reimplement input and output, unit handling, error handling and export, which produces inconsistent behaviour across a project. beici-core extracts the shared layer: a `Sample → Measurement → Result` data model, explicit units and dimensional conversion, provenance objects (instrument, reference material, calibration batch, code commit), CSV/JSON/LaTeX export, and Monte Carlo uncertainty propagation.

## Implementation

A `Measurement` carries an analyte, a quantity with an explicit unit, a provenance record, an uncertainty and a limit of detection. Quantities convert between compatible units and raise on incompatible dimensions. `propagate` evaluates a derived quantity by Monte Carlo and returns the median, standard deviation and the number of dropped samples, so that a truncated distribution is visible in the result.

## Usage

```python
from beici_core import Measurement, Provenance, Sample, unit, to_csv

sample = Sample(id="S-001", kind="marine sediment")
m = Measurement(
    sample=sample,
    analyte="Li",
    quantity=unit("ppm").quantity(42.0),
    provenance=Provenance(instrument="ICP-MS", standard="NIST 610",
                          calibration_batch="2026-12-A", commit="abc1234"),
    uncertainty=1.2,
    lod=0.5,
)
print(m.quantity.to("wt%").value)   # 0.0042
to_csv([m], "out.csv")
```

```python
from beici_core import propagate

out = propagate(lambda li: li * 2, {"li": 42.0}, {"li": 1.2}, n=10000, seed=0)
print(out.p50, out.sigma, out.n_dropped)
```

## Applications

The library is intended for instrument data ingestion, in which units, detection limits, reference materials and calibration batches are recorded together; for manuscript tables exported from a single source rather than transcribed; for uncertainty intervals of derived geochemical quantities; and as a common substrate for the other beici projects.

## Limitations

It is a shared core rather than a complete laboratory information-management system. Provenance records who produced a value; it does not establish that the value is correct.
