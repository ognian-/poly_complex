# Generalized marked-grove deletion--contraction theorem

Status: proved for finite labelled multigraphs with arbitrary boundary-label
incidence. Date: 2026-09-06.

## Generalized marked datum

A marked network is

\[
 \mathcal N=(G,\ L\xrightarrow{b}V(G),\ \pi),
\tag{GD.1}
\]

where \(L\) is a finite set of boundary labels, \(b\) need not be injective,
and \(\pi\) is a partition of \(L\).  A \(\pi\)-grove is a spanning forest
whose components all carry labels and whose induced partition of labels is
exactly \(\pi\).  Keeping labels distinct after their vertices collide is
essential for contraction.

Let

\[
 P_{\mathcal N}(x)=\sum_{F\text{ a }\pi\text{-grove}}\prod_{e\in F}x_e.
\]

For an edge \(e\), delete it in \(\mathcal N\setminus e\).  In
\(\mathcal N/e\), contract its endpoints and compose \(b\) with the quotient
map.  Parallel edge identities remain distinct; loops created by contraction
are retained and can never enter a forest.

## Theorem

For every edge,

\[
 \boxed{P_{\mathcal N}
 =P_{\mathcal N\setminus e}+x_eP_{\mathcal N/e}.}
\tag{GD.2}
\]

Equivalently,

\[
 P_{\mathcal N}|_{x_e=0}=P_{\mathcal N\setminus e},
 \qquad
 \partial_{x_e}P_{\mathcal N}=P_{\mathcal N/e}.
\tag{GD.3}
\]

The proof partitions groves according to whether they contain \(e\).
Deletion is the identity on the first class.  Contracting \(e\) is a
weight-preserving bijection from the second class after removing \(e\); its
inverse adds \(e\).  Forest acyclicity and the label partition are preserved.

If contraction places labels from distinct \(\pi\)-blocks on one vertex,
then no contracted grove can induce \(\pi\), so the contraction term is zero.
This is a typed collision guard, not an exception to (GD.2).

## Edge cases

- If \(e\) is a graph loop, no grove contains it and the derivative term is
  zero.
- If \(e\) is absent from every support monomial, it is a support loop and
  deletion changes nothing.
- If \(e\) is present in every support monomial, it is a support coloop,
  deletion is zero, and \(x_e\) factors from the polynomial.
- For an ordinary support edge, both terms can be nonzero.

These graph operations and support-matroid operations agree only with these
guards.  In particular a contracted labelled network is not obtained by
silently identifying its boundary labels.

The executable proof covers 6,720 edge panels over five multigraph fixtures,
all maps from three labels to four vertices, and all five label partitions.
It includes loops, parallel edges, ordinary edges, support coloops, and
cross-block collision contractions.

> **Freeze evidence, not ontology.**
