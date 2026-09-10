# Noncommuting shortcut continuation

Status: exact response plus deterministic heldout. Date: 2026-09-10.

For the balanced tuple in the Theory 111 laboratory, (A) has distinct
eigenvalues and (B) has a nonzero upper entry. Their common commutant is
scalar, so the representation is irreducible. The shortcut (P=BA) has
([P,P^*]\ne0), and its residual does not commute with the old edge energies.
The commuting functional-calculus construction therefore does not apply.

Nevertheless, on the trace-zero symmetric slice the exact first response is

\[
h(s)=-s\left(U+\frac23V\right)+O(s^2),\qquad s=\lambda^2. \tag{NC.1}
\]

A deterministic Newton continuation, warm-started at twenty successive
(\lambda\)-values, reaches (lambda=1) with residual below
(2\cdot10^{-12}). Its terminal logarithmic gauge is approximately

\[
h(1)=\begin{pmatrix}-0.3739027665&-0.2230963893\\
-0.2230963893&0.3739027665\end{pmatrix}.              \tag{NC.2}
\]

This panel falsifies “noncommutation prevents flow.” It does not prove global
existence: that comes from the finite-dimensional theorem. The numerical path
only audits signs, response coefficients, and the heldout implementation.

> **Freeze evidence, not ontology.**
