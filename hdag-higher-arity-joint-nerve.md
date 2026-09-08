# Higher HDAG witnesses form a relative-dimensional nerve

Status: general finite nerve theorem, audited in arities three through six at
Work 2063.

A simplex is now admitted only when one addressed source witness restricts to
all of its boundary obligations.  Hence a witness involving `r` alternatives
lives in relative dimension `r-1`; absolute cell dimension is not assigned an
operation.

The complement family gives the canonical obstruction.  For `n` constraints,
let witness set `W_i` contain every token except `i`.  Every proper
intersection is inhabited, including every pairwise fibre, but the total
intersection is empty.  Its joint-witness nerve is

\[
\partial\Delta^{n-1},\qquad \widetilde H_{n-2}(-;\mathbb F_2)=\mathbb F_2.
\]

Adjoining one genuine shared witness fills the top simplex and kills that
class.  A separate three-element homotopy-choice fixture shows the other
direction: three different joint witnesses fill the same combinatorial
simplex.  The nerve therefore detects existence but must decorate its top
cell to retain multiplicity and history.

Evidence: [joint-nerve certificate](evidence/HDAG-higher-arity-joint-nerve-v1.json).
