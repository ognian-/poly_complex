# Work 660 — Fourier universality without automatic self-duality

Status: complete. Date: 2026-09-01.

For a finite abelian group \(A\), its character group \(\widehat A\) is a
canonical **dual object**. The evaluation pairing

\[
\widehat A\times A\longrightarrow U(1)
\]

is perfect, and Fourier transform gives an algebra isomorphism

\[
\boxed{
\mathbb C[A]_{\mathrm{conv}}
\xrightarrow{\ \mathcal F\ }
\operatorname{Fun}(\widehat A)_{\mathrm{pointwise}}.}
\tag{60.1}
\]

Consequently every finite abelian equivariant transfer is canonically
diagonalized on \(\widehat A\). For a kernel \(k\):

- \(T_k\) is invertible exactly when no \(\widehat k(\chi)\) vanishes;
- \(T_k\) is unitary exactly when every multiplier has magnitude one;
- \(T_k\) is self-adjoint exactly when
  \(k(-a)=\overline{k(a)}\).

None of these statements identifies \(A\) with \(\widehat A\).

## The refined gate sequence

The campaign can now sharpen Theory 45:

\[
\boxed{
\begin{array}{rcl}
\text{equivariance}&\Rightarrow&\text{unique convolution kernel},\\
\text{abelianity}&\Rightarrow&\text{scalar spectrum on }\widehat A,\\
\text{source perfect pairing}&\Rightarrow&A\cong\widehat A,\\
\text{source quadratic refinement}&\Rightarrow&\text{distinguished flat kernel}.
\end{array}}
\tag{60.2}
\]

The first two layers are universal in their declared sectors. The last two
are additional source structure. In particular, the bare cyclic group
\(C_5\) has several coordinate perfect pairings but none invariant under its
full automorphism action in the simultaneous self-pairing sense. By contrast,
the 120 lattice controls carry their pairing and quadratic phase from their
Gram source.

## Reconstruction

Across all 54 finite abelian types of order at most 32, the certificate checks
1,017 characters, 613,743 basis-kernel eigenvector identities, 5,085 Fourier
inversion values, and 118,595 general-kernel spectral identities. Delta
kernels are unitary, constant kernels are singular, and symmetric kernels
have real spectra in every panel.

The tuple used to enumerate a character is recorded only as a presentation
of \(\widehat A\), never as an undeclared identification with \(A\).

The executable certificate is
[`apoly/fourier_transfer_representation.py`](apoly/fourier_transfer_representation.py),
with evidence in
[`evidence/fourier-transfer-representation-v1.json`](evidence/fourier-transfer-representation-v1.json).

> **Freeze evidence, not ontology.**
