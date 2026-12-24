---
title: cd-isotope
tagline: "A testable skeleton for cadmium double-spike reduction."
repo: https://github.com/beici-dev/cd-isotope
status: toolkit
language: Python
topics: [isotopes, cadmium, double-spike]
order: 6
tests: 14
---

## Scientific context

Cadmium has several stable isotopes, and double-spike reduction is the standard route to mass-bias-corrected ratios. The reduction is easy to perform once in a spreadsheet and difficult to reproduce later. cd-isotope provides a testable skeleton in which the raw ratios, the double-spike composition and the fractionation correction are explicit steps rather than ad hoc cells.

## Implementation

The repository contains the reduction steps and fourteen tests that cover the individual steps and their boundary conditions.

## Applications

The project is intended for teaching and reproducing cadmium isotope reduction, as a starting point for other double-spike systems, and as a check of the denominators, exponents and mass-bias parameters used in a reduction.

## Limitations

It is a skeleton rather than a production reduction package. It does not control the instrument, integrate peaks, or replace the reference materials and laboratory calibration required for real samples.
