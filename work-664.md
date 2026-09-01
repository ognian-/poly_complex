# Work 664 — Nonabelian transfer has matrix-valued frequencies

Status: complete. Date: 2026-09-01.

Nonabelianity does not break the regular-commutant theorem. Every equivariant
linear endomorphism of \(R[G]\) is still a unique convolution. What fails is
scalar character diagonalization.

For a finite group \(G\), the full Fourier transform is

\[
k\longmapsto
\widehat k(\rho)=\sum_{g\in G}k(g)\rho(g),
\qquad \rho\in\operatorname{Irr}(G).
\tag{64.1}
\]

The identity

\[
\sum_{\rho\in\operatorname{Irr}(G)}(\dim\rho)^2=|G|
\]

is exactly the coordinate count needed for this matrix-valued transform to
be invertible. The regular representation gives

\[
\boxed{
\operatorname{tr}(T_k^n)
=\sum_\rho (\dim\rho)
\operatorname{tr}(\widehat k(\rho)^n).}
\tag{64.2}

## Exact boundary of scalar characters

If \(k\) is constant on conjugacy classes, Schur's lemma makes every
\(\widehat k(\rho)\) scalar. Scalar irreducible characters therefore describe
the central convolution sector.

They do not classify arbitrary kernels. Delta kernels at two distinct
conjugate elements have identical scalar character traces, yet their full
matrix blocks differ. Thus

\[
\boxed{
\text{scalar characters lose noncentral orientation;
matrix Fourier blocks recover it}.}
\tag{64.3}

The controls \(S_3,D_8,Q_8\) provide 13 irreducible blocks with 22 total
matrix coordinates for 22 group elements. The certificate verifies 748
representation products, full-rank Fourier transforms, 15 Plancherel tests,
60 regular/block trace moments, 39 scalar central blocks, and three explicit
scalar-character collisions resolved by matrix blocks.

This upgrades the universality verdict: convolution is not merely an
abelian phenomenon. Abelianity is the condition making every irreducible
block one-dimensional.

The matrix-coefficient form of nonabelian Fourier analysis is also used in
[finite-group quantum-double constructions](https://arxiv.org/abs/1011.1942),
while the general equivariant-kernel viewpoint is developed in
[Cohen–Geiger–Weiler](https://arxiv.org/abs/1811.02017).

The executable certificate is
[`apoly/nonabelian_transfer_blocks.py`](apoly/nonabelian_transfer_blocks.py),
with evidence in
[`evidence/nonabelian-transfer-blocks-v1.json`](evidence/nonabelian-transfer-blocks-v1.json).

> **Freeze evidence, not ontology.**
