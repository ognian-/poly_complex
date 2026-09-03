# Work 878 — Witness lifts are pullback relations before they are maps

Status: complete. Date: 2026-09-03.

The executable finite calculus is
[apoly/finite_witness_lift_calculus.py](apoly/finite_witness_lift_calculus.py),
with evidence in
[evidence/finite-witness-lift-calculus-v1.json](evidence/finite-witness-lift-calculus-v1.json).

## Pullback semantics

For observers `q:W->O`, `q':W'->O'` and a base arrow `f:O->O'`, the
unforced lift object is

\[
L_f=W\mathop{\times}_{O'}W'.
\]

Its projection `L_f->W` is surjective exactly when every source witness has
at least one compatible target witness, and bijective exactly when transport
is uniquely functional.  A base arrow alone determines neither property.
Four fixtures sharing the same base language realize strict, multiply
valued, partial, and empty transport.

## Composition discovery

Sixteen fibre-count panels isolate a distinction hidden by ordinary endpoint
composition.  If the middle and final fibre sizes are `c1,c2`, then

\[
|L_{02}^{\rm direct}|=c_2,
\qquad
|L_{12}\circ L_{01}|=\begin{cases}c_2&c_1>0,\\0&c_1=0,\end{cases}
\]

while the number of witnessed paths is `c1*c2`.  Thus an empty intermediate
fibre can obstruct a direct endpoint lift, and a nontrivial intermediate
fibre survives as path data even when the endpoint relation is unchanged.
This is the first reason the global carrier should remember higher witness
cells rather than only composed maps.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m finite_witness_lift_calculus
```

All 16 checks pass. Archive SHA-256:
`85e02afefb2dc7516d3bf2397df3e1c2a0d7859d9dd2fd125f2b82d32dda7356`.
Report digest:
`f89eb63129d0f9169981f7b9464d1d382338308c53c39f0e5d58c88fe240f5fe`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
