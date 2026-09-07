# A checkable finite PL shrinking certificate

Status: exact construction and verifier. Date: 2026-09-07.

Let (D_1,\ldots,D_m) be pairwise-disjoint closed intervals in ([0,1]).
Choose pairwise-disjoint open collars (W_i) whose closures lie in saturated
members of the quotient-control cover, and choose target intervals
(T_i\subset D_i) subordinate to the small-image cover.  On every collar,
linearly interpolate

\[
 (\partial_-W_i,\partial_-W_i),
 (\partial_-D_i,\partial_-T_i),
 (\partial_+D_i,\partial_+T_i),
 (\partial_+W_i,\partial_+W_i),                 \tag{FPC.1}
\]

and use the identity elsewhere.  Strict nesting makes every local slope
positive.  Disjoint collars make the local definitions agree, hence (FPC.1)
is a global PL self-homeomorphism.  It fixes every collar boundary, sends
(D_i) exactly onto (T_i), and has support in (igcup_iW_i).

This gives a finite certificate format:

\[
 (D_i,W_i,T_i;\text{ordered PL vertices},\text{positive slopes},
   \mathcal U,\mathcal V).                                  \tag{FPC.2}
\]

Unlike a mesh sample, all assertions in (FPC.2) reduce to exact rational
inequalities and endpoint equations.  The supplied three-fibre example has
thirteen nontrivial PL segments.  The executable verifier checks disjointness,
nested targets and collars, positivity, exact images, support, and both cover
ports.

The theorem proved by the same interpolation is: every finite decomposition
of an interval into finitely many disjoint closed interval fibres and
singleton complements is strongly shrinkable.  This is intentionally a
low-dimensional positive laboratory, not a claim that a finite collection of
arbitrary cell-like subsets of a manifold has such disjoint collars.

The certificate will be reusable as a finite fibre inside indexed and nested
folds.  It is also a model of what a heuristic search may propose and a native
checker may promote.

> **Freeze evidence, not ontology.**
