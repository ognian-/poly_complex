# Work 684 — Sealed census and the orbital Schur intersection

Status: complete. Date: 2026-09-01.

The cross-family evidence was sealed before comparison.  The census contains
34 typed generated families and 321,433 records from Works 673–683.  It stores
only namespaces, source hashes, count paths, cardinalities, and family seals.
It contains no candidate, score, target property, shared signature, selected
route, property query, or historical replay.

Only after freezing those bytes did the property query ask which routes are:

\[
\begin{gathered}
\text{typed},\quad
\text{conservative in their declared scope},\quad
\text{strictly compressive},\quad
\text{compositional},\\
\text{symmetry/gauge covariant},\quad
\text{incidence aware},\quad
\text{and singular- or obstruction-safe}.
\end{gathered}
\tag{684.1}
\]

Two of ten routes qualify:

\[
\boxed{
\text{cellular boundary response}
\qquad\text{and}\qquad
\text{orbital-derived metric}.}
\tag{684.2}
\]

This is not a ranking and no universal winner is selected.  The two routes
compress in complementary directions: Schur/Kron reduction removes interior
degrees of freedom, while orbital reduction identifies symmetry-equivalent
matrix entries.  Their intersection suggested and then yielded a new exact
theorem.

## Orbital Schur theorem

Let a finite group \(H\) act on finite real permutation modules
\(C=R\oplus V\), and suppose the splitting is \(H\)-stable.  Let

\[
G=
\begin{pmatrix}
G_{RR}&G_{RV}\\
G_{VR}&G_{VV}
\end{pmatrix}
\]

be an \(H\)-invariant positive form.  Every block is an equivariant kernel.
If \(G_{VV}\) is invertible, then its inverse is also equivariant, so

\[
\boxed{
G_{\mathrm{eff}}
=G_{RR}-G_{RV}G_{VV}^{-1}G_{VR}}
\tag{684.3}
\]

is an equivariant kernel on \(R\).  In orbital coordinates, matrix
multiplication is orbital convolution.  Therefore

\[
\boxed{
\kappa_{\mathrm{eff}}
=\kappa_{RR}
-\kappa_{RV}\star\kappa_{VV}^{-1}\star\kappa_{VR}.}
\tag{684.4}
\]

Thus the square commutes exactly:

\[
\begin{array}{ccc}
G &\xrightarrow{\text{Schur}}&G_{\mathrm{eff}}\\
\downarrow\text{ orbital}&&\downarrow\text{ orbital}\\
\kappa_G&\xrightarrow{\text{orbital Schur}}&\kappa_{\mathrm{eff}}.
\end{array}
\tag{684.5}
\]

This is more than “symmetry survives elimination.”  It says elimination can
be performed in the compressed relation algebra without materializing the
full matrix.

If \(G_{VV}\) is positive semidefinite, invariance also preserves its
harmonic kernel and Moore–Penrose inverse.  Under the necessary range
condition

\[
\operatorname{im}G_{VR}\subseteq\operatorname{im}G_{VV},
\]

equation (684.4) remains exact with the generalized inverse.  The coupling is
then retained as a class modulo maps into \(\ker G_{VV}\), exactly as in Work
677.  No unchecked pseudoinverse is introduced.

Equivariant base changes remain internal to the orbital algebra.  Nested
elimination also remains internal: Work 676 supplies staged/direct Schur
associativity, and each intermediate invariant block again has orbital
coordinates.

## Exact intersection panel

The positive panel contains 324 two-orbit cyclic block forms of orders three
through eight.  Their effective and vertical forms are cyclic metrics, and
their couplings range over diagonal and shifted circulant kernels.  Every
test verifies:

- reconstruction of the full block form from four orbital kernels;
- inversion of \(G_{VV}\) inside cyclic convolution;
- equality of full-matrix and orbital Schur complements; and
- covariance under nontrivial equivariant retained/vertical base changes.

The singular panel adds 48 cycle-Laplacian vertical forms.  Every one has a
one-dimensional harmonic kernel, satisfies the range condition, recovers the
same orbital effective metric, and agrees with the source coupling modulo the
harmonic class.

Across all 372 panels, 49,352 literal source matrix entries reduce to 8,184
orbital block coordinates, with zero reconstruction, convolution, Schur,
base-change, range, or coupling-class failure.

## Boundary of the theorem

The splitting must be \(H\)-stable.  An arbitrary retained subset can break
the action into blocks that are not equivariant, so no orbital Schur formula
is claimed there.  Likewise orbital coordinates are not action-free, and a
pseudoinverse without the range condition is still invalid.

The result materially joins four earlier lines:

\[
\boxed{
\text{fold elimination}
+\text{ orbital compression}
+\text{ cellular response}
+\text{ harmonic residual}.}
\]

The census is implemented by
[`apoly/effective_residual_metric_census.py`](apoly/effective_residual_metric_census.py)
with
[`evidence/effective-residual-metric-census-v1.json`](evidence/effective-residual-metric-census-v1.json).
The post-seal query and theorem are implemented by
[`apoly/orbital_schur_intersection.py`](apoly/orbital_schur_intersection.py)
with
[`evidence/orbital-schur-intersection-v1.json`](evidence/orbital-schur-intersection-v1.json).

> **Freeze evidence, not ontology.**
