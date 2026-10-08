# The original clock: two-sided moment strip and controlled Mellin inversion

This is a prospective-root derivation following the frozen questions in
`root-prospective.json`. It uses the original probability clock and the actual
SNC closed-form receiver of Theory359. No stable clock, gamma distribution,
Fox-H formula, infinite-domain algebra map or optimal entropy claim is assumed.
The coefficient u is positive. Put

\[
\Psi(a)=\tfrac12\int_0^\infty e^{-x}\log(1+3a/(4x^2))\,dx,
\qquad F_u(a)=e^{-u\Psi(a)}=\mathbb E[e^{-aS_u}].
\]

The existence of this probability clock is the inherited original-clock
premise; the following bounds concern this exact law. The zero value is
F_u(0)=1. Theory359 gives, for a>0,
\(\Psi(a)=\frac12\log(3a/4)+\gamma_E+R(a)\),
with \(0<R(a)\le4/(3a)\). Its negative moments exist precisely for
\(0<s<u/2\). The new arguments below supply the other end of the moment
strip, contour integrability, finite truncation error and operator passage.

## Small argument and positive moments

For b=\(\sqrt{3a}/2\), substitution x=by gives
\[
\Psi(a)=\tfrac b2\int_0^\infty e^{-by}\log(1+y^{-2})\,dy.
\]
Tonelli applied to \(\log(1+y^{-2})=\int_0^1 2t/(y^2+t^2)\,dt\)
shows that its integral over y>0 is pi. It is an integrable dominating
function. Consequently
\[
\lim_{a\downarrow0}\Psi(a)/\sqrt a=\pi\sqrt3/4.
\]
For 0<a<=1 the same representation gives explicit two-sided bounds
\[
\frac{\sqrt3\log2}{4e}\sqrt a\le\Psi(a)
\le\frac{\pi\sqrt3}{4}\sqrt a.
\]
The lower bound restricts y to [0,1], uses b<1 and log(1+y^-2)>=log2.
Thus \(1-F_u(a)\) is comparable to sqrt(a), using
\(xe^{-x}\le1-e^{-x}\le x\). For 0<p<1 positive Tonelli yields
\[
\mathbb E[S_u^p]
=\frac p{\Gamma(1-p)}\int_0^\infty
  (1-F_u(a))a^{-p-1}\,da.
\]
The integral at infinity is finite. At zero it is finite exactly when p<1/2,
and diverges at p=1/2. All moments p>=1/2 diverge: the contribution of S<=1
to the half moment is finite, and S^p>=S^(1/2) on S>1. The original clock
therefore has infinite first moment for every positive u, even where its
subordinated compact geometric operator is Hilbert trace class.

Together with the inherited negative end, the actual complex moment
\(\mathbb E[S_u^z]\) is absolutely convergent and holomorphic precisely on
\[
 -u/2<\operatorname{Re}z<1/2.
\]
Absolute convergence refers to E[S^Re(z)]; outside the strip it fails,
including both endpoints. S>0 almost surely follows from F_u(a)->0 as
a->infinity, so the positive-real logarithm is unambiguous. On compact
substrips logarithmic derivatives are dominated by two slightly wider real
moments. This supplies holomorphy, without meromorphic continuation or a
gamma-quotient evaluation.

## Scalar contour and a certified truncation estimate

For 0<c<u/2 define the actual Mellin transform
\[
C_u(c+i\tau)=\int_0^\infty a^{c+i\tau-1}F_u(a)\,da
=\Gamma(c+i\tau)\mathbb E[S_u^{-c-i\tau}].
\]
Absolute integrability justifies the equality by Fubini and the elementary
Laplace Mellin integral. Put g_c(x)=e^(cx)F_u(e^x). It is an L1 function,
and its Fourier transform, with positive sign, is C_u(c+i tau).

Differentiation under the defining positive integral is justified at every
positive a by local domination. With beta=4x^2/3,
\[
A=a\Psi'(a)=\tfrac12\int e^{-x}\frac a{a+\beta}\,dx,
\quad
B=a\Psi'(a)+a^2\Psi''(a)
=\tfrac12\int e^{-x}\frac{a\beta}{(a+\beta)^2}\,dx.
\]
Hence 0<=A<=1/2 and 0<=B<=1/8. In the logarithmic variable,
\[
g_c'=(c-uA)g_c,
\quad g_c''=((c-uA)^2-uB)g_c.
\]
Writing \(K=\max(c,u/2-c)^2+u/8\), one has
\(\|g_c''\|_1\le K C_u(c)\). The large/small argument bounds imply
g_c and g_c' vanish at both infinite endpoints, so two integrations by
parts give
\[
|C_u(c+i\tau)|\le C_u(c)\min(1,K/\tau^2).
\]
This proves absolute contour integrability. Fourier inversion therefore
gives, at every a>0,
\[
F_u(a)=\frac1{2\pi i}\int_{c-i\infty}^{c+i\infty}
C_u(s)a^{-s}\,ds.
\]
The integral truncated to |tau|<=T has absolute error at most
\[
 a^{-c} K C_u(c)/(\pi T).
\]
An explicit upper bound for C_u(c) is
\[
 C_u(c)\le1/c+(4/3)^{u/2}/(u/2-c).
\]
Indeed F_u<=1 on (0,1), and the inherited large-a bound gives
F_u(a)<=(4/(3a))^(u/2). Here gamma_E>=0 follows already from Jensen:
\(\int e^{-x}\log x\,dx\le\log\int xe^{-x}\,dx=0\).
For positive integer u and c=u/4, the fully rational upper coefficient is
\[
C_u(c)\le M_u=(4/u)(1+(4/3)^{\lceil u/2\rceil}),
\qquad K=(u^2+2u)/16.
\]
This is a bound for a genuine contour integral, not a claim that C_u is
a finite gamma quotient. Numerical quadrature without interval error does
not inherit this entire certificate.

## Actual positive-gap operator

Let L be the inherited nonnegative selfadjoint SNC Laplacian on the fixed
normalized-volume Hilbert space, P0 its constant projection and Q=I-P0.
Retain an actual proved spectral lower bound delta>0 on Q. Spectral calculus
defines L_Q^-s and its norm is at most delta^-c for Re(s)=c. Therefore
\[
F_u(L)=P_0+\frac1{2\pi i}\int_{c-i\infty}^{c+i\infty}
C_u(s)L_Q^{-s}\,ds
\]
is an absolutely norm-convergent Bochner integral. Spectral calculus and
Fubini give equality with the original subordinate operator. Its positive
part has truncation error at most delta^-c K C_u(c)/(pi T). This holds for
every u>0; Hilbert trace class still requires u>3 on the actual dimension3
carrier. The constant mode is retained exactly, not subjected to a singular
inverse power. No map to a differently weighted diffuse RDIC algebra, no
L-infinity analyticity and no optimal complete entropy follows from this
Hilbert operator identity.

Hostiles: c=0 or u/2; p=1/2; zero gap; omitting P0; substituting a stable
clock; asserting a Fox-H quotient; using Hilbert trace divergence to remove
the invariant state. Native computation may validate supplied rational
parameters, the literal SNC gap bound and the exact tail coefficient, while
the written analytic proof supplies integral realization.
