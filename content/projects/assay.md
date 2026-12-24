---
title: assay
tagline: "An audit layer that binds every numerical claim in a manuscript to a result file and returns a single checkable verdict."
repo: https://github.com/beici-dev/assay
status: active
version: v0.2.1
doi: 10.5281/zenodo.25430549
language: Python
topics: [reproducibility, provenance, audit, geoscience]
featured: true
order: 1
tests: 15
---

## Scientific context

Manuscripts prepared with the assistance of large language models can contain numerical claims that appear plausible but cannot be traced to any result file. Four failure modes recur in practice: values drift between drafts and result files; a claim is arithmetically correct yet omits the validation scheme that produced it; benchmark scores depend on a language-model judge that cannot be reproduced; and failed runs are silently removed from the denominator. Assay is concerned with the audit of such claims rather than with their generation.

## Implementation

Assay is an orchestration layer that composes four independent verification components behind a single protocol. The number gate requires every decimal in the manuscript to be rendered from a named slot in a result file (claimforge). The claim auditor checks numerical provenance and the consistency of the surrounding narrative (sciagent). The deterministic benchmark evaluates geoscience micro-tasks without a language-model judge (geoveribench). The pipeline stage reads research state and gate verdicts (op1-pipeline). Each stage returns `pass`, `fail` or `skip`, and a skipped stage must carry both a reason and a remedy. The aggregate verdict is `PASS` when all stages pass, `REJECT` when any stage fails, and `PARTIAL` when passes are mixed with skips.

## Usage

```bash
git clone https://github.com/beici-dev/assay
cd assay

./assay status
./assay init ./my-paper
ASSAY_SCIAGENT_DIR=/path/to/sciagent ./assay verify ./my-paper
./assay bench
./assay geobench list
```

| Command | Function |
| --- | --- |
| `assay init <dir>` | Create a manuscript project skeleton |
| `assay status` | Report component availability |
| `assay verify [dir]` | Run the full audit and write the verdict |
| `assay bench` | Validate the audit benchmark, or score an auditor |
| `assay geobench` | Run the deterministic geoscience benchmark |
| `assay pipeline` | Read pipeline stage state |

The exit code is 0 for `PASS` or `PARTIAL`, 1 for `REJECT`, and 2 for usage errors, which allows the audit to serve as a continuous-integration gate.

## Applications

Assay is intended for pre-submission checks of numerical claims, for the audit of machine-generated drafts, for continuous-integration gates in manuscript repositories, and for teaching the distinction between provenance and truth.

## Limitations

The number gate establishes provenance, not correctness. The benchmark measures the ability to refuse, not the capability of a model. Assay is an orchestration layer and does not implement the four components it invokes.
