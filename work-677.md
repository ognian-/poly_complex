# Work 677 — Singular folds and harmonic residuals

Status: complete. Date: 2026-09-01.

Let

\[
G=\begin{pmatrix}G_{HH}&G_{HV}\\G_{VH}&G_{VV}\end{pmatrix}\succeq0
\]

but allow \(G_{VV}\) to be singular.  Positivity itself forces

\[
\ker G_{VV}\subseteq\ker G_{HV},
\qquad
\operatorname{im}G_{VH}\subseteq\operatorname{im}G_{VV}.
\tag{677.1}
\]

Hence a coupling \(A\) solving

\[
G_{VV}A=G_{VH}
\tag{677.2}
\]

exists.  It is no longer unique: two solutions differ by a map
\(H\to\ker G_{VV}\).  The intrinsic residual is therefore the class

\[
[A]\in\operatorname{Hom}(H,V)/
\operatorname{Hom}(H,\ker G_{VV}),
\tag{677.3}
\]

not a preferred pseudoinverse representative.

For any solution of (677.2),

\[
G_{\mathrm{eff}}=G_{HH}-G_{HV}A
\]

is independent of its harmonic ambiguity and

\[
\boxed{
\|(h,v)\|_G^2
=\|h\|_{G_{\mathrm{eff}}}^2
+\|v+Ah\|_{G_{VV}}^2.}
\tag{677.4}
\]

The minimizing lifts form the affine fibre

\[
-Ah+\ker G_{VV}.
\tag{677.5}
\]

Thus a singular metric fold must retain its harmonic object rather than
pretending the minimizer is unique.

## Nested singular folds

Generalized elimination remains associative at the effective-form level.
Couplings compose by Work 676's formula only modulo the total harmonic
kernel.  Canonical row-reduced or Moore–Penrose representatives can differ
between one-step and staged elimination while their classes agree exactly.
The harmonic dimensions satisfy the corresponding additive nullity law.

This is an object-per-dimension gain: the effective form is the degree-zero
observer, while the harmonic kernel and coupling class are genuine residual
objects needed for coherent composition.

## Why the range gate is mathematical

If (677.1) fails, a harmonic vector \(k\) has a nonzero cross term.  Moving
along \(tk\) then drives the quadratic energy to \(-\infty\) for one sign of
\(t\).  A Moore–Penrose formula may still print a matrix, but it neither
reconstructs the source nor describes a minimum.  Four hostile controls
exhibit this failure exactly.

The bounded exact corpus contains both nonsingular and singular positive
forms.  It verifies all principal-minor positivity conditions,
reconstruction, completed squares, pseudoinverse solutions, harmonic gauge,
affine minimizer fibres, nested coupling classes, and range-failure attacks.

The executable construction is
[`apoly/singular_harmonic_metric_fold.py`](apoly/singular_harmonic_metric_fold.py),
with evidence in
[`evidence/singular-harmonic-metric-fold-v1.json`](evidence/singular-harmonic-metric-fold-v1.json).

> **Freeze evidence, not ontology.**
