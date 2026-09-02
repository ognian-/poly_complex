# Work 803 — Deformation modulo gauge becomes a novelty sieve

Status: complete. Date: 2026-09-02.

[apoly/relation_core_deformation.py](apoly/relation_core_deformation.py)
computes a first-order deformation chart for the exact relation core.
Canonical evidence is in
[evidence/relation-core-deformation-v1.json](evidence/relation-core-deformation-v1.json).

## Twenty tangent directions, four framed gauge directions

Varying each of four coherence faces by any of the five edge-cycle basis
vectors gives a twenty-dimensional tangent space. Every generator satisfies

\[
BA+AB=0.
\]

With named, uniquely ranked cells and the vertex–edge boundary held fixed,
the permitted diagonal gauge contributes four independent face-scaling
directions. The resulting scoped quotient has dimension

\[
20-4=16.
\]

An explicit nongauge tangent introduces new incidence support while remaining
first-order exact. A full diagonal commutator is independently checked to be
tangent, as required.

## The important restraint

This is a novelty sieve, not an existence theorem. A tangent class says that
a proposal survives the linearized square-zero gate. It does not say the
proposal integrates to a finite exact complex. Work 804 tests precisely that
missing nonlinear condition. Changing the framing or allowed gauge group can
also change the quotient and must remain part of the chart key.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import relation_core_deformation as m; print(m.self_check())'
```

Archive SHA-256:
`97011d1f7d61a18788708c0566a32642da8114c0318a95a0f164b2329809bf12`.
Report digest:
`0eda4c1832c313ae28a03240ec7f278f9c9541f3482b9a124c678e6af69c0e43`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
