# The finite Coleman orbit norm is a factorization fold

Status: exact `C_3` Laurent-polynomial theorem. Date: 2026-09-07.

Work over `Q(zeta_3)` and let the cyclic action on Laurent polynomials be

\[
 \sigma_j f(q)=f(\zeta_3^j q).
\]

Define the orbit product

\[
 N(f)=\prod_{j=0}^{2}\sigma_jf.                          \tag{1827.1}
\]

Then `N(f)` is invariant under the cyclic action, has only exponents
divisible by three, and satisfies

\[
 N(fg)=N(f)N(g).                                          \tag{1827.2}
\]

For example,

\[
 N(1-aq)=1-a^3q^3.                                       \tag{1827.3}
\]

The norm is therefore a two-stage fold:

\[
 \text{one factor}
 \longmapsto
 \text{its labelled orbit of factors}
 \longmapsto
 \text{their invariant product}.                         \tag{1827.4}
\]

The second map loses the chosen orbit position and the displayed
factorization.  Indeed, `f`, `f(zeta_3 q)`, and `f(zeta_3^2 q)` generally
differ but have the same norm.  A proof-relevant representation retains the
orbit-labelled factors as the norm residual.

This is the finite algebraic shape of the product in Coleman's norm formula.
It neither constructs norm-compatible cyclotomic units nor proves Coleman's
isomorphism.

