# Work 546 — The homotopy boundary beyond the cellular resolution

Status: complete. Date: 2026-08-31.

For the integral universal cover (Y), Whitehead's low-degree exact sequence
has the form

\[
H_4(Y)\longrightarrow\Gamma(\pi _2Y)\longrightarrow
\pi _3Y\longrightarrow H_3(Y)\longrightarrow0.
\]

Here (Gamma) is the universal quadratic functor; see
[J. H. C. Whitehead, *A Certain Exact Sequence* (1950)](https://doi.org/10.2307/1969511).
This sequence applies to the integral simply connected cover, not to an
arbitrary coefficient-specialized chain complex.

For both nonzero principal coefficients and the mixed matrix, the attached
(4)-cell gives (H_4(Y)=H_3(Y)=0).  Consequently

\[
\pi _3(X)\cong\Gamma(\pi _2(X)).
\]

Thus the linear syzygy is gone, but a quadratic homotopy layer remains to be
computed whenever (pi _2\ne0).

This is not only a warning.  For the principal control (p=2),

\[
\pi _2\cong(\mathbb F_2[z,z^{-1}])^2
\]

contains (mathbb Z/2) as an abelian retract.  Functoriality preserves the
retract under (Gamma), and (Gamma(\mathbb Z/2)\cong\mathbb Z/4).
Therefore (pi _3\ne0) although cellular (H_3=0).  This is a concrete
failure of the forbidden inference.

For a unit (p=\pm z^k), by contrast, (pi _2=0) and the full universal
cover has zero reduced homology in every degree.  It is simply connected and
CW, hence contractible by Hurewicz induction and Whitehead's theorem.  The
total complex is therefore a (K(\mathbb Z,1)), homotopy equivalent to
(S^1).

This is the only asphericity lane promoted.  For the mixed matrix,
(pi _3\cong\Gamma(\operatorname{coker}H)) is now a sharply defined next
problem, not a guessed zero.

> **Freeze evidence, not ontology.**
