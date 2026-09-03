# Work 916 — HN polygons admit a metric-decreasing slope fold

Status: complete. Date: 2026-09-03.

The bounded combinatorial laboratory is
[apoly/hn_polygon_fold.py](apoly/hn_polygon_fold.py), with evidence in
[evidence/hn-polygon-fold-v1.json](evidence/hn-polygon-fold-v1.json).

## 1. Balancing fold

Represent a Harder--Narasimhan polygon by its descending slope vector

\[
\lambda=(\lambda_1\ge\cdots\ge\lambda_n).
\]

A unit balancing fold moves one unit from a higher slope to a lower slope
and re-sorts.  It preserves total rank-degree endpoint and moves downward in
polygon dominance.  Every nontrivial move strictly decreases

\[
\boxed{E(\lambda)=\sum_i\lambda_i^2.}
\tag{916.1}
\]

On all descending integer vectors of lengths two through five with entries
between `-3` and `3`, Work 916 finds:

\[
\boxed{
\mu\preceq\lambda
\quad\Longleftrightarrow\quad
\mu\text{ is reachable from }\lambda
\text{ by balancing folds}.}
\tag{916.2}
\]

This is a bounded realization of the majorization grammar.  It does not
replace the classical general theorem.

## 2. Rank-two center/separation theorem

For two slopes, write

\[
c=\frac{\lambda_1+\lambda_2}{2},
\qquad
s=\frac{\lambda_1-\lambda_2}{2}\ge0.
\]

At fixed endpoint, polygon dominance is exactly

\[
\boxed{s_{\rm candidate}\le s_{\rm source}.}
\tag{916.3}
\]

Thus a feasible rank-two HN change is a contraction of separation around a
fixed center.  This is the same coordinate fold found in Work 903's
rank-one harmonic endpoints,

\[
(\lambda_-,\lambda_+)=(c-s/2,c+s/2),
\qquad s=\pi\operatorname{arsinh}(x),
\]

but only at the coordinate level.  The harmonic-path and Fargues--Fontaine
moduli are not identified.

## 3. Source theorem interface

The Fargues--Fontaine source theorem says that, for its declared semistable
graded pieces, the HN polygon inequalities are sufficient for extension and
multistep-filtration realization.  Work 916 supplies an exact search grammar
for the polygon side and retains that geometric realization as a sourced
edge.

Multiple balancing paths frequently reach the same polygon.  They are proof
geometry, not duplicates to erase; the persistent forest retains them.

The result offers concrete comparative models for Kahler Conjectures 3.4
and 7.10, but proves neither a Bridgeland slicing nor a harmonic-path
bijection.  No historical Work is replayed.

> **Freeze evidence, not ontology.**
