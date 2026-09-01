# Work 615 — Cellular Hodge and Fourier geometry

Status: complete. Date: 2026-09-01.

The first metric realization is deliberately modest: every lifted cell in
the finite cyclic cover is declared orthonormal. For boundary
\(D_k:C_k\to C_{k-1}\),

\[
\Delta_k=D_{k+1}D_{k+1}^{\mathsf T}+D_k^{\mathsf T}D_k.
\]

Forty exact controls have nullities

\[
\boxed{(1,1,0,0,0),}
\]

recovering the rational homology from Work 614 and, necessarily, forgetting
its finite \(H_2/H_3\). Exact traces, four spectral moments in every degree,
and five selected characteristic polynomials retain much more of the
declared presentation geometry.

The trace formula is transparent:

\[
\operatorname{tr}\Delta_k
=\lVert D_k\rVert_F^2+\lVert D_{k+1}\rVert_F^2.
\]

Writing \(L=I_d\otimes Q_m-NA\otimes I_m\) and
\(G=B_d^{\mathsf T}B_d\), the four boundary norms are

\[
\lVert Q_m\rVert_F^2,quad m(d+1),quad
2dmN^4+\operatorname{tr}(L^{\mathsf T}(G\otimes I_m)L),quad
dmN^4+\lVert L\rVert_F^2.
\]

All forty direct matrix values agree with these formulas.

Over \(\mathbb C\), the discrete Fourier transform diagonalizes \(T_m\).
The full unit Laplacian is therefore the orthogonal direct sum of the small
blocks obtained by

\[
q=\zeta-1,\qquad \zeta^m=1.
\]

The first four moments reconstructed from all Fourier blocks agree with the
integral matrices in every control. This is a characteristic-zero
explanation, not permission to use a semisimple Fourier split modulo primes
dividing \(m\).

For positive declared degree weights \(G_k=w_kI\),

\[
D_k^\dagger=G_k^{-1}D_k^{\mathsf T}G_{k-1},\qquad
\Delta_k=D_{k+1}D_{k+1}^\dagger+D_k^\dagger D_k.
\]

The exact fixture \((w_0,\ldots,w_4)=(1,2,3,5,7)\) preserves every
nullity and changes the nonzero traces. This is the sharp distinction we
needed: Hodge kernels are homological; nonzero Hodge spectra belong to the
chosen metric presentation.

> **Freeze evidence, not ontology.**
