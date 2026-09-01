# Work 675 — Positive quadratic residual folds

Status: complete. Date: 2026-09-01.

Let a finite-dimensional positive quadratic metric be written relative to a
declared retained/vertical splitting \(C=H\oplus V\):

\[
G=\begin{pmatrix}G_{HH}&G_{HV}\\G_{VH}&G_{VV}\end{pmatrix}.
\]

Because \(G_{VV}\) is positive definite, define

\[
A=G_{VV}^{-1}G_{VH},\qquad
G_{\mathrm{eff}}=G_{HH}-G_{HV}G_{VV}^{-1}G_{VH}.
\tag{675.1}
\]

Then the metric has the exact completed-square decomposition

\[
\boxed{
\|(h,v)\|_G^2
=\|h\|_{G_{\mathrm{eff}}}^2
+\|v+Ah\|_{G_{VV}}^2.}
\tag{675.2}
\]

Consequently the fold package

\[
\boxed{(G_{\mathrm{eff}},G_{VV},A)}
\tag{675.3}
\]

reconstructs \(G\) exactly relative to the splitting:

\[
G=
\begin{pmatrix}I&A^{\mathsf T}\\0&I\end{pmatrix}
\begin{pmatrix}G_{\mathrm{eff}}&0\\0&G_{VV}\end{pmatrix}
\begin{pmatrix}I&0\\A&I\end{pmatrix}.
\tag{675.4}
\]

This is a conservative recoordinatization, not yet a smaller representation.

## What the effective metric forgets

On the declared section \(v=0\), the excess over the quotient minimum is

\[
h^{\mathsf T}G_{HH}h-h^{\mathsf T}G_{\mathrm{eff}}h
=h^{\mathsf T}\Sigma h,
\qquad
\Sigma=A^{\mathsf T}G_{VV}A\succeq0.
\tag{675.5}
\]

Thus the finite-metric switch cost of Work 674 becomes a positive quadratic
coupling correction.  The optimum lift is \(v=-Ah\).  If the declared
section is orthogonal, \(A=0\) and the correction vanishes.

Exact rational reconstruction on bounded integer positive forms verifies:

- positivity of source, vertical, and effective forms;
- (675.2) and (675.4);
- the minimizing lift and nonnegative correction;
- \(\det G=\det G_{VV}\det G_{\mathrm{eff}}\); and
- \((G^{-1})_{HH}=G_{\mathrm{eff}}^{-1}\).

There are explicit families with identical \(G_{\mathrm{eff}}\) but different
vertical forms or couplings.  No two distinct source matrices share the full
triple (675.3), as also follows directly from (675.4).  Coupling is not called
intrinsic without the splitting: Work 676 tests its gauge law.

The executable construction is
[`apoly/quadratic_residual_fold.py`](apoly/quadratic_residual_fold.py), with
evidence in
[`evidence/quadratic-residual-fold-v1.json`](evidence/quadratic-residual-fold-v1.json).

> **Freeze evidence, not ontology.**
