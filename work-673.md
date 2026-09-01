# Work 673 — Finite metric-correspondence folds

Status: complete. Date: 2026-09-01.

The first residual metric fold is exact.  For a finite metric space
\((X,d)\) and a surjection \(q:X\to Y\), put \(F_y=q^{-1}(y)\) and retain

\[
\mathcal K_q(y,z)=
\left(F_y\times F_z\xrightarrow{d}\mathbb R_{\ge0}\right).
\tag{673.1}
\]

Because the fibres form a labelled partition of \(X\), the family
\(\mathcal K_q\) reconstructs every entry of \(d\).  This is a conservative
reindexing theorem, but deliberately not called a compression theorem.

## The scalar observer and its exact boundary

Minimum separation and path closure give

\[
w(y,z)=\min\mathcal K_q(y,z),
\qquad
d_q=w^*.
\tag{673.2}
\]

For finite nonempty fibres, \(d_q\) is a metric: symmetry and positive
separation come from \(w\), and the path closure supplies the triangle
inequality.  Moreover

\[
d_q(qx,qx')\le w(qx,qx')\le d(x,x'),
\tag{673.3}
\]

so every release is nonexpanding.  These elementary statements hold for all
finite metric spaces, independently of the bounded reconstruction.

The computation enumerates canonical partitions of line metrics on four and
five labelled points.  It reconstructs every source metric from (673.1),
checks every source and quotient metric axiom and every ordered-pair
nonexpansion inequality, and then compares four observers:

1. the effective quotient metric;
2. raw minima plus their labelled minimizers;
3. unlabelled distance profiles on fibre pairs; and
4. the full labelled kernel.

The first three all have explicit collision classes containing distinct
source metrics.  The fourth has none.  Thus even remembering which pairs
attain every raw minimum is not generally conservative.

## Phantom shortcuts become a typed residual

The strongest shortening control records not merely that

\[
d_q(y,z)<w(y,z),
\]

but also the quotient path, the direct minimizing pairs, and the minimizing
pairs on every consecutive leg.  Consecutive legs may use incompatible
representatives in their shared fibre.  Calling the resulting scalar a
source path would therefore invent incidence.  Work 674 will retain path
provenance before applying the min-plus observer.

The executable construction is
[`apoly/finite_metric_correspondence_fold.py`](apoly/finite_metric_correspondence_fold.py),
with frozen evidence in
[`evidence/finite-metric-correspondence-fold-v1.json`](evidence/finite-metric-correspondence-fold-v1.json).

> **Freeze evidence, not ontology.**
