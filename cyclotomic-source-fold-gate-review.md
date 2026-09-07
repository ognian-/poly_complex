# Cyclotomic source-and-fold gate review

Status: gate closed. Date: 2026-09-07.

## 1. Earned synthesis

The first gate supplies three operations with distinct roles:

\[
 \varphi_p:q^i\mapsto q^{pi},\qquad
 \tau_p:q^i\mapsto [p\mid i]q^{i/p},\qquad
 N_{\rm orb}(f)=\prod_{j=0}^{p-1}f(\zeta_p^jq).           \tag{1830.1}
\]

The orbit norm lands in the invariant exponent sector, which is the image of
`phi`.  Hence at `p=3` the reduced operator

\[
 \mathcal C(f)=\tau_3N_{\rm orb}(f)                       \tag{1830.2}
\]

is well-defined on finite Laurent polynomials over `Q(zeta_3)`, has rational
coefficients, and satisfies

\[
 \varphi_3\mathcal C(f)=N_{\rm orb}(f),\qquad
 \mathcal C(fg)=\mathcal C(f)\mathcal C(g).               \tag{1830.3}
\]

For linear factors,

\[
 \mathcal C(1-aq)=1-a^3q.                                \tag{1830.4}
\]

Consequently `1-q` and `1+q` are nonconstant fixed points in the finite
panel.  This is an exact polynomial restriction of the defining Coleman
norm formula; it is not the theorem identifying all norm-compatible units.

## 2. One common geometry

The gate reveals a **divisibility-transfer packet**:

- a base incidence selects divisible winding or exponent strata;
- a fold reindexes the selected stratum;
- a transfer either sums lift witnesses or multiplies orbit factors;
- the residual retains killed strata, lift labels, or factor labels;
- logarithmic differentiation changes the multiplicative orbit aggregate
  into an additive response aggregate; and
- nested transfers carry explicit comparison bijections.

Thus the polynomial, factorization, EML/differential, fold, and Work2 loop
lines meet on one packet without their operations becoming identical.

## 3. Boundaries retained

`tau` is not multiplicative on the whole Laurent ring.  It is multiplicative
only after restriction to the invariant exponent sector.  A logarithmic
derivative loses multiplicative constants and requires a nonzero domain.
The finite lift tree is not `M_Iw`; the finite loop fibre is not the
continuous free-loop transfer; and a reduced norm fixed point does not by
itself give a norm-compatible cyclotomic unit.

