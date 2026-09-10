# Weighted two-point spectral triple

Status: exact finite theorem. Date: 2026-09-10.

Let `A=C^2` act on two vertex anchors and one endpoint-pair block by

\[
\pi(f)=\operatorname{diag}(f_0,f_1,f_0,f_1).
\]

For a positive edge length `ell`, put zero on the anchors and

\[
D_e=\begin{pmatrix}0&\ell^{-1}\\\ell^{-1}&0\end{pmatrix}
\]

on the endpoint pair. The anchors will keep the representation faithful when
isolated vertices appear in later panels; they change neither commutators nor
distances. With `Gamma=diag(1,1,1,-1)`, the representation commutes with the
grading and `D` anticommutes with it.

For a self-adjoint `f`, direct calculation gives

\[
\|[D,\pi(f)]\|=\frac{|f_1-f_0|}{\ell}.
\tag{2743.1}
\]

Consequently every element of the Lipschitz ball has
`|f_1-f_0|<=ell`, and equality is attained by `(f_0,f_1)=(0,ell)`.
Therefore

\[
\boxed{d_D(0,1)=\ell.}
\tag{2743.2}
\]

The exact panel verifies lengths `1/3,1,2,5`, all matrices, gradings, squares,
spectra, upper bounds, and witnesses over the rationals.

This is a genuine finite even spectral triple in the basic compact-resolvent
sense. Its finite-rank resolvent and finite summability are automatic. It does
not establish a positive metric dimension, reconstruction regularity,
orientability, or a manifold conclusion.

The executable calculation is
[`apoly/theory112_finite_spectral.py`](apoly/theory112_finite_spectral.py),
with evidence in
[`evidence/Weighted-two-point-spectral-triple-v1.json`](evidence/Weighted-two-point-spectral-triple-v1.json).

> **Freeze evidence, not ontology.**
