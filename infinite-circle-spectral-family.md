# A genuine infinite Fourier spectral family

Status: proved explicit family. Date: 2026-09-10.

## Carrier and domain

Under Fourier transform take `H=ell^2(mathbb Z)`, let the trigonometric
polynomials act by finite sums of bilateral shifts `U^k`, and set

\[
D_\alpha e_n=(n+\alpha)e_n,
\qquad
\operatorname{Dom}D_\alpha=
\{\xi:\sum n^2|\xi_n|^2<\infty\}=H^1(S^1).                  \tag{IF.1}
\]

This is a genuinely infinite odd spectral triple.  Every `D_alpha` is a real
diagonal self-adjoint operator on the common domain.  The resolvent is
diagonal with entries tending to zero, hence compact but not finite rank.

## Commutator, metric, and summability

The Fourier calculation

\[
[D_\alpha,U^k]=kU^k,
\qquad [D_\alpha,M_f]=-iM_{f'}                              \tag{IF.2}
\]

is independent of `alpha`.  Therefore `L(f)=|f'|_infinity`, and Lipschitz
duality gives the shorter arc-length metric on pure states of the circle.

The heat and resolvent sums are honest infinite series:

\[
\operatorname{Tr}e^{-tD_\alpha^2}
=\sum_{n\in\mathbb Z}e^{-t(n+\alpha)^2}
\le 1+\sqrt{\pi/t},                                        \tag{IF.3}
\]

uniformly for `alpha in [0,1]`.  Integral comparison also proves
`Tr(1+D_alpha^2)^(-p/2)<infinity` exactly for `p>1`; the spectral dimension is
one.  This is the first Theory 112 analytic family whose compactness and
summability are not automatic finite-dimensional facts.

## Gap strata and response

On `alpha in [delta,1-delta] subset (0,1)`, the gap is at least `delta`.
The perturbation `D_beta-D_alpha=(beta-alpha)I` is bounded, preserves the
domain, and commutes with the algebra, so the metric stays fixed even though
the spectrum and heat representatives move.

At `z=i`, every response jet is explicit:

\[
\partial_\alpha^k(D_\alpha-i)^{-1}
=(-1)^k k!(D_\alpha-i)^{-k-1}.                              \tag{IF.4}
\]

The zeroth Fourier tail converges in operator norm like `1/(N-1)`.  For
`k>=1`, the jet converges in trace norm with tail at most
`2(k-1)!/(N-1)^k`.  Thus the full response tower is analytic and uniformly
recoverable on compact parameter strata.

## Why spectral cutoffs are not spectral triples over the same algebra

Let `P_N` retain modes `-N,...,N` and `T_N(a)=P_N a P_N`.  Although spectra,
resolvents, heat traces, and response jets converge, the compressed shift has

\[
T_N(U^*)T_N(U)=1-|N\rangle\langle N|,
\quad
T_N(U)T_N(U^*)=1-|-N\rangle\langle-N|.                      \tag{IF.5}
\]

The rank-one multiplicativity defect persists at every cutoff.  Consequently
`T_N` is not a star-representation of `C(S^1)`, and no finite Connes state
metric over that same algebra is inferred.  This separates analytic
approximation from algebraic spectral-triple approximation.

## JLO transgression and the wall

Inside `0<alpha<1`, bounded theta-summable homotopy makes the odd JLO classes
cohomologous.  For `U(z)=z`, the nonnegative spectral projection spans
`e_n,n>=0`, so

\[
\operatorname{Index}(P_\alpha U P_\alpha)=-1.               \tag{IF.6}
\]

Crossing an integral `alpha` moves one eigenvalue through zero and has spectral
flow `+1`.  The transgression is therefore stratum-local; spectral flow is the
wall residual.  A square finite section has index zero and is not a proof of
the infinite pairing.

Regularity of this circle model follows directly because iterated commutators
with `|D|` preserve rapid Fourier decay.  No reconstruction axiom is exported
from this model to an arbitrary graph, ETP, EML, factorization, or singular
carrier.

> **Freeze evidence, not ontology.**
