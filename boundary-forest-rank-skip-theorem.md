# Boundary forest-of-groves rank-skip theorem

## Setup

Let (G=(V,E)) be a finite connected undirected loopless multigraph.  Give
each edge (e) an indeterminate (x_e), and work first in

\[
R=\mathbb Z[x_e:e\in E].
\]

For a nonempty set (D\subseteq V), let \(\Phi_D\) be the weighted sum of
spanning forests in which every component contains exactly one vertex of
(D).  For distinct (i,j\in D), let \(\Psi_{ij\mid D}\) be the weighted
sum of spanning forests whose induced partition on (D) consists of the
pair \(\{i,j\}\) and singleton blocks for all other vertices of (D), with
no component disjoint from (D).

Take nested nonempty sets

\[
B\subsetneq C\subseteq V,
\qquad S=C\setminus B,
\qquad r=|S|.
\]

On the complete graph with vertex set (C), give edge (uv) the polynomial
weight

\[
W_{uv}=\Psi_{uv\mid C}.
\]

Let \(\mathcal F_B(C)\) be its spanning forests in which every component
contains exactly one vertex of (B).  If (i,j\in B) are distinct, let
\(\mathcal G_{ij\mid B}(C)\) be its spanning forests inducing the pair block
\(\{i,j\}\) and singleton blocks on the remaining vertices of (B), with
every component meeting (B).  Vertices of (S) are internal in both
definitions.

## Theorem

The denominator identity is

\[
\boxed{
\Phi_B\Phi_C^{r-1}
=
\sum_{F\in\mathcal F_B(C)}
\prod_{uv\in F}\Psi_{uv\mid C}.}
\tag{1}
\]

For distinct (i,j\in B), the marked identity is

\[
\boxed{
\Psi_{ij\mid B}\Phi_C^r
=
\sum_{H\in\mathcal G_{ij\mid B}(C)}
\prod_{uv\in H}\Psi_{uv\mid C}.}
\tag{2}
\]

Both are identities in (R).  Consequently their cleared polynomial forms
specialize along every homomorphism from (R) to a commutative ring.

## Proof

Let (L) be the weighted Laplacian of (G).  The rooted matrix-forest
theorem gives

\[
\Phi_D=\det L[V\setminus D,V\setminus D].
\tag{3}
\]

One direct proof expands the determinant: terms containing a directed cycle
cancel, while each surviving forest has a unique orientation toward the one
root in its component.  Thus it occurs exactly once with its edge weight.

Let \(\Lambda_C\) be the Schur complement of the block indexed by
(V\setminus C).  Applying the block determinant identity to the principal
minor with rows and columns (V\setminus B=(V\setminus C)\sqcup S) gives

\[
\det\Lambda_C[S,S]=\frac{\Phi_B}{\Phi_C}.
\tag{4}
\]

The calculation initially takes place in the fraction field of (R).
Connectedness and nonempty (C) ensure that \(\Phi_C\) is a nonzero
polynomial.

For distinct (u,v\in C), the marked matrix-forest identity gives

\[
q_{uv}:=-\Lambda_C[u,v]
=\frac{\Psi_{uv\mid C}}{\Phi_C}.
\tag{5}
\]

Because \(\Lambda_C\) is symmetric and has zero row sums, it is exactly the
Laplacian of the complete graph (Q_C) on (C) with edge conductances
(q_{uv}).  Apply (3) to (Q_C), treating (B) as its root set.  Equations
(4) and (5) yield

\[
\frac{\Phi_B}{\Phi_C}
=\sum_{F\in\mathcal F_B(C)}\prod_{uv\in F}q_{uv}
=\frac{1}{\Phi_C^r}
  \sum_{F\in\mathcal F_B(C)}
  \prod_{uv\in F}\Psi_{uv\mid C},
\tag{6}
\]

since every such forest has \(|C|-|B|=r) edges.  Clearing denominators proves
(1).

