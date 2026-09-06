# Prescribed-marginal complex theorem

Status: proved over (\mathbb Q) for every finite bipartite support. Date:
2026-09-06.

Let (G\subseteq X\times Y) have edge set (E), and let

\[
 A_G:\mathbb Q^E\longrightarrow\mathbb Q^X\oplus\mathbb Q^Y
\]

send an edge to the sum of its two endpoints.  If (G) has (c) connected
components, including isolated vertices, then

\[
 \operatorname{rank}A_G=|X|+|Y|-c,
\]

\[
 \dim\ker A_G=|E|-|X|-|Y|+c,
 \qquad
 \dim\operatorname{coker}A_G=c.
\tag{1492.1}
\]

On each connected component, the vector that is (+1) on the (X)-shore
and (-1) on the (Y)-shore is a row relation.  A spanning tree supplies
(|V|-1) independent columns, so these are all the relations.  It follows
that prescribed marginals ((a,b)) lie in the rational linear image exactly
when

\[
 \sum_{x\in C\cap X}a_x=\sum_{y\in C\cap Y}b_y
\tag{1492.2}
\]

for every component (C).

The kernel is the space of signed transport circulations: it records
alternative histories with the same marginals.  The cokernel records one
mass-balance equation per component.  Their determinant-line combination is

\[
 \det\ker A_G\otimes(\det\operatorname{coker}A_G)^\vee.
\]

This is only the linear skeleton.  A linearly compatible marginal can still
fail to have a nonnegative transport.  That failure belongs to the positive
cone and will be measured by Hall--Farkas cuts, not mislabeled as additional
linear homology.

The frozen twenty-four-support panel verifies (1492.1) exactly on square,
rectangular, connected, disconnected, cyclic, and sparse examples.

> **Freeze evidence, not ontology.**
