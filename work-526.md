# Work 526 — Typed identity-complex format v3

Status: complete. Date: 2026-08-31.

The additive v3 format makes a distinction that ordinary incidence cannot:

~~~text
identity candidate  boundary-cancelling data on the 2-skeleton, still unfilled
structural law      Peiffer coherence already imposed by crossed-module semantics
three-cell filler   an actual cell attached along a candidate, possibly through p(z)
~~~

The candidate `Sigma=A (^{f}B)^-1` has empty based edge boundary and
linearization `(1,-1)`.  Its boundary cancellation does not create a cell.
The open and filled archives therefore differ in their `three_cells` list,
not in the candidate itself.

An attachment polynomial is stored canonically as Laurent coefficients.
This anticipates cells along `p(z) Sigma` without deciding in advance which
polynomials are important.

Validation checks composable based words, explicit edge invertibility, the
acyclic ordered fold forest, nonzero candidate linearization, structural-law
state, filler references, canonical Laurent support, and explicit exclusion
of the directed nonunit control from groupoid inversion.  Twenty-four hostile
mutations are rejected.

No v1 or v2 format or evidence file is changed.

> **Freeze evidence, not ontology.**
