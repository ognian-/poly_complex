# Work 787 — Pareto observer fingerprints

Status: complete. Date: 2026-09-02.

[apoly/pareto_observer_fingerprints.py](apoly/pareto_observer_fingerprints.py)
implements partial-order separation, minimum observer hitting sets, and
Pareto-aware retention. Evidence is frozen in
[evidence/pareto-observer-fingerprints-v1.json](evidence/pareto-observer-fingerprints-v1.json).

## Observer comparison is not a total ladder

Twelve exact collision patterns span value/jet, plot/topology,
covector/metric, second-jet/connection, endpoint/holonomy, zero-set/ideal,
homology/representation, witness/class, residual rank/image, attribution, and
guard/domain distinctions. Each has at least two legitimate separating
observers, often on incomparable branches.

Exhaustive set cover finds 32 minimum observer packets, each of size seven.
No single observer distinguishes the corpus. For each collision the engine
returns the earliest available separator in the declared partial depth, not a
claim that all observers form one hierarchy.

## A scalar score can miss visible mathematics

After failed gates are removed, seven of the seven admitted campaign
fingerprints happen to be nondominated under the present five channels. A
separate three-point control proves the stronger structural issue: the points

\[
(3,0),\qquad(0,3),\qquad(1,1)
\]

are all Pareto-optimal, but the balanced point is never selected by any
strictly positive bounded linear weighting. The two extremes always beat it
in at least one direction.

Therefore a reflective engine that keeps only scalar-score winners can erase
an unsupported but nondominated direction. Pareto membership still does not
imply truth; it is a safer visibility policy whose survivors retain their
typed witnesses for reconstruction.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import pareto_observer_fingerprints as m; print(m.self_check())'
```

All 17 checks pass. Archive SHA-256:
`3c60ad6d023b8789709094a002b2196b62a4899022b8b3ece75953f011ef1808`.
Report digest:
`8057c337afc532e71346246d56609e3356c9643bfcf0394b03d5ce3ce7687865`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
