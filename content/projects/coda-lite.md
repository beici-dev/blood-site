---
title: coda-lite
tagline: "A minimal implementation of compositional data analysis: closure, log-ratio transforms, Aitchison distance and zero replacement."
repo: https://github.com/beici-dev/coda-lite
status: active
language: Python
topics: [compositional-data, geochemistry]
order: 4
tests: 15
---

## Scientific context

Geochemical data are compositional: the components sum to a fixed total and therefore carry relative information only. Applying standard statistics to raw proportions induces spurious correlation through closure. coda-lite implements the transformations and distances commonly used before modelling such data.

## Implementation

| Function | Purpose |
| --- | --- |
| `closure(x)` | Close to unit sum |
| `clr / clr_inv` | Centred log-ratio and its inverse |
| `alr / alr_inv` | Additive log-ratio with a chosen reference |
| `ilr / ilr_inv` | Isometric log-ratio with a Helmert partition |
| `aitchison_distance(x, y)` | Aitchison distance (Euclidean distance of clr) |
| `multiplicative_replacement(x, delta)` | Multiplicative zero replacement; `delta` should derive from the detection limit |
| `variation_matrix(X)` | Variation matrix (samples × components) |

## Usage

```python
from coda import clr, ilr, aitchison_distance, multiplicative_replacement

x = multiplicative_replacement([0.5, 0.0, 0.5], delta=1e-3)
print(clr(x))
print(aitchison_distance(x, [1/3, 1/3, 1/3]))
```

## Applications

The library is used to transform major- and trace-element data before modelling, to analyse mineral or grain-size compositions, to compare samples with Aitchison rather than Euclidean distance, and to make sub-detection-limit replacement explicit.

## Limitations

Robust statistics (median centre, robust covariance), EM estimation of zeros and model-based zero treatment are not implemented. `ilr` uses a fixed Helmert partition; alternative partitions can be constructed manually from `clr`. `variation_matrix` uses the sample variance (`ddof=1`).
