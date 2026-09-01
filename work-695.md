# Work 695 — Nested fold residuals satisfy associahedral coherence

Status: complete. Date: 2026-09-01.

Take an ordered chain of fold-compatible maps

\[
J_i=(P_i,Q_i,R_i):\mathcal G_{i-1}\longrightarrow\mathcal G_i
\]

with effective, vertical, full, and optimal-section-mismatch residuals

\[
D_i^{H},\quad D_i^{V},\quad D_i,\quad C_i.
\]

Every binary parenthesization of (m) maps is a vertex of the associahedron
of the ((m+1))-gon.  Work 689 proved binary composition; this Work proves
that all parenthesizations share four explicit flat normal forms.

The executable certificate is
[`apoly/associahedral_fold_coherence.py`](apoly/associahedral_fold_coherence.py),
with archive
[`evidence/associahedral-fold-coherence-v1.json`](evidence/associahedral-fold-coherence-v1.json).

## Four parenthesization-independent normal forms

Let

\[
P_{<i}=P_{i-1}\cdots P_1,qquad
Q_{<i}=Q_{i-1}\cdots Q_1,qquad
J_{<i}=J_{i-1}\cdots J_1.
\]

Then

\[
\begin{aligned}
D^H_{m:1}
 &=\sum_{i=1}^{m}P_{<i}^{\mathsf T}D_i^HP_{<i},\\
D^V_{m:1}
 &=\sum_{i=1}^{m}Q_{<i}^{\mathsf T}D_i^VQ_{<i},\\
D_{m:1}
 &=\sum_{i=1}^{m}J_{<i}^{\mathsf T}D_iJ_{<i}.
\end{aligned}
\tag{695.1}

The strongest new formula concerns the mismatch, which has transport on both
sides:

\[
\boxed{
C_{m:1}
=\sum_{i=1}^{m}
  (Q_m\cdots Q_{i+1}),C_i,(P_{i-1}\cdots P_1).}
\tag{695.2}

This is a bi-transported cocycle: later vertical maps act on its left and
earlier retained maps act on its right.  Formula (695.2) is independent of
how the ordered composition is bracketed.

## Exact associahedral panel

Sixteen independently generated chains of three through six maps evaluate
all

```text
4 * (2 + 5 + 14 + 42) = 252
```

binary trees.  Every tree agrees on:

- the full linear map;
- the full distortion form;
- the effective and vertical distortion forms;
- the optimal-section mismatch; and
- all four flattened normal forms above.

The syntax trees remain distinct.  The result is semantic coherence through
a shared normal form, not erasure of evaluation structure.

For the hexagonal (K_5), independent reconstruction gives 14 vertices, 21
edges, three square faces, and six pentagonal faces.  Every square and
pentagon has zero semantic residual holonomy after normalization.  Squares
express commuting disjoint reassociations; pentagons express interacting
associativity coherence.

## The higher-shell distinction

The nine oriented face boundaries have rank eight and one fully supported
primitive integral relation:

\[
\ker(\partial_2)\cong\mathbb Z.
\]

Its coefficient gcd is one.  The strict residual target kills every face
holonomy, but no source three-cell is attached here.  Therefore:

\[
\boxed{
\text{flat semantic image}
\not\Rightarrow
\text{filled proof-relevant source shell}.}
\]

This preserves Work 115's (H_2\cong\mathbb Z) boundary while explaining why
fold evaluation sees no obstruction: the evaluation functor maps that shell
to the trivial semantic coherence.

## Hostile nonassociative control

On the same pentagon, the deliberately nonassociative operation

\[
a\star b=a+2b
\]

produces five distinct values at the five vertices.  Its edges cannot be
declared semantic reassociation adapters.  Associahedral topology organizes
parenthesizations; it does not make an arbitrary operation associative.  The
raw EML operator will be tested under this rule in Work 698.

The theorem is exact rational algebra.  It does not assert IEEE
floating-point reassociation, and it does not infer affine realization
coherence for the nonaffine facets found in Work 694.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" sage -c \
  'import associahedral_fold_coherence as m; m.self_check()'
```

Frozen report digest:

```text
ad5e6025331eeceb373f736ac7eff88d80945bc7da790ee178bcb572a4196165
```
