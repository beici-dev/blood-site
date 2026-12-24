---
title: "The generation side is crowded; the verification side is thin"
date: 2026-12-19
summary: "Assay treats refusal as the deliverable: a research workflow that will not produce a number without provenance."
lang: en
---

In 2026, the loudest open-source projects are agent harnesses, skill ecosystems and vertical agents. They all do the same thing: make AI produce more.

But production is not the bottleneck anymore. Credibility is.

A number can come perfectly from a result file and still mislead the reader:

- it may have been copied from an old log and, after rounding, differ from the current result by one significant digit;
- it may be arithmetically right but silent about the split: on spatially autocorrelated data the same data gives 0.931 under a random split and 0.881 under a blocked one;
- it may carry a non-reproducible score from an LLM judge;
- failed calls may be quietly dropped from the denominator, so the reported score looks better than it is.

These are not arithmetic errors. They are breaks in the reporting chain.

## A research stack that refuses

Assay is an orchestration layer that composes four independent verification tools into one pipeline with a single verdict:

| component | role |
| --- | --- |
| claimforge | number gate: every decimal must be rendered by a named slot from a result file |
| sciagent | claim audit: number tracing plus reporting rules |
| geoveribench | deterministic benchmark: geoscience micro-tasks, no LLM judge |
| op1-pipeline | research pipeline: stage state and gate |

The claim is one sentence: **a verifiable research workflow is not one that produces results faster, but one that refuses to produce results when a number has no provenance.**

## Three real results

1. **A demo paper**: the real toolchain returns PASS. Worth recording is the first run: the auditor refused the manuscript because "an AUC is reported and no validation scheme is described". It passed only after the report was completed. Refuse first, then release.
2. **An audit bench** (14 cases testing whether an auditor *should refuse*): the reference auditor catches 5/5 REJECT cases with 0 misses, but is only 11/14 exact. Both false rejects are known rough edges: years, interpreter versions and digits inside URLs are treated as unexplained numbers, and an interval written with an en dash is not recognised. The cases are kept, not deleted.
3. **A real 26-stage research project**: number gate, claim audit and stage state all pass.

## The honest part

- 14 cases validate the protocol, not the auditor;
- the claim rules match English wording only;
- the rules, the cases and the auditor share one author: this is a self-evaluation and needs external replication;
- the gate proves **provenance**, not **truth**.

## Who it is for

Researchers writing papers, people building AI research tools, and anyone who wants the numbers in a paper to be checkable.

Repository: https://github.com/beici-dev/assay

Audit cases are the most welcome contribution: a manuscript that should be refused and is not is worth more than a pretty feature.
