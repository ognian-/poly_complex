# The coefficient/window pro-grid

Status: exact finite schema and checked panels. Date: 2026-09-07.

Define

\[
 W_{r,d}=(\mathbb Z/3^r)^{3^d}.
\]

Coefficient reduction `rho` lowers `r`.  The exponent-selection fold `tau`
lowers `d` by retaining coordinates divisible by three.  Their squares
commute, `tau phi=id`, and an upper window is reconstructed from its lower
window plus `2*3^d` residual coordinates.

The ranks and fibre cardinalities remain symbolic, so the laboratory does
not materialize a large cell family.  Precision and exponent depth are
independent axes; their commuting grid is the data from which topology can
be constructed.

A commuting diagram alone is not yet an inverse limit or a completion.

Evidence: [certificate](evidence/pro-window-commuting-grid-v1.json).

> **Freeze evidence, not ontology.**

