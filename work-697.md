# Work 697 — Canonical residues factor beyond metric products

Status: complete. Date: 2026-09-01.

The associahedron carries a boundary observer that is neither its selected
Euclidean metric nor merely its abstract face poset.  For planar variables
(X_d) indexed by polygon diagonals, the coefficient of the ABHY
associahedral canonical form is

\[
m_n(X)=\sum_{T\in\operatorname{Tri}(n)}
       \prod_{d\in T}\frac1{X_d}.
\tag{697.1}
\]

The geometric background is the recursive-residue definition of canonical
forms in [Positive Geometries and Canonical Forms](https://arxiv.org/abs/1703.04541)
and the identification of the kinematic associahedron's canonical form with
the biadjoint tree amplitude in
[Scattering Forms and the Positive Geometry of Kinematics, Color and the Worldsheet](https://arxiv.org/abs/1711.09102).

This Work tests the rational-function coefficient directly and then places
it beside the affine and metric gates of Work 694.  The executable
certificate is
[`apoly/associahedral_canonical_residue.py`](apoly/associahedral_canonical_residue.py),
with archive
[`evidence/associahedral-canonical-residue-v1.json`](evidence/associahedral-canonical-residue-v1.json).

## Exact facet factorization

A diagonal (d) cuts the (n)-gon into polygons of sizes (p) and (q),
where (p+q=n+2).  Extracting the coefficient of (X_d^{-1}) in (697.1)
gives

\[
\boxed{
\operatorname{Res}^{\rm coeff}_{X_d=0}m_n
=m_p\,m_q.}
\tag{697.2}
\]

The proof in the certificate is literal: triangulations containing (d),
with (d) removed, are compared term-by-term with pairs of triangulations
of the two cut polygons.  No numerical or symbolic simplifier establishes
the equality.

For (n=4,5,6,7), the amplitude supports have respectively

```text
2, 5, 14, 42 terms,
```

and all 30 labelled facet residues satisfy (697.2), both as Laurent-monomial
supports and at an independent exact rational specialization.

## Nested residues and associahedral coherence

For every compatible pair of diagonals in the pentagon through heptagon,
the two coefficient-extraction orders agree:

\[
\operatorname{Res}^{\rm coeff}_{e}
\operatorname{Res}^{\rm coeff}_{d}m_n
=
\operatorname{Res}^{\rm coeff}_{d}
\operatorname{Res}^{\rm coeff}_{e}m_n.
\tag{697.3}
\]

The panel contains 82 compatible pairs: 5, 21, and 56 for
(n=5,6,7).  This is the positive-geometry analogue of Work 695's flat
nested-fold normal form.  It says that the coefficient reaches the same
codimension-two stratum through either boundary order.

The superscript in (697.2)–(697.3) is essential.  Differential-form residues
also carry wedge-orientation signs.  This Work freezes the rational
coefficient law and does not certify those signs.

## The orthogonality to metric realization

Joining the residue panel to Work 694's 84 realization-specific facet
comparisons gives:

| chosen realization relation | comparisons | canonical residue exact |
|---|---:|---:|
| affine and isometric | 15 | 15 |
| affine but nonisometric | 30 | 30 |
| canonical labelled map nonaffine | 39 | 39 |

Thus canonical factorization survives every tested failure of the stronger
Euclidean product map.  In (K_5), all nine residues factor even though Work
696 gives the unit-resultant obstruction to a symmetric realization by
regular pentagons and squares.

This produces a genuine separation:

\[
\boxed{
\text{boundary/canonical factorization}
\not\Rightarrow
\text{affine product}
\not\Rightarrow
\text{isometric product}.}
\tag{697.4}
\]

The converse implications are not asserted either.  These are typed
observers carrying different information.  In particular, the GKZ and
Loday realizations are not relabelled as the same kinematic embedding, and
no equivalence between an associahedron and an amplituhedron is claimed.
What transfers is the positive-geometry mechanism: meaningful operations
can be recursive on boundary strata without being Euclidean product laws.

## Adapter consequence

A facet attachment should now retain at least the tuple

\[
(\text{combinatorial product},
  \operatorname{Res}^{\rm coeff},
  r_{\rm affine},
  \Delta_{\rm metric}).
\]

The first two entries exist on all tested facets.  The affine residual gates
whether a global affine map exists, and only then is the metric defect
defined.  Folding this tuple preserves exact factorization while retaining
the geometric information that factorization alone cannot see.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" sage -c \
  'import associahedral_canonical_residue as m; m.self_check()'
```

Frozen report digest:

```text
762d9f9c5bcfc23c45383e4bef4034d09880fa6379259a5c56f4850e70496a41
```
