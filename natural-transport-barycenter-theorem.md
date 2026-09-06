# Natural transportation-barycenter theorem

Status: proved for every nonempty finite rational transportation polytope.
Date: 2026-09-06.

For a finite bipartite support (G\subseteq X\times Y) and feasible rational
marginals (a,b), let

\[
 \mathcal T_G(a,b)=\{w\in\mathbb Q_{\geq0}^{E(G)}:A_Gw=(a,b)\}.
\]

This is a bounded rational polytope with a finite nonempty set of rational
vertices (V_G(a,b)).  Define

\[
 \boxed{W_G(a,b)=\frac1{|V_G(a,b)|}\sum_{v\in V_G(a,b)}v.}
\tag{1494.1}
\]

Then (W_G(a,b)) is a rational supported receiver with marginals (a,b),
and it is natural under every typed relabelling of the two shores.  Indeed,
a relabelling affinely permutes the transportation polytope and its vertex
set, so it transports their arithmetic mean.

For square supports with unit marginals, the vertices are precisely the
supported permutation matrices.  Formula (1494.1) therefore specializes to
the perfect-matching barycenter of Theory 78.  The new receiver also applies
to unequal shore sizes and nonuniform rational marginals.

The theorem does not extend across an empty Hall cone, and it does not say
that vertex barycenters commute with relational composition.  The latter is
a separate higher-coherence question.  Exact enumeration on all feasible
members of the prospectively frozen panel confirms the marginals,
support-union property, rectangular naturality, and square specialization.

> **Freeze evidence, not ontology.**
