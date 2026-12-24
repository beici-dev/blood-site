---
title: mapcheck
tagline: "Evaluation utilities for spatial predictions that report random and blocked cross-validation side by side."
repo: https://github.com/beici-dev/mapcheck
status: active
language: Python
topics: [spatial-cv, evaluation, geostatistics]
featured: true
order: 3
tests: 14
---

## Scientific context

Spatial data are almost always autocorrelated and positive cases are rare. Under random cross-validation a model can appear to predict well because test samples have near neighbours in the training set; the resulting AUC is inflated relative to performance on held-out regions. mapcheck provides blocked spatial folds, buffered training sets, random controls and a single audit report that places the two estimates side by side.

## Implementation

The package reports AUC and Brier scores, calibration tables with expected calibration error, top-k lift and threshold selection (F1 or Youden). `audit` returns random AUC, blocked AUC, their difference, the block size used, and the number of scored and total samples. Folds that cannot be trained are left empty and counted in `n_total` rather than removed.

## Usage

```python
from mapcheck import LogisticRegression, audit, lift, calibration

report = audit(lambda: LogisticRegression(), X, y, lat, lon, block_km=110)
print(report)
# {'random_auc': ..., 'blocked_auc': ..., 'inflation': ...,
#  'block_km': 110.0, 'n_scored': ..., 'n_total': ..., 'positives': ...}

print(lift(y, oof_proba, fractions=(0.1,)))
print(calibration(y, oof_proba, n_bins=10))
```

Any object with `fit(X, y)` and a two-column `predict_proba(X)` can replace the built-in models.

## Applications

Typical uses are prospectivity maps and geochemical anomaly models, land-cover classification, and any prediction in which location is a feature. Reporting both estimates is also useful during review, where the scored denominator often reveals an evaluation that was less demanding than it appeared.

## Limitations

The package does not model, plot or interpret geological data. It depends only on numpy. When positives are very few, both estimates are unstable; the report exposes the denominator rather than resolving that instability.
