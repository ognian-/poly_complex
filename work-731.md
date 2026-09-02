# Work 731 — Projective determinant lines and metric residuals

Status: complete. Date: 2026-09-02.

Canonical, exterior, and metric transport now meet in one exact packet
without losing their distinct variances.  The executable construction is
[apoly/projective_determinant_metric_residual.py](apoly/projective_determinant_metric_residual.py),
with frozen evidence
[evidence/projective-determinant-metric-residual-v1.json](evidence/projective-determinant-metric-residual-v1.json).

## Projective covariance is determinant-line covariance

For homogeneous coordinates \(X=MX'\), wall rows transform as \(W'=WM\).
The relation space is unchanged:

\[
\ker(W'^{\mathsf T})=\ker(W^{\mathsf T}).
\]

The signed adjoint and the complementary-minor normalization obey

\[
\boxed{
\operatorname{Adj}_{W'}(X')
=\det(M)\operatorname{Adj}_W(MX'),
\qquad
\kappa(W',G)=\det(M)\kappa(W,G).}
\tag{731.1}
\]

Both a positive-determinant change and an orientation reversal verify
(731.1) on the nonsymmetric pentagon.  Meanwhile the column-space projector
of \(W\) and the Gale subspace remain literally unchanged.

The Euclidean compound norm transforms by

\[
\det(W'^{\mathsf T}W')
=\det(M)^2\det(W^{\mathsf T}W).
\tag{731.2}
\]

Thus \(\kappa\) is the oriented square root carried by the determinant line;
the Gram determinant remembers only its square.

## Nonaffine chart transport

For the projective chart

\[
M=
\begin{pmatrix}
1&1/3&0\\
0&1&0\\
0&0&1
\end{pmatrix},
\qquad
(x,y)=\left(\frac{u}{1+u/3},\frac{v}{1+u/3}\right),
\]

the affine Jacobian satisfies

\[
\det J=\frac{\det M}{(1+u/3)^3}.
\tag{731.3}
\]

The transformed adjoint-over-wall-product equals the pullback of the old
canonical density times (731.3) exactly.  At a rational sample point, a
nontrivial input Gram matrix obeys

\[
\boxed{\det(J^{\mathsf T}GJ)=\det(G)\det(J)^2,}
\tag{731.4}
\]

while individual length ratios differ and an off-diagonal angle term is
created.  Canonical transport sees the signed Jacobian; metric volume sees
its absolute value; lengths and angles require the full pulled-back Gram.

## The secondary fold has a metric residual

For the pentagon presentation fold of Work 728, the tangent space of the
positive coefficient equations has dimension four.  The differential of
the normalized GKZ map has rank two.  Its kernel is an explicit
two-dimensional coefficient subspace:

\[
4=2_{\mathrm{secondary}}+2_{\mathrm{residual}}.
\tag{731.5}
\]

The evidence constructs a rational basis \(E\), its positive-definite Gram
matrix

\[
G_{\mathrm{res}}=E^{\mathsf T}E,
\]

and the orthogonal projector

\[
P_{\mathrm{res}}
=E(E^{\mathsf T}E)^{-1}E^{\mathsf T}.
\tag{731.6}
\]

Both the adjoint coefficient equations and the secondary map annihilate
this residual.  The projector is symmetric, idempotent, and rank two.
Changing its basis acts by Gram congruence, with determinant multiplied by
the square of the basis determinant.

This provides the fold setup sought for metrics: the effective
associahedral image can retain a separate residual metric on the directions
it collapses.  That metric is observer-dependent—it changes with coefficient
normalization—but it is exact information rather than an unexplained loss.

## Unified packet

The minimal safe object is now

\[
\boxed{
(\text{canonical density},
\text{oriented determinant line},
\text{Gale relation subspace},
\text{effective secondary image},
\text{kernel Gram residual}).}
\tag{731.7}
\]

No one entry reconstructs the others.  Together they explain which geometry
survives projective transport, which geometry is squared by metric volume,
and which geometry is lost under the secondary fold unless explicitly
retained.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import projective_determinant_metric_residual as m; print(m.self_check())'

Frozen report digest:

    0459645bedc7d015be2f0e1ab8424d0a5691069debce9886c23e3231ab2122fc

> **Freeze evidence, not ontology.**
