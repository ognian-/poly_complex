# Work 981 — typed connectedness exposes three guarded grammar bridges

Status: complete. Date: 2026-09-03.

The search-facing implementation is
[apoly/typed_connectedness_grammar.py](apoly/typed_connectedness_grammar.py),
with frozen output in
[evidence/typed-connectedness-grammar-v1.json](evidence/typed-connectedness-grammar-v1.json).

## Result

The global relation grammar now has three productions: residual-Gram,
operadic graft-product-with-collar, and action/linear-operation-to-norm with a
Tate residual. Every production names its inputs, output, guards, residual,
proved anchors, and open frontier.

Their pairwise compositions make six routes visible. In particular,
residual-Gram plus action/norm suggests an equivariant harmonic fixed-point
route toward the source-facing Kähler frontier; residual-Gram plus the
product collar suggests putting the coupling block on the seam; and the
product collar plus action/norm suggests an arity-organized Cech comparison.
These are candidates, not claims.

Connectedness is a vector—dependency ancestry, typed facet overlap,
guard-wall adjacency, anchor distance, and authority—not a single score.
The scalar visibility ordering is a disposable view, and neither it nor a
grammar production creates an equivalence edge or promotion.
