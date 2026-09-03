# Work 941 — coherence has a computable deformation complex

Status: complete. Date: 2026-09-03.

The executable deformation audit is
[apoly/coherence_deformation_complex.py](apoly/coherence_deformation_complex.py),
with evidence in
[evidence/coherence-deformation-complex-v1.json](evidence/coherence-deformation-complex-v1.json).

## Result

On the fourteen-object associahedral chart, arrow phases form `C1`, object
rephasings give the gauge image from `C0`, and square/pentagon holonomies
form the residual map to `C2`.  Before fillers there are eight phase moduli.
Squares alone leave five; pentagons alone leave two; together they leave
none.  This rank profile is identical over `F_2`, `F_3`, `F_5`, and `F_7`.
Every one-edge defect is seen by exactly its two incident coherence faces.

There is a second, unexpectedly sharp result.  Among all 81 normalized
scalar crossing tables on `Z/3`, every table satisfies scalar
Yang--Baxter—because each side crosses the same three labelled pairs.  The
two hexagons cut this space down to exactly three tables,

\[
\beta_k(a,b)=kab\pmod 3,\qquad k=0,1,2.
\]

Thus Yang--Baxter supplies braid consistency, while the hexagons supply the
monoidal block law.  The distinction is visible both as a failed control
and as a `4 -> 1` reduction in tangent dimension.

This is a local deformation chart, not a claim that all nonabelian
coherence deformations are unobstructed.

> **Freeze evidence, not ontology.**
