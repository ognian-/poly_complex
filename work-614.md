# Work 614 — Finite cyclic-cover realization

Status: complete. Date: 2026-09-01.

Let \(X_A^{(m)}\) be the connected degree-\(m\) cyclic cover of the
Theory-42 realization. If \(T_m\) is the integral cyclic shift and
\(Q_m=T_m-I_m\), its cellular chain complex is obtained literally from the
universal-cover complex by

\[
q\mapsto Q_m.
\]

Thus it has cell ranks

\[
m(1,2,d+1,2d,d)
\]

and total size \(m(4d+4)\). Sixty prime, prime-power, even-composite,
rank-one, rank-two, collapse, and nontrivial-cover controls verify all three
adjacent boundary products and the exact rational ranks

\[
(m-1,m,dm,dm).
\]

Consequently

\[
b_\bullet(X_A^{(m)};\mathbb Q)=(1,1,0,0,0).
\]

This does not make the finite chain complex integrally exact. Writing
\(S=R/(z^m-1)=\mathbb Z[C_m]\), the length-one resolution of \(S\) over
\(R\) gives

\[
0\to S\otimes_R H_n(\widetilde X_A)
\to H_n(X_A^{(m)})
\to \operatorname{Tor}_1^R
  (S,H_{n-1}(\widetilde X_A))\to0.
\]

Since only \(H_0=\mathbb Z\) and \(H_2=M_A\) survive upstairs,

\[
\boxed{
H_0=\mathbb Z,\quad H_1=\mathbb Z,\quad
H_2=\operatorname{coker}(z^m-1\mid M_A),\quad
H_3=\ker(z^m-1\mid M_A),\quad H_4=0.}
\]

The square-zero action makes this completely explicit:

\[
z^m-1=mNA\pmod {N^2}.
\]

Every bounded control has equal kernel and cokernel order, as required for
an endomorphism of the finite group \((\mathbb Z/N^2)^d\). The new lesson
is already useful: the rational Hodge nullity of every finite cover is just
that of a circle, while finite \(H_2/H_3\) can still vary with \(A,N,m\).
Metric spectra must therefore be interpreted separately from torsion
homology.

> **Freeze evidence, not ontology.**
