# Logarithmic differentiation carries orbit products to orbit sums

Status: exact finite rational-function theorem. Date: 2026-09-07.

Let `D=q d/dq`.  On nonzero Laurent polynomials over `Q(zeta_3)`, define
`dlog(f)=D(f)/f`.  For the cyclic orbit norm of Work 1827,

\[
 \operatorname{dlog}N(f)
 =\sum_{j=0}^{2}\operatorname{dlog}(f(\zeta_3^jq)).       \tag{1828.1}
\]

This is the exact multiplicative-to-additive adapter:

\[
 \text{orbit product with factor provenance}
 \xrightarrow{\operatorname{dlog}}
 \text{orbit sum of local responses}.                    \tag{1828.2}
\]

The exponent Frobenius and normalized trace also satisfy

\[
 D\varphi_p=p\varphi_pD,
 \qquad
 \tau_pD=pD\tau_p.                                       \tag{1828.3}
\]

The scalar `p` is therefore a response weight created by contraction of the
exponent lattice.  Erasing it would make the derivative square false.

The adapter is not reversible: multiplying `f` by a nonzero constant leaves
`dlog(f)` unchanged, and zeroes of `f` are excluded in the fraction-field
interpretation.  The logarithm here is formal/logarithmic differentiation;
it is not silently identified with the branched complex logarithm of EML.

The source paper uses `q d/dq log` in recovering classical Coleman's
isomorphism.  Equation (1828.1) is our finite algebraic theorem, not that
cohomological comparison.

