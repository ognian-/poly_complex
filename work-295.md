# Work 295 — Transforming the Coupled Symbolic Cycle

Status: complete.

Date: 2026-08-28.

The trillion-index local system remains symbolic under restriction, tiling,
reindexing, seam transport, and extraction.

- Five ordinary and five seam-crossing path restrictions have rank
  `2(L-1)` and homology `(2,0)`.  A proper path cannot reflect global
  holonomy, even when it contains the chosen seam.
- Tiling by 256 gives 3,906,250,000 tiles.  Intratile edges, intertile edges,
  and the one seam still sum symbolically to exactly `N`.
- A cyclic shift transports the seam from `(N-1,0)` to `(s-1,s)` and
  preserves incidence and holonomy.  Dropping or duplicating the swap seam
  changes the result to trivial holonomy and is rejected.
- A noninvolutive order-three control proves that orientation reversal must
  replace `M` by `M^-1`; retaining `M` is not a generic legal rewrite.

Extraction checks coefficient ring, fiber rank, cyclic incidence, and
holonomy before evaluating cost.  Three cheaper-looking but mistyped
candidates are rejected; tiled and rotated swap implementations remain
eligible, and the tiled one is selected.  The result is a lazy strategy
descriptor, not an ambient matrix.

```text
report identifier  Coh_poly/work295-coupled-local-system-transformations/v1
report digest      9582471f31e2dc19768ebdf0aa02fc7262f3ade5e9b2124bec1a4eb6a1ff3d01
source             7df5c9406f9a1d3da1f9e1e5d9a1a63f6a861c695d6f24c09ccba6537c1770f1
```
