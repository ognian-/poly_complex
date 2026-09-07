# A Pluecker circuit survives four coefficient views

For columns

\[
 (1,0),(0,1),(1,1),(1,2),
\]

the six ordered minors are `(1,1,2,-1,-1,1)`.  The `Gr(2,4)` relation has
three terms

\[
 p_{12}p_{34}-p_{13}p_{24}+p_{14}p_{23}
 =1+1-2=0.
\]

The same circuit has the following typed shadows.

| coefficient view | three terms | circuit condition |
|---|---|---|
| exact integers | `(1,1,-2)` | ordinary sum is zero |
| sign hyperfield | `(+,+,-)` | hyper-sum contains zero |
| Krasner hyperfield | `(1,1,1)` | hyper-sum contains zero |
| tropical hyperfield via `v_2` | `(0,0,1)` | minimum occurs twice |

This gives the Pluecker/matroid lineage a native coefficient ladder rather
than a loose analogy.  The valuation leg is orthogonal to the sign-to-support
chain; an enriched packet can retain both.

Forward transport is all that is asserted.  A shadow relation does not prove
realizability over the source field and does not reconstruct its minors.

Evidence: [exact certificate](evidence/Pluecker-hyperfield-ladder-v1.json).

> **Freeze evidence, not ontology.**
