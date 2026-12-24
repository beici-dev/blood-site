---
title: clay-xrd
tagline: "Peak identification and mineral interpretation for clay X-ray diffraction patterns."
repo: https://github.com/beici-dev/clay-xrd
status: active
language: Python
topics: [xrd, clay, mineralogy]
order: 7
tests: 19
---

## Scientific context

Clay minerals give overlapping reflections, and identification from an oriented mount depends on d-spacing, sample treatment (air-dried, ethylene glycol, heated) and relative intensities. Manual interpretation is slow and operator-dependent. clay-xrd implements peak detection, d-spacing conversion and phase matching as separate, testable steps.

## Implementation

| Function | Purpose |
| --- | --- |
| `d_spacing(two_theta)` | Bragg's law for Cu Kα: 2θ to d |
| `two_theta_from_d(d)` | The inverse conversion |
| `find_peaks(x, y, min_prominence=0.02)` | Local maxima with prominence filtering |
| `identify(d_values, treatment)` | Match against reference spacings (air, glycol, heated) |
| `smectite_expansion(air_d, glycol_d)` | Peak shift after ethylene glycol treatment |
| `classify_treatment(air_d, glycol_d, heated_d)` | Mineral interpretation from the three treatments, with a confidence level |

A synthetic pattern with peaks at 15, 10, 7.15, 4.26 and 3.34 Å is recovered by the test suite, which also verifies the resulting mineral assignment. Nineteen tests cover peak positions, conversion, expansion behaviour, treatment-combination logic and this end-to-end case.

## Usage

```bash
python3 -m clay_xrd pattern.csv --treatment glycol
```

```bash
# Compare air-dried, glycolated and heated patterns in one run
python3 -m clay_xrd air.csv --glycol glycol.csv --heated heated.csv
```

The CSV file requires two columns, `two_theta,intensity`.

```python
from clay_xrd import find_peaks, identify, smectite_expansion

peaks = find_peaks(two_theta, intensity)
print([(p.d, p.prominence) for p in peaks])
print(identify([p.d for p in peaks], "air"))
print(smectite_expansion([15.0, 10.0], [17.0, 10.0]))  # 2.0
```

## Applications

The package is used for phase identification on oriented, glycolated and heated mounts, for screening large sample sets before quantitative analysis such as Rietveld refinement, and in combination with coda-lite when mineral proportions are treated as compositional data.

## Intended users

The package is written for graduate students beginning work in clay mineralogy, for undergraduates entering a laboratory, and for non-specialists who need to review a clay XRD interpretation. It supports a defensible routine interpretation under the three standard treatments, makes the evidence and confidence of each conclusion explicit, and indicates when expert review is required. It does not replace training in sample preparation or instrument operation, quantitative phase analysis, or the judgement of an experienced mineralogist.

## Limitations

The method is not quantitative: it performs no Rietveld refinement, full-pattern fitting or relative abundance estimation. Reference d-spacings are common indicative values rather than an exhaustive IMA list, and the 7 Å ambiguity between kaolinite and chlorite requires heated treatment. Instrument zero offset, sample displacement and preferred orientation are not corrected, and prominence is an approximation.
