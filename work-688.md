# Work 688 — The distortion form is a transported cocycle

Status: complete. Date: 2026-09-01.

This Work establishes the algebraic spine of the campaign.  For a typed map

\[
J:(A,G_A)\longrightarrow(B,G_B)
\]

define its full metric distortion form by

\[
\Delta_J=J^{\mathsf T}G_BJ-G_A.
\]

For composable maps (K:C\to A) and (J:A\to B), exact expansion gives

\[
\boxed{\Delta_{JK}=K^{\mathsf T}\Delta_JK+\Delta_K.}
\tag{688.1}
\]

Thus distortion is not an invariant scalar attached independently to each
arrow.  It is a symmetric-form-valued transported additive cocycle.

The executable certificate is
[`apoly/distortion_cocycle.py`](apoly/distortion_cocycle.py), with archive
[`evidence/distortion-cocycle-v1.json`](evidence/distortion-cocycle-v1.json).

## Exact bounded evidence

Before querying (688.1), the module freezes 48 rational chains containing 144
typed maps of dimensions one through four.  It then verifies:

- all 48 two-arrow cocycle squares;
- all 48 three-arrow parenthesizations and the complete three-term path sum;
- all 48 independent source/target frame changes;
- all 48 identity defects; and
- 32 positive-semidefinite scalar closure controls.

Under source frame (P) and target frame (Q), with

\[
J'=Q^{-1}JP,qquad G_A'=P^{\mathsf T}G_AP,qquad
G_B'=Q^{\mathsf T}G_BQ,
\]

the defect obeys the strict congruence law

\[
\Delta_{J'}=P^{\mathsf T}\Delta_JP.
\tag{688.2}
\]

Consequently rank and inertia are intrinsic under the declared source-frame
change, while literal matrix entries are not.

## Necessary boundaries

Four controls prevent stronger but false readings.

1. The isometric embedding

   \[
   \mathbb R\hookrightarrow\mathbb R^2,qquad x\mapsto(x,0)
   \]

   has zero defect but is not invertible.  Zero defect means an isometric
   embedding on the declared source, not automatically an isomorphism.

2. Two nonzero defects may cancel.  With identity scalar maps and metrics
   (1\to2\to1), the consecutive defects are (+1) and (-1), but the
   composite defect is zero.

3. Squared Frobenius norms do not obey (688.1).  Scalarization may be useful
   for optimization, but is not the compositional residual.

4. The same defect occurs for the distinct metric pairs (1\to2) and
   (4\to5).  The defect alone is not conservative; it becomes meaningful
   only relative to its typed map and one of the endpoint metrics.

The intermediate metric is checked literally before composition.  Merely
matching matrix dimensions is rejected.

## Consequence for the associahedral campaign

Every path of reassociations now has a canonical transported defect sum.
If two paths have the same composite adapter, their total defect forms agree.
Squares and pentagons can therefore test genuine metric coherence without
requiring each edge to be an isometry.  A nonzero path discrepancy must come
from unequal composite adapters, incompatible endpoint metrics, or an
incorrect transport—not from a failure of the cocycle identity itself.

## Reproduction

```bash
python apoly/distortion_cocycle.py
```

The frozen report digest is

```text
22664ef8c174bd9c308e33644e3e160840aa10606541a5a13cf38035a96b2449
```
