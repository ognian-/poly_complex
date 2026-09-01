# Work 683 — Effective–residual adapters across the lineages

Status: complete. Date: 2026-09-01.

The metric campaign now crosses every declared lineage, but not by declaring
one metric ontology.  Each source has a typed adapter of the form

\[
\boxed{
S\longrightarrow(M_S,R_S)\longrightarrow M_S,}
\tag{683.1}
\]

where \(M_S\) is its metric-derived shadow and \(R_S\) is the
lineage-specific residual needed to reconstruct the declared source layer.
The first arrow is conservative only in its stated scope; the second is
deliberately lossy.

Seven finite source layers admit exact or scoped reconstruction.  Reflection
has a different role: it exposes candidates to an external checker and is not
a semantic adapter.

| lineage | metric shadow | retained residual | exact scope |
|---|---|---|---|
| poly | cellular triangle metric and incidence | ordered arithmetic labels and face product | labelled product-face record |
| fold | Schur effective form | vertical Gram and coupling | positive quadratic form relative to its splitting |
| factorization | row Gram | integral row-lattice orbit and frame homogeneous object | marked signed-permutation factor orbit |
| object per dimension | one Gram form per degree | signed cross-degree incidence | metric chain plus derived Hodge package |
| ETP | real Hodge operators | integral boundaries and coefficient system | integral linearized proof complex |
| EML | Jacobian pullback Gram | value/branch record | bounded positive-real first jet plus branch |
| path | total cost and composite transport | ordered edge word and step provenance | bounded lifted path |
| reflection | candidate orbital table | external checker/evidence | visibility only |

All seven mathematical metric shadows have explicit collisions.  All seven
enriched packages reconstruct their stated finite layer with zero failure.
This is a common reconstruction pattern, not evidence that their residuals
are isomorphic.

## What each collision teaches

### Poly and fold

Twenty-seven labelled product faces share one unit triangle geometry while
their vertex labels and products vary.  Cell geometry does not determine
\(\Phi\).  Retaining the arithmetic decoration restores the finite face
record but does not claim to reconstruct attaching homotopy.

For all 378 Work 675 positive forms, \(G_{\mathrm{eff}}\) has 27 collision
fibres.  The full package

\[
(G_{\mathrm{eff}},G_{VV},A)
\]

reconstructs every form exactly.  This remains the cleanest matrix-valued
adapter.

### Factorization

Gram has 34 split integral fibres.  The Work 680 package adds the unmarked
row-lattice realization and the homogeneous frame object
\(\operatorname{Aut}(G)/H_D\).  Its transitivity and index formulas give the
conservative marked-orbit adapter.  The residual is groupoid-like rather than
a matrix, and the hidden out-of-window witness remains visible.

### Object per dimension and ETP

Three polygon records have identical degreewise metrics but different face
incidence, hence different Hodge and harmonic objects.  Signed incidence is
therefore part of the adapter, not something inferred from a metric in each
degree.

The ETP control is sharper.  For

\[
d_2=(2\;0),\qquad d_3=(0\;1)^{\mathsf T},
\]

the real Hodge complex has zero harmonic dimension in every degree, yet

\[
H_2(C;\mathbb F_2)\cong\mathbb F_2
\]

is a torsion-born class with nonzero Bockstein.  Real metric data alone does
not see it.  Retaining the exact integral boundaries permits the coefficient
calculation; proof constructors, direction, and nonlinear composition remain
outside this linearized scope.

### EML

For the positive-real EML derivative parameters

\[
J=(a,-b),\qquad a=e^x>0,\quad b=1/y>0,
\]

the pullback Gram is

\[
J^{\mathsf T}J=
\begin{pmatrix}a^2&-ab\\-ab&b^2\end{pmatrix}.
\]

It reconstructs \((a,b)\) in the declared bounded positive sector, but all
five tested logarithm sheets share it.  At \((a,b)=(2,3)\), branches
\(-2,-1,0,1,2\) have the same Gram

\[
\begin{pmatrix}4&-6\\-6&9\end{pmatrix}.
\]

The branch/value residual is therefore necessary.  Domains and higher jets
remain separately typed rather than being smuggled into a first-order metric.

### Paths

Thirty-two two-step lifted paths show six collision fibres for

\[
(\text{total length},\text{composite transport}).
\]

The selected north–west and south–east routes both have cost two and identity
transport but distinct edge provenance.  Work 674's witness layer therefore
survives Work 681's holonomy enrichment.

## Reflection stays subordinate to proof

The reflector exposes all sixteen syntactically typed tables

\[
(0,a,b),\qquad 0\le a,b\le3,
\]

for dihedral metrics on four points.  An external metric checker accepts
eight and rejects eight.  Search visibility itself certifies none of them.
This is the desired reflective discipline: discovery makes candidates
visible; mathematical ingestion remains external.

The executable panel performs 923 reconstruction or checker calls with zero
implementation failure.  It does **not** claim full reconstruction of any
lineage, one universal metric, or one common residual type.  Its exact common
statement is the effective–residual adapter pattern (683.1), with scope and
loss attached to every arrow.

The executable construction is
[`apoly/metric_lineage_adapters.py`](apoly/metric_lineage_adapters.py), with
evidence in
[`evidence/metric-lineage-adapters-v1.json`](evidence/metric-lineage-adapters-v1.json).

> **Freeze evidence, not ontology.**
