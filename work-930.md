# Work 930 — comparison and refinement form a signed nested fold

Status: complete. Date: 2026-09-03.

The constructions are in
[apoly/comparison_refinement_bisimplicial.py](apoly/comparison_refinement_bisimplicial.py),
with evidence in
[evidence/comparison-refinement-bisimplicial-v1.json](evidence/comparison-refinement-bisimplicial-v1.json).

## Functorial refinement

A strict functor of actual comparison categories induces a normalized-nerve
chain map, including when some nonidentity source arrows become degenerate
identities.  A product refinement of a directed interval with a `C2`
comparison groupoid projects functorially to both factors and retains both
direction and isotropy.

For every finite witness/base map in a broad bounded census, codiscrete
ComparisonNerve commutes degreewise with base change:

\[
S\times_T W^{\times_T(n+1)}
\cong
(S\times_TW)^{\times_S(n+1)}.
\]

This formal identity does not say that every paired semantic presentation
or arrow is jointly admissible; that remains a realization obligation.

## Bisimplicial nested fold

Keeping comparison degree and presentation-refinement degree independent
produces a bicomplex.  On bidegree `(p,q)`, its total differential is

\[
d_{\rm tot}=d_{\rm comparison}+(-1)^p d_{\rm refinement}.
\]

The signed totalization squares to zero and the tested interval/refinement
total complex is contractible.  Omitting the sign leaves twice the cross
term: it fails in odd characteristic while disappearing accidentally in
characteristic two.

Thus nested fold orientation is structural, not bookkeeping.  Comparison
and refinement can remain separate searchable axes without enumerating
their interleavings.

> **Freeze evidence, not ontology.**
