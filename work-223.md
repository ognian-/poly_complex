# Work 223 — COPY conormal refinement through factor correction

Status: complete.

Date: 2026-08-28.

Seventh work of the Coherent Decorated Base-Change campaign.

## 1. Subdivision reveals two normal directions

Introduce a midpoint (m) and write

\[
\delta_1=m-x_L,\qquad
\delta_2=x_R-m,\qquad
\delta=x_R-x_L=\delta_1+\delta_2.
\tag{223.1}
\]

The change of coordinates

\[
(x_L,m,x_R)\mapsto(x_L,\delta_1,\delta_2)
\]

has determinant one. Hence

\[
J=(\delta_1,\delta_2)
\]

is a coordinate prime and (J/J^2) is free of rank two. The coarse COPY
conormal (I/I^2) has rank one and maps by

\[
\boxed{[\delta]\longmapsto[\delta_1]+[\delta_2]}
\qquad
j=\begin{bmatrix}1\\1\end{bmatrix}.
\tag{223.2}
\]

This diagonal line is invariant under swapping the two subdivided segments.

## 2. Corrected factor square with conormal coefficients

The actual Work-219 factor square transports along (j). Its rank-one defect
and rank-one correction remain rank one inside the ambient rank-two refined
conormal module. This exposes a new distinction:

\[
\boxed{
\text{total COPY mismatch uses the diagonal normal line, while one
anti-diagonal internal normal remains unresolved}.}
\tag{223.3}
\]

The refined square satisfies (GR-SF=dQ+Qd), and its corrected cone map is a
chain map. It is not degreewise invertible, as expected from both chain-rank
and coefficient-rank refinement.

## 3. Two collapses, no canonical integral collapse

There are two integral retractions

\[
p_L=[1\;0],\qquad p_R=[0\;1],
\qquad p_Lj=p_Rj=1.
\]

They are exchanged by segment swap. Composing either collapse square with the
refined corrected square recovers the original factor square and its original
(Q) exactly; both cone compositions are literal.

A swap-invariant retraction would have the form `[a a]`, while the retraction
law requires (2a=1). Therefore none exists over (mathbb Z). The symmetric
choice `[1/2 1/2]` appears only after inverting two. The integral sum
`[1 1]` scales the composite by two and is not a retraction.

This is the same noncanonical-lift phenomenon seen in the HDAG/Work2 line,
now arising from COPY conormal geometry.

## 4. Factor response

The two projection errors refine as

\[
E_L=(\delta_1+\delta_2)z,
\qquad
E_R=-(\delta_1+\delta_2)y.
\tag{223.4}
\]

Their normal coefficient vectors are `(z,z)` and `(-y,-y)`. They are exactly
first order in the total COPY displacement.

The modular falsifiers remain: coefficient 7 collides with coefficient 1
modulo 3, and coefficient 31 collides modulo both 3 and 5, while the exact
factor signatures differ. No finite residue observer is promoted to
factorization completeness.

## 5. Consequence

Factorization now connects to corrected base change through a real module
map, not an analogy. Subdivision can increase the conormal rank even when the
transported semantic defect occupies only a diagonal submodule. Collapse is
constructive but symmetry-noncanonical.

The report identifier is

```text
Coh_poly/work223-copy-conormal-correction-transport/v1
```

with digest

```text
0815ff83e8961414732412b84761c3f7fd6036bdc8a2bf139d91633699507c44
```

Work 224 asks whether the correction and its secondary comparison can be
realized by actual ETP proof constructors rather than inferred from matrices.
