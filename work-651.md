# Work 651 — Intrinsic transfer kernels and periodic traces

The dynamics frontier now has two natural transfer systems.  Neither begins
with an arbitrary circulant matrix.

## Marked cyclic evolution

The ring-marked cyclic group supplies the two steps \(\pm1\), hence

\[
(A_nf)(x)=f(x+1)+f(x-1).
\]

Characters diagonalize this operator with eigenvalues

\[
\lambda_r=2\cos(2\pi r/n).
\]

For orders two through twelve and powers one through eight, direct matrix
multiplication, character spectra, and periodic walks agree exactly:

\[
\boxed{
\operatorname{tr}(A_n^k)
=\sum_r\lambda_r^k
=n\,\#\{(\epsilon_1,\ldots,\epsilon_k)\in\{\pm1\}^k:
\sum_i\epsilon_i=0\pmod n\}.}
\]

On the \(p\)-power towers, pullback along every adjacent reduction map
intertwines these operators.  Normalized Haar measure is stationary, so the
finite transfer systems assemble into a continuous operator on cylinder
functions of \(\mathbb Z_p\).

## Quadratic discriminant evolution

The intrinsic lattice weight gives the convolution operator

\[
(T_Lf)(x)
=\sum_y e^{\pi i q_L(y)}f(x+y).
\]

Its eigenvalues are the already certified Fourier coefficients
\(\widehat w_L(s)\).  Since every one has magnitude
\(\sqrt{|A_L|}\),

\[
\boxed{|A_L|^{-1/2}T_L\text{ is unitary}.}
\]

Thus the same quadratic structure simultaneously supplies an action, a
Fourier spectrum, a transfer operator, and a norm-preserving evolution.

This makes the path/dynamics bridge concrete: traces count closed weighted
paths, while character sectors give the spectrum.  The broader relation
between transfer operators and dynamical zeta functions is classical—for
example in [Ruelle's interval-map formulation](https://arxiv.org/abs/math/9404235)—but
the present result claims only the exact finite and profinite systems above.
No hyperbolicity, Fredholm determinant convergence, or Lorenz dynamics is
inferred.

The executable certificate is
[`apoly/intrinsic_transfer_traces.py`](apoly/intrinsic_transfer_traces.py),
with evidence in
[`evidence/intrinsic-transfer-traces-v1.json`](evidence/intrinsic-transfer-traces-v1.json).

> **Freeze evidence, not ontology.**
