# Work 730 — Residue transfer of relation rank

Status: complete. Date: 2026-09-02.

The boundary operation does preserve the higher-corank information, but it
splits it between the boundary adjoint and canceled nonphysical walls.  The
exact construction is
[apoly/residue_relation_rank_transfer.py](apoly/residue_relation_rank_transfer.py),
with frozen evidence
[evidence/residue-relation-rank-transfer-v1.json](evidence/residue-relation-rank-transfer-v1.json).

## Deletion transports the whole relation space

Let \(P\subset\mathbb P^d\) have \(f\) physical wall rows \(W\), and let
\(F_s\) be the facet \(h_s=0\).  Choose a full-rank matrix
\(B_s:\mathbb Q^d\to\mathbb Q^{d+1}\) whose image is that hyperplane.  Then
deleting the \(s\)-th coordinate gives

\[
\boxed{
\ker W^{\mathsf T}
\xrightarrow{\;\cong\;}
\ker\!\left((W_{\widehat s}B_s)^{\mathsf T}\right).}
\tag{730.1}
\]

Indeed, if \(W^{\mathsf T}q=0\), then
\(W_{\widehat s}^{\mathsf T}q_{\widehat s}=-q_sw_s\), which vanishes after
composition with \(B_s\).  Deletion is injective and both spaces have
dimension \(f-d-1\).

Equation (730.1) is exact on all 35 polygon facets and all six facets of the
three-dimensional control.

## The residue rank budget

Suppose \(q\) of the other facets meet \(F_s\) in physical boundary facets.
The remaining \(f-1-q\) restrictions are nonphysical.  The parent and
boundary adjoint ranks are

\[
r_P=f-d-1,\qquad r_F=q-d.
\]

Therefore

\[
\boxed{
r_P=r_F+(f-1-q).}
\tag{730.2}
\]

The canonical numerator realizes this count multiplicatively:

\[
\boxed{
\operatorname{Adj}_P|_{F_s}
=\gamma_s\,\operatorname{Adj}_{F_s}
 \prod_{\substack{j\ne s\\F_j\cap F_s=\varnothing}}
 h_j|_{F_s}.}
\tag{730.3}
\]

Here \(\gamma_s\) is the orientation/normalization scalar.  Thus each
nonincident wall consumes one degree by canceling a pole that becomes
nonphysical on the boundary; the remaining degree is exactly the boundary
adjoint.

All 41 tested restrictions divide exactly, and every quotient has degree
\(r_F\).  For a polygon edge, \(r_F=0\) and all \(r_P=n-3\) degrees cancel
the nonincident walls.  The quotient is the product of the two endpoint
wall slopes, leaving the oriented interval form

\[
-\frac{dt}{t(1-t)}.
\]

For the three-polytope, different facets divide the same parent rank two
between boundary polygon rank and nonincident cancellations in different
ways, while always satisfying (730.2).

## Oriented higher residues

Every physical polygon vertex has signed-unit nested residue, and reversing
the order of its two wall residues changes the sign.  The
\(\mathcal A_{6,3,2}\) tetrahedral fiber adds all 24 ordered triples of
facet residues: each is \(\pm1\), and every adjacent transposition reverses
orientation.

The coefficient restriction, determinant-line orientation, and physical
boundary selection are therefore distinct steps:

\[
\text{full restricted relations}
\longrightarrow
\begin{cases}
\text{boundary adjoint relations},\\
\text{canceled nonincident factors}
\end{cases}
\longrightarrow
\text{oriented residue}.
\tag{730.4}
\]

This is exactly the kind of relative object-per-dimension behavior sought
earlier: attachment to a lower-dimensional face does not discard semantic
rank; it changes where that rank is stored.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import residue_relation_rank_transfer as m; print(m.self_check())'

Frozen report digest:

    1a9166ee4060c46033c28f2ba4388c699fdeaccc63fb08807badab5814300144

> **Freeze evidence, not ontology.**
