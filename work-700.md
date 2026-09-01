# Work 700 — A relative observer calculus unifies the campaign

Status: complete. Date: 2026-09-01.

Works 688–699 do not converge to one universal residual.  They converge to a
more useful object: a **relative observer packet**.  A typed attachment keeps
the semantic, metric, boundary, coefficient, branch, and proof observers that
are defined for it, together with the gates and transport laws relating them.

The executable synthesis is
[`apoly/relative_observer_synthesis.py`](apoly/relative_observer_synthesis.py),
with archive
[`evidence/relative-observer-synthesis-v1.json`](evidence/relative-observer-synthesis-v1.json).
It consumes the 12 frozen predecessor archives without replaying their
builders.  Its new Hodge/cofactor theorem is checked independently as a
generic polynomial matrix identity.

## Relative dimension, not an operation assigned to absolute dimension

The 15 adapters in the resulting atlas occupy four relative dimensions:

| relative dimension | role | adapters |
|---:|---|---:|
| 0 | state, value, Gram, generator fibre | 4 |
| 1 | map, flip, branch transport, distortion | 4 |
| 2 | coherence, residue, energy, weighted syzygy boundary | 5 |
| 3 | realization obstruction and proof shell | 2 |

This gives object-per-dimension the stronger interpretation anticipated in
the earlier discussion.  Absolute dimension does not decree that every
2-cell means multiplication or every 3-cell means addition.  Relative
dimension records what an attachment must carry:

\[
\boxed{
0:\text{ observable state},\quad
1:\text{ transport and defect},\quad
2:\text{ relation among transports},\quad
3:\text{ relation among relations}.}
\tag{700.1}
\]

The same absolute polytope can therefore support different relative
observers without conflating them.

## Five inequivalent notions of flatness

The campaign now has enough hostile controls to distinguish five readings
that used to look alike.

1. **Fold flatness.** All bracketings have the same typed normal form; square
   and pentagon residuals vanish, while the source (H_2) shell remains
   proof relevant.
2. **Potential closedness.** Polynomial or analytic edge differences
   telescope because they are coboundaries.  Their vertex values may still
   differ, as raw EML demonstrates.
3. **Canonical boundary recursion.** Facet residues factor and nested
   coefficient residues commute; this is independent of a selected
   Euclidean product realization.
4. **Koszul exactness.** A nonzero polynomial-weighted boundary maps to zero
   under the next boundary, (d_1d_2=0); the cell lives in the coefficient
   fibre rather than the flip graph.
5. **Proof filling.** A source shell is actually attached by a declared
   higher cell.  A flat semantic image does not manufacture that filler.

Thus

\[
\boxed{\text{closed}\ne\text{zero}\ne\text{equivalent}\ne\text{filled}.}
\tag{700.2}
\]

This is a practical theorem-design rule: every future higher cell must say
which sense it certifies.

## A realization filtration

The associahedral facet panel gives an exact bounded filtration:

```text
84 combinatorial products and canonical-residue identifications
45 canonical labelled affine products
15 isometric products.
```

The 39 nonaffine and 30 affine-but-nonisometric cases retain exact canonical
factorization.  The (K_5) unit-resultant obstruction likewise coexists with
all nine boundary factorizations.  This proves within the panel that
factorization, affine attachment, and metric congruence are separate gates,
not stronger names for the same relation.

## New theorem: the Hodge/cofactor distortion square

Let

\[
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}
\]

be the oriented Hodge quarter-turn on a two-generator coefficient fibre.
For arbitrary (2\times2) matrices (A,B) over a polynomial ring, define

\[
\Delta_A=A^{\mathsf T}A-I.
\]

The cofactor representation satisfies, without an invertibility assumption,

\[
\operatorname{cof}(BA)
=\operatorname{cof}(B)\operatorname{cof}(A)
\tag{700.3}
\]

and the mixed square

\[
\boxed{
JBA
=\operatorname{cof}(B)\operatorname{cof}(A)J.}
\tag{700.4}
\]

Both sides carry the Work 688 cocycle:

\[
\begin{aligned}
\Delta_{BA}
 &=A^{\mathsf T}\Delta_BA+\Delta_A,\\
\Delta_{\operatorname{cof}(B)\operatorname{cof}(A)}
 &=\operatorname{cof}(A)^{\mathsf T}
   \Delta_{\operatorname{cof}(B)}
   \operatorname{cof}(A)
   +\Delta_{\operatorname{cof}(A)}.
\end{aligned}
\tag{700.5}

Moreover, the distortion packets intertwine:

\[
\boxed{
\Delta_{\operatorname{cof}(A)}
=J\Delta_AJ^{-1},
\qquad
\Delta_{\operatorname{cof}(BA)}
=J\Delta_{BA}J^{-1}.}
\tag{700.6}

Equations (700.3)–(700.6) are generic polynomial identities.  They promote
Work 699's Hodge–Koszul observation to a compositional bridge between
factor-generator changes, object-per-dimension, oriented volume, and metric
distortion.

## Consequences by lineage

- **Poly.** Vertex potentials and flip cycles remain useful but are now known
  not to contain every coefficient syzygy.  Positive-geometry residues and
  coefficient Hodge cells supply two orthogonal higher observers.
- **Fold/path.** Effective, vertical, and mismatch residuals compose; cellular
  path reduction preserves the effective response when its metric is
  transferred.  Associhedra record coherent alternative compositions.
- **ETP/Work2 topology.** Incidence transports metric defects between
  dimensions, while integral coefficients and proof shells remain explicit
  additional objects.  Semantic collapse need not collapse source homology.
- **EML.** The uniform gate remains a strong microscopic representation, but
  raw reassociation is not an adapter.  Values, jets, domains, deck periods,
  and left/right occurrence roles must travel together.
- **Factorization.** Boundary residues factor without Euclidean product
  structure, while the minimal algebraic syzygy becomes an oriented
  coefficient-fibre cell with cofactor covariance.
- **Object-per-dimension.** It gains two exact laws: degree-zero metric defect
  contributes to degree-one energy through (d^{\mathsf T}\Delta_0d), and a
  relative coefficient (2)-cell contributes the Koszul boundary (Jg).
- **Metric geometry.** Lengths, angles, volumes, stresses, canonical forms,
  and regular-face residuals are now typed releases.  None is silently used
  as a complete substitute for the full Gram-level defect.

## The packet contract

A mature attachment should retain, when defined:

1. its typed carrier and relative attachment dimension;
2. semantic observer, domain, and branch chart;
3. declared adapter or fold map;
4. residual and its transport law;
5. boundary or canonical-residue observer;
6. coefficient, orientation, and provenance fibre; and
7. proof-relevant higher cell or an explicit missing filler.

Some current residuals are compositional, some recursively factorizing, and
some only diagnostic.  Near-Johnson regularity is not called compositional
until a transport law is found; raw EML is not called coherent; and no one
packet component is frozen as the global ontology.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" sage -c \
  'import relative_observer_synthesis as m; m.self_check()'
```

Frozen report digest:

```text
ad2e125192ae5ec5e784622f510a7ceb6e0686d6a97334288cd7de691f498d63
```
