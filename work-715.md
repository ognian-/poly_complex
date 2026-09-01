# Work 715 — One Hodge circuit controls algebra, positivity, and metric loss

Status: complete. Date: 2026-09-02.

The alternating circuit observed in the cyclic fixtures is now promoted to
the general corank-one determinant theorem, with its positivity and metric
readings kept typed.  The executable panel is
[apoly/corank_one_hodge_circuit_theorem.py](apoly/corank_one_hodge_circuit_theorem.py),
with archive
[evidence/corank-one-Hodge-circuit-theorem-v1.json](evidence/corank-one-Hodge-circuit-theorem-v1.json).

## The corank-one Hodge theorem

Let \(Z\) be an \(n\times(n-1)\) full-rank matrix and define

\[
\boxed{
c_i=(-1)^i\det Z_{\widehat i}.}
\tag{715.1}
\]

The vector \(c\) is the Hodge dual of the \((n-1)\)-blade formed by the
columns of \(Z\).  Laplace expansion gives

\[
\boxed{Z^{\mathsf T}c=0.}
\tag{715.2}
\]

Since the kernel is one-dimensional, \(c\) is its canonical oriented
generator up to the declared volume convention.

The executable panel checks six exact sizes \(n=2,\ldots,7\), and generic
polynomial Laplace identities for \(n=2,3,4\).  The determinant proof of
(715.2) is dimension independent.

## Cofactor naturality

For \(A\in GL_n\) and \(B\in GL_{n-1}\), maximal-minor functoriality gives

\[
\boxed{
c(AZB)
=\det(A)\det(B)A^{-\mathsf T}c(Z).}
\tag{715.3}
\]

Thus a source generator change acts on the syzygy by the cofactor
representation, while a target basis change contributes its determinant.
All source, target, and combined transformations in the six panels satisfy
(715.3).  Three hostile alternatives fail in every size: unsigned minors,
the naïve source action \(Ac\), and omission of \(\det B\).

For a positive diagonal row rescaling

\[
D=\operatorname{diag}(s_0,\ldots,s_{n-1}),
\]

one obtains the especially transparent coefficient transport

\[
c_i(DZ)
=\left(\prod_{j\ne i}s_j\right)c_i(Z)
=\det(D)s_i^{-1}c_i(Z).
\tag{715.4}
\]

Every individual minor scaling and the resulting syzygy are checked
exactly.

## Positivity selects support; minors supply weight

If all ordered maximal minors are positive, (715.1) alternates in sign.
Its even and odd supports select the two circuit triangulations.  But two
different objects must remain visible:

\[
\begin{array}{ccl}
\partial[0\cdots n-1]
&=&\sum_i(-1)^i[0\cdots\widehat i\cdots n-1],\\[1mm]
Z^{\mathsf T}c
&=&\sum_i(-1)^i\det Z_{\widehat i}\,Z_i=0.
\end{array}
\tag{715.5}
\]

The first is the unit cellular boundary furnishing the fillers of Works 708
and 712.  The second is a volume-weighted linear syzygy.  Their sign support
agrees, but their magnitudes generally do not.  Nonconsecutive positive
Vandermonde nodes make this distinction explicit in every nontrivial panel.

This is an important form of unification: incidence and coefficient
factorization are two observers on one Hodge circuit, not one object erased
into the other.

## Cauchy–Binet recovers the metric residual

The same maximal minors obey

\[
\boxed{
c^{\mathsf T}c=\det(Z^{\mathsf T}Z).}
\tag{715.6}
\]

This is Cauchy–Binet.  Moreover,

\[
\boxed{
\frac{cc^{\mathsf T}}{c^{\mathsf T}c}
=I-Z(Z^{\mathsf T}Z)^{-1}Z^{\mathsf T}.}
\tag{715.7}
\]

The left side is the rank-one projector built from the coefficient/Hodge
circuit; the right side is the metric projector onto the information lost
by \(Z\).  Both identities hold in all six panels.

Equations (715.6)–(715.7) explain Work 711's residual norm rather than merely
matching it.  For a two-row lift fiber, the residual basis Gram matrix is

\[
(c^{\mathsf T}c)I_2.
\]

Metric loss, maximal-minor factorization, and the algebraic kernel are three
readings of the same corank-one Hodge object.

## Cross-lineage strength

- **Poly/factorization:** maximal minors are the exact coefficients of the
  row syzygy.
- **Fold:** \(c\) is the vertical direction and (715.7) retains its metric
  projector.
- **Positive geometry:** \(\operatorname{sign}(c)\) selects the two circuit
  triangulations.
- **Object per dimension:** unit incidence, weighted syzygy, kernel line,
  and metric projector coexist without type collapse.
- **ETP/exterior:** the column blade and its Hodge dual give a precise
  exterior proof object; a native ETP proof cell still requires a declared
  interpretation rather than being inferred.
- **Work 699:** at \(n=2\), (715.1) is exactly the quarter-turn that sends a
  two-generator row to its Koszul syzygy.

## Boundaries retained

- Algebraic cofactor naturality holds for arbitrary invertible \(A\), but
  arbitrary source changes need not preserve total positivity.
- Circuit sign support is not circuit magnitude.
- The unit cellular boundary is not the weighted linear syzygy.
- The projector uses the declared Euclidean/Frobenius metric.
- Maximal minors are not asserted to be prime elements in every coefficient
  ring.
- No ETP proof constructor is manufactured by analogy.
- Reflection has still inspected no candidate.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import corank_one_hodge_circuit_theorem as m; print(m.self_check())'

Frozen report digest:

    88811f70d69a895e2addba1d236629736d2f426c021f462e7fa10b429365e376

> **Freeze evidence, not ontology.**
