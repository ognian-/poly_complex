# Work 771 — Candidate-blind homological visibility sieve

Status: complete. Date: 2026-09-02.

[apoly/reflective_homological_sieve.py](apoly/reflective_homological_sieve.py)
tests whether the new observer lattice can improve reflective search without
being allowed to certify its own candidates. Evidence is frozen in
[evidence/reflective-homological-sieve-v1.json](evidence/reflective-homological-sieve-v1.json).

## Blind architecture

The deliberately adversarial benchmark contains 36 opaque candidates and a
separate twelve-item review oracle. The scorer accepts only a numeric
`BlindCandidate`; source inspection confirms that it contains no oracle,
family, hypothesis, truth, or review-target vocabulary. Permuting the oracle
cannot change the ranking.

The first gate is homological: an acyclic candidate receives no cycle rank.
Survivors are ranked using persistence and support together with independent
holonomy, metric, Hessian, ramification, weighted-jet, algebraic, chart
coverage, and failed-gate signals. Six single-channel ablations are frozen.

## What the benchmark shows—and does not show

A topology-only top-twelve list is captured by deliberately strong flat-cycle
and failed-gate decoys and retrieves none of the held-out review targets.
Residual enrichment retrieves all twelve targets, from both seeded frontier
families:

- relative ramification–holonomy probes for root-cover degrees two through
  seven; and
- weighted Hessian/coherence probes for six Catalan parameter shifts.

This perfect separation is a property of this controlled fixture, not an
estimate of performance on unknown mathematics. Its value is architectural:
labels cannot leak into ranking, gate failures are penalized, `H₁` is used as
a sieve rather than a conclusion, and independent observers can make
cross-lineage candidates visible.

Most importantly, the sieve promotes **zero** candidates. Its twelve outputs
are requests for independent reconstruction in Work 772. The oracle labels
mean “intended review target,” never “theorem true.”

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import reflective_homological_sieve as m; print(m.self_check())'
```

All 19 checks pass. Archive SHA-256:
`caa9ef157e09923888529eb5a6ac8b3900ae68f2b8fe4ce0fc281d96c3c3ee77`.
Report digest:
`ca8c1350ba92c70d2495b1066849c53d4392a7ba50c5c64f9ed6e23c06ac9e9a`.

> **Freeze evidence, not ontology.**
