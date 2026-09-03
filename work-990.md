# Work 990 — the chosen tilt acquires an additive A-inf bridge

Status: complete. Date: 2026-09-03.

The adapter and denominator gate are in
[apoly/ainf_harmonic_witt_adapter.py](apoly/ainf_harmonic_witt_adapter.py),
with evidence in
[evidence/Ainf-harmonic-Witt-adapter-v1.json](evidence/Ainf-harmonic-Witt-adapter-v1.json).

## Result

For the chosen perfectoid field
\(K=\widehat{\mathbb Q_3(3^{1/3^\infty})}\), its tilt \(K^\flat\), and

\[
A_{\inf}=W(\mathcal O_{K^\flat})
  \xrightarrow{\theta}\mathcal O_K,
\]

every row-finite integer matrix on an indexed coefficient family commutes
with Witt truncation, functorial group actions, and \(\theta\). The reason is
structural: these maps are additive and fix integers, while each output uses
only finitely many integer multiples and sums.

This gives Catalan convolution and the division-free group norm an actual
chosen-tilt bridge. It is not an additive isomorphism between the tilt and
untilt; \(A_{\inf}\) is the reconstruction object between them. Forty-eight
constant-Witt shadows verify truncation and theta compatibility.

Rational operators expose the exact gate. A denominator prime to three is a
unit and the square remains integral. A factor of three forces passage to
\(A_{\inf}[1/3]\) and \(K\), so it no longer defines the same integral
completed-solid operator. The Work 986 Green panels realize both cases;
restriction to old coordinates has exactly the coarse admission status.
Reynolds division by 12 is likewise blocked integrally, while its norm is not.

The perfectoid and \(A_{\inf}\) interfaces use [Perfectoid
spaces](https://arxiv.org/abs/1111.4914) and the primary [A-inf
construction](https://arxiv.org/abs/1608.00922). No prismatic cohomology or
ghost-conservativity claim is made.