Now observe (Q_C) only on (B), eliminating the vertices in (S).
Transitivity of Schur complements says that its response matrix is
\(\Lambda_B\), the response obtained by eliminating (V\setminus B) from
(G) in one step.  Applying the marked-grove response identity to (Q_C)
therefore gives

\[
\frac{
 \sum_{H\in\mathcal G_{ij\mid B}(C)}\prod_{uv\in H}q_{uv}}
 {
 \sum_{F\in\mathcal F_B(C)}\prod_{uv\in F}q_{uv}}
=-\Lambda_B[i,j]
=\frac{\Psi_{ij\mid B}}{\Phi_B}.
\tag{7}
\]

The denominator in (7) is \(\Phi_B/\Phi_C\) by (6).  Every marked grove in
the numerator has

\[
|C|-(|B|-1)=r+1
\]

edges.  Substitute (5) into (7), cancel in the fraction field, and clear
denominators.  This gives (2).

The cleared equalities belong to (R).  Since (R) injects into its fraction
field, the fraction-field derivation proves polynomial identities in (R),
not merely identities at generic numerical weights.  Universal
specialization finishes the proof.  \(\square\)

## Endpoint theorems

When (r=1), (1) becomes

\[
\Phi_B=\sum_{k\in B}\Psi_{sk\mid C},
\qquad C=B\sqcup\{s\}.
\]

Partitioning the marked boundary groves in (2) according to the component
that receives (s) gives

\[
\Psi_{ij\mid B}\Phi_C
=\Psi_{ij\mid C}\Phi_B
 +\Psi_{is\mid C}\Psi_{sj\mid C},
\]

which is exactly the one-port observer-fold exchange of Work 1242.

When (|B|=1), \(\Phi_B\) is the spanning-tree polynomial of (G), and
(1) is the boundary tree-of-groves factorization from Theory 73.  Thus those
previously separate formulas are the two boundary faces of one theorem.

## Information and fold consequences

For positive real weights, every nonzero right-hand side is a finite positive
mixture.  Taking logarithms of (1) gives

\[
\log\Phi_B+(r-1)\log\Phi_C
=
\log\sum_{F\in\mathcal F_B(C)}
\exp\!\left(\sum_{uv\in F}\log\Psi_{uv\mid C}\right).
\]

Differentiation therefore supplies the full total-cumulance tower for an
arbitrary boundary drop.  Equation (2) gives the marked analogue.  This is
the exact residual carried by a rank-skipping fold: the lost ports do not
disappear, but reappear as a boundary forest of pair channels.

For a flag (B\subset C\subset D), direct and staged folds have the same
terminal polynomial by Schur transitivity.  Their boundary-forest
decompositions are distinct refinement histories and remain distinct cells
in the Work2/ETP proof forest.

Under a nonarchimedean valuation, (1) and (2) tropicalize to minimum-weight
rooted or marked forests on the effective boundary graph.  Equal minima must
be retained as initial-form ties.

## Boundaries of the theorem

- Planarity is unnecessary; a planar/noncrossing chart is an additional
  specialization.
- Positivity is needed for probability and information interpretations, not
  for the polynomial identities.
- A nontrivial exchange decomposition need not have nonzero Fisher curvature.
- Equal terminal polynomials do not erase elimination or Cambrian history.
- A zero marked-grove polynomial still has exact algebraic semantics, but its
  logarithm and Fisher chart are undefined.

These boundaries are part of the theorem's type, not defects to be hidden.

## Work 1257 scope extension

The cleared identities (1) and (2) hold even when (G) is disconnected.
Embed an arbitrary finite loopless multigraph in a connected loopless
multigraph on the same vertex set by adjoining bridge edges with new
indeterminates.  Apply the connected theorem, then specialize every new
bridge weight to zero.  Each rooted or marked forest polynomial specializes
to the corresponding polynomial of the original graph, on both sides.

Consequently the polynomial theorem has the stronger scope of **all finite
undirected loopless multigraphs**, with weights in any commutative ring.
Connectedness and nonvanishing minors remain necessary only for the response,
division, logarithmic, and Fisher interpretations used in the proof chart.
