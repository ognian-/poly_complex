# Work 621 — Typed metric adapters

Status: complete. Date: 2026-09-01.

The metric lineages now meet through exact but lossy adapters, not a common
metric ontology.

The strongest new bridge is Cauchy–Binet. For any real boundary matrix
\(D\),

\[
\boxed{
e_j(DD^{\mathsf T})
=\sum_{|I|=|J|=j}\det(D_{I,J})^2.}
\]

Thus Hodge spectral coefficients are Archimedean sums of squared
determinantal minors. Factorization/Fitting geometry retains the ideal,
divisibility, base-change, and scheme structure of those minors; Hodge
geometry aggregates their sizes after a metric embedding. Every minor order
of all four boundaries in the \((N,d,A,m)=(3,1,1,2)\) cover satisfies the
identity exactly.

Neither side reflects the other:

\[
(5,5)(5,5)^{\mathsf T}=(1,7)(1,7)^{\mathsf T}=50,
\]

but their entry ideals are \((5)\) and \((1)\). Conversely \((1,1)\) and
\((1,2)\) both generate \((1)\), while their Hodge values are \(2\) and
\(5\). The first pair even has the same support and algebraic dual graph.

Eight metric types are now explicit:

1. support graph;
2. algebraic support-dual graph;
3. cellular Hodge;
4. Euclidean cell;
5. declared abstract simplex;
6. directed operation cost;
7. ETP proof length/area;
8. EML jet pullback.

Thirteen adapters record their construction, preserved data, loss, and
whether reversal is authorized. Notably:

- a support dual of \(X_A\) is algebraic incidence, not a geometric dual
  cellulation, because regularity is not known;
- two unit rhombi have the same cycle graph and graph distances while their
  angles, diagonals, and areas differ;
- one operation diamond can have the same one-skeleton with or without a
  proof 2-cell, so graph length does not determine proof area;
- EML's \(J^{\mathsf T}GJ\) and cellular \(D^{\mathsf T}GD\) share a Gram
  pattern, but one measures a semantic jet and the other cellular incidence;
- fold transport is the one reversible metric adapter when its Gram matrix
  is transported explicitly;
- object-per-dimension Hodge coupling sees adjacent dimensions but not the
  Hopf/cup/Whitehead data exposed in Work 620.

The result is genuine unification: common constructions can transfer
lemmas, while every loss remains visible.

> **Freeze evidence, not ontology.**
