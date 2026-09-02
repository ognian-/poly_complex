# Work 831 — Reflectivity acquires an optional presentation fibre

Status: complete. Date: 2026-09-02.

[apoly/presentation_reflective_chart.py](apoly/presentation_reflective_chart.py)
extends the existing Theory 54 key without altering it. Canonical evidence is
in [evidence/presentation-reflective-chart-v1.json](evidence/presentation-reflective-chart-v1.json).

## The witness fibration composes operationally

Eleven presentation fields implement the ten chartered lens categories:
based words, abelian/Smith data, representation residuals, group-ring and
specialized Fox data, Fitting strata, syzygies, branch lattices, presentation
transport, descent degree, and rank/metric frame.

They form an optional second fibre over the optional exact-ranked Theory 54
fibre. An empty presentation fibre forgets losslessly. A populated one emits
a receipt for every field; twelve single-coordinate variants remain twelve
keys even though projection merges them to one Theory 54 key. Duplicate
derivations retain multiplicity, and equal keys with unequal semantic
digests are rejected.

Twelve productions impose dependency and admission gates. In particular,
twisted homology requires exact relator residuals, a syzygy requires both
word and Fox provenance, and descent records the degree at which it holds.
This is finite evidence for composable witness fibres, not yet a global
categorical fibration theorem.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m presentation_reflective_chart
```

All 16 checks pass. Archive SHA-256:
`acb915ba933420944c1b49a13c6097ac486d22ac2dd5937f3992778696ca0815`.
Report digest:
`96f04c8b2ed3d100ffef9739abaf2f2c3ad4198f81338bc8f173ffeb45520030`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
