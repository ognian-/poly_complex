# Work 838 — Second-order curvature separates a first-order collision

Status: complete. Date: 2026-09-02.

[apoly/second_order_residual_core.py](apoly/second_order_residual_core.py)
defines the exact graded carrier. Canonical evidence is in
[evidence/second-order-residual-core-v1.json](evidence/second-order-residual-core-v1.json).

## Four higher states now coexist

The seed tower has dimensions `(1,2,2,1)`.  Two variants have literally the
same `d1`, `d2`, and first residual `Omega1=d1*d2=0`, but different candidate
`d3` maps.  The valid column `(1,-1)` lies in `ker d2`; the control column
`(1,0)` has

\[
\Omega_2=d_2d_3=(0,1)^T.
\]

Thus second-order curvature strictly refines a complete collision of the
declared first-order carrier.

The format also distinguishes an explicit zero `d3` column from absence of a
degree-three cell.  Finally, identical zero matrices can carry different
species—an attached null cell versus a Peiffer structural law.  Linear data
alone therefore does not reconstruct higher cell state or crossed-module
meaning.

This is an exact linear substrate, not yet a topological realization.  The
next Works ask which parts lift to crossed and presentation geometry.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m second_order_residual_core
```

All 14 checks pass. Archive SHA-256:
`ed9bcfe01ec8563a06aa03b9cab5a162bbbe608810d34a477801cf0154aa928d`.
Report digest:
`69c05e8661561c14ba1c4523aa7b8819065454b6f9fd6caa921e1016a17976c9`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
