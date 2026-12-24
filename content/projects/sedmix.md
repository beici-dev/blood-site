---
title: sedmix
tagline: "Source-mixing inversion for sediments that combines elemental concentrations with isotope compositions."
repo: https://github.com/beici-dev/sedmix
status: active
language: Python
topics: [sedimentology, mixing, source]
order: 8
tests: 15
---

## Scientific context

Sediments are mixtures of sources, and elemental concentrations and isotope compositions constrain the contributions differently. sedmix estimates source mass fractions from end-member compositions under simplex constraints.

## Mathematical formulation

For mass fractions `w` with `Σw = 1` and `w ≥ 0`, element concentrations mix linearly:

```
Σ_j w_j C_j = C_sample
```

Isotope compositions are weighted by `w_j C_j`:

```
δ_mix = Σ_j w_j C_j δ_j / Σ_j w_j C_j
```

For a given `δ_sample` this remains linear in `w`, so an exact least-squares solution under the simplex constraints is available without iteration. The common linear approximation `δ_mix = Σ w_j δ_j` is the special case in which all `C_j` are equal, and is available with `linear=True` for comparison. The solver enumerates active sets: for each subset of end-members it solves the KKT system with `Σw = 1`, checks non-negativity and retains the solution with the smallest residual.

## Usage

```python
from sedmix import EndMember, solve, uncertainty

sources = [
    EndMember("river",  {"Li": 30.0, "d7Li": 5.0, "Cd": 0.10, "d114Cd": 0.2}),
    EndMember("dust",   {"Li": 60.0, "d7Li": 0.0, "Cd": 0.20, "d114Cd": -0.1}),
    EndMember("marine", {"Li": 10.0, "d7Li": 15.0, "Cd": 0.05, "d114Cd": 0.5}),
]
sample = {"Li": 32.0, "d7Li": 5.8, "Cd": 0.11, "d114Cd": 0.25}

fit = solve(sample, sources)
print(fit.weights, fit.rms)

sigma = {"Li": 1.0, "d7Li": 0.2, "Cd": 0.01, "d114Cd": 0.02}
print(uncertainty(sample, sources, sigma, n=200, seed=0))
```

## Applications

The tool is intended for provenance studies of river, aeolian and marine sediments, for tracing the sources of mineral or elemental assemblages, and for assessing how sensitive a conclusion is to the choice of end-members.

## Limitations

The result depends on the end-members. If they are wrong, the inversion is mathematically clean but geologically meaningless. It is not a geochronological method and does not infer transport pathways.
