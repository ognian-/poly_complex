# A relative address for response and information jets

Status: scoped schema. Date: 2026-09-04.

The response-jet campaign adds two independent coordinates to the existing
object-per-relative-dimension address:

\[
 \mathcal O(D;a,b,e,q,r;j,p\mid C).
\]

Here `D` is support, `a` operation arity, `b` exposed-boundary rank, `e`
cumulative eliminated rank, `q` chain/Čech degree, `r` coherence or proof-cell
degree, `j` retained jet order, `p` deformation-parameter rank, and `C` the
carrier type.

This is an address, not a claim that all eight entries are Euclidean or
topological dimensions.

## Independent motions

- A relative response fold changes `(b,e)` with `b+e` fixed, while retaining
  `(j,p)` on a fixed conductance chart.
- Jet truncation changes `j` and nothing else.
- A root-label diagonal pullback changes `p` from edge-occurrence count to
  root-parameter count, retaining `(b,e,j)` and recording its tangent kernel.
- Passing from response to a determinant/forest observer changes `C`; its
  order-`j` log jet is the order-`j` cumulant tensor.
- ETP coefficient enrichment changes `j` without raising proof-cell degree
  `r`.
- Work2 retains schedule and filler degree `r` even when every terminal jet
  coordinate is equal.

The observer cube crossed with the jet truncation chain is therefore a small
prototype of an addressed double category: horizontal arrows are relative
folds, vertical arrows are truncations, and their squares commute.  Root
sharing and observer changes form additional, generally lossy, directions.

> **Freeze evidence, not ontology.**

