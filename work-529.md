# Work 529 — Nested transport of the identity module

Status: complete. Date: 2026-08-31.

Collapsing `f` first moves both faces to `m` and turns the candidate into
`A B^-1`.  Collapsing `g` then moves it to `r`.  Direct collapse of `{f,g}`
produces exactly the same typed carrier and candidate before free reduction.

The alternate route gives the rooted deck generator

\[
z=[g^{-1}f^{-1}h]_r,
\]

represented by the loop `h` after collapse.  Seven translates
`z^k Sigma`, `-3<=k<=3`, commute exactly with source-to-middle,
middle-to-root, and source-to-root transport.  The enumeration is a
sentinel for the functorial formula; no reduction is used to manufacture
the comparison.

Changing the basepoint from `r` to `u` replaces
`g^-1 f^-1 h` by `h g^-1 f^-1`; the two are related by the recorded tree
conjugation.  Reversing the residual orientation acts by the Laurent-ring
involution

\[
z\longmapsto z^{-1}.
\]

Thus the identity is transported together with its deck action, rather than
as one isolated zero column.  The directed nonunit control is carried along
without ever being promoted to an inverse-bearing path.

> **Freeze evidence, not ontology.**
