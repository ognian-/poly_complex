# Work 925 — the comparison residual splits semantically from coverage

Status: complete. Date: 2026-09-03.

The exact chain models are in
[apoly/comparison_residual_triangle.py](apoly/comparison_residual_triangle.py),
with evidence in
[evidence/comparison-residual-triangle-v1.json](evidence/comparison-residual-triangle-v1.json).

## Residual triangle

Write `A` for the normalized nerve of actual comparisons, `B` for its
codiscrete formal envelope, and `C` for the target complex.  The maps

\[
A\xrightarrow f B\xrightarrow g C
\]

produce three residuals:

\[
R_{\rm sem}=\operatorname{cofib}(f),\qquad
R_{\rm total}=\operatorname{cofib}(gf),\qquad
R_{\rm cov}=\operatorname{cofib}(g).
\]

The stable octahedral calculus gives

\[
\boxed{R_{\rm sem}\longrightarrow R_{\rm total}
\longrightarrow R_{\rm cov}\longrightarrow\Sigma R_{\rm sem}.}
\]

The campaign proves its finite chain shadow explicitly.  For nine finite
comparison categories and three coefficient fields, the canonical map
`Cone(f)->Cone(gf)` is a chain map and its cone has the same tested homology
as `Cone(g)`.  Covered chaotic envelopes have zero coverage residual while
semantic loops remain visible.

## Homological sieve

Four exact examples realize successive first obstruction degrees:

\[
\begin{array}{c|l}
-1&\text{empty witness fibre},\\
0&\text{two disconnected witnesses},\\
1&\text{two parallel comparison arrows},\\
2&\text{face-poset nerve of a tetrahedron boundary}. 
\end{array}
\]

The last category has classifying space the barycentric subdivision of
`S^2`: its lower reduced homology vanishes and its degree-two class survives.
Thus a homological sieve can point to the first missing semantic dimension
rather than merely report that realization failed.

The general stable statement retains the hypotheses of a stable category
with the relevant geometric realizations and cofibers.  No analytic
coefficient theory is inferred from the finite computation.

> **Freeze evidence, not ontology.**
