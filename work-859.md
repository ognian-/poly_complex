# Work 859 — Lozenge twists transport curvature nonlinearly

Status: complete. Date: 2026-09-02.

The executable experiment is
[apoly/lozenge_twist_transport.py](apoly/lozenge_twist_transport.py),
with canonical evidence in
[evidence/lozenge-twist-transport-v1.json](evidence/lozenge-twist-transport-v1.json).

## Exact twist law

For an odd twist `delta`, the inner graded-matrix model verifies

\[
\widetilde d=d+[\delta,-]_s,
\qquad
\boxed{\widetilde F=F+d\delta+\delta^2.}
\]

Sixteen signed coefficient panels and 256 homogeneous basis checks agree
with the direct replacement `A -> A+delta`.  The fixture contains cases in
which the linear term and the quadratic term are separately indispensable;
dropping either produces the wrong curvature.

## Ordered composition

Successive twists by `delta` and `epsilon` agree with the combined twist
`delta+epsilon`, but only because the second differential is already
twisted:

\[
d_\delta\epsilon=d\epsilon+[\delta,\epsilon]_s.
\]

The tested noncommuting fixture has a nonzero ordered cross term
`delta epsilon + epsilon delta`.  A naïve sum of two independent curvature
increments fails.

The twist also preserves the Bianchi obstruction:

\[
\widetilde d\widetilde F=dF.
\]

A separate three-basis graded algebra catches an important boundary.  The
identity `d^2=[F,-]` alone forces `dF` to act centrally, but need not force
`dF=0`: the fixture has `dF=z` nonzero and central.  A genuine Lozenge
algebra avoids this example through its degree-`0..2` truncation; a broader
curved-dg adapter must declare Bianchi separately.

This turns Work 858's observer refinement into a transport law.  It does not
identify all twists up to gauge equivalence or construct a deformation
moduli space.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m lozenge_twist_transport
```

All 17 checks pass across sixteen coefficient panels and 256 homogeneous
basis checks. Archive SHA-256:
`b6b7c39d6e5ad53b52197627f1eaf3d4989c28c5d585e5a9b55e80e42668f097`.
Report digest:
`e0ed5535f9c24007610a10f3e90d629d6c146dd1610e4f9797c9cc766e9c5dfa`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
