# Theory353 fresh exact-source and orthogonal reading

This bounded advisory intake began after the blind packet was frozen at
`ca7c40e74dec98094189b3ded2ad6b311866f9d4e697e27a22bf8fd94300eeb9`,
on baseline `937142c08b46b31496c58dabea421c98d2379122`. Three mirrored
papers and one official reference were selected; both external mirrors remained
read-only. The packet pins exact bytes, selected proof anchors, guards,
falsifiers, contracts and unread debt in
[theory353-source-packet.json](theory353-source-packet.json). Root alone
adjudicates; automatic promotions remain zero. Parent constructors were already
active before intake. Their higher chains, form primitives and response law
receive no source-first credit here. Selected readings are not full absorption.

Do–Pham, 2610.05948, distinguishes the global *difference* of local potentials
from a global potential for either positive form. At lines58–90 it fixes
`d^c=(i/2pi)(dbar-d)` and `dd^c=(i/pi)d dbar`; common pluriharmonic transition
functions make differences global. The proof/example714–734 constructs a
Kähler form on the blowup of a ball and rules out a global potential by its
positive period on the exceptional projective line. A compactly supported
global potential perturbation preserves that nonzero period. Its comparison
theorem additionally needs Cegrell classes and boundary/gluing hypotheses;
none is imported merely from our smooth formulas. The source is unversioned
in the mirror, with its printed October3 date and exact digest retained.

An independent receiver reconstruction uses the same `d^c` convention. On
`P1`, let `eta=(1/2)dd^c log(1+|z|²)`, of period1, and

    phi_m(z) = (1/2)log[(1+|z|^(2m))/(1+|z|²)^m],
    alpha_m = d^c phi_m,   p_m([u:v])=[u^m:v^m],   m>=1 integral.

The ratio is unchanged by `z -> 1/z`, so phi_m is smooth at both poles and
`p_m*eta-m eta=d alpha_m`. Furthermore
`phi_mn=phi_m∘p_n+m phi_n`, hence
`alpha_mn=p_n*alpha_m+m alpha_n`. These global real primitives concern
differences; eta itself has no global primitive because its period is1.
Power maps with m>1 ramify at0 and infinity. Their pulled-back metric has a
zero tangent direction there, so a cohomological degree relation is not a
symplectic or Hamiltonian map producer.

For the two factors of Q=P1×P1, write S,T for eta1,eta2 and alpha,beta for the
pulled-back primitives of p_m,p_n. Put P=mS+dalpha, Q'=nT+dbeta. Then the
actual differential forms

    C = alpha∧Q' + m S∧beta,
    C' = P∧beta + n alpha∧T

satisfy `dC=P∧Q'-mn S∧T` and `C'-C=d(alpha∧beta)`. The degree1 minus sign
in `d(alpha∧beta)` is essential. Periods give `[eta_i]` as integral generators,
`eta_i²=0`, and `integral_Q eta1∧eta2=1`; for omega=eta1+eta2, omega² is
twice that volume form. This compares forms with integral cohomology classes.
It creates no integral singular simplex maps or selected chain filler, no
ruling triple five-filler, and no seven-filler for the six-cycle. Nor does it
permit the inherited Calabi–Yau import: c1(Q)=2h1+2h2 is nonzero.

Sibisi–Sibisi, 2609.22952v1, gives the GGC diagram at935–963 and its Thorin
interpretation at1031–1055: a Thorin density is Laplace-transformed to the
canonical kernel; dividing that kernel by the jump variable gives the Lévy
density. The exponential of minus the integrated derivative is the law's
Laplace transform. Those passages are a scalar mechanism and source-scoped
examples; the generic diagram does not prove our determinant or supply its
probability limit. Its stable/BFRY densities are different from ours.

For the inherited actual normalized-trace determinant, let psi(a)=F(a)-F(0)
and r=sqrt(3)/2. Its receiver-local candidate is

    rho(lambda) = r/(4 sqrt(lambda)) exp(-r sqrt(lambda)),
    psi'(a) = integral rho(lambda)/(a+lambda) dlambda,
    psi(a) = integral log(1+a/lambda) rho(lambda) dlambda.

The substitution lambda=u² yields `rho dlambda=(r/2)e^(-ru)du`, so the
Thorin mass is1/2. The logarithmic integral is finite near zero since
lambda^(-1/2)|log lambda| is integrable, and finite at infinity by exponential
decay. Positive Tonelli gives

    k(t) = integral exp(-lambda t) rho(lambda) dlambda,
    nu(t) = k(t)/t,
    psi(a) = integral (1-exp(-at)) nu(t) dt.

Here `k(t)=(r/2) integral exp(-tu²-ru)du`. Completing the square gives

    nu(t)=sqrt(3)/(8 t^(3/2)) exp(3/(16t)) Gamma(1/2,3/(16t)), t>0.

Official [DLMF8.2.2](https://dlmf.nist.gov/8.2#E2) fixes the upper-Gamma
integral and principal-path convention; [DLMF8.4.6](https://dlmf.nist.gov/8.4#E6)
identifies Gamma-half with sqrt(pi)erfc. Selected rendered original equations
and a short path-condition capture are retained with URLs, retrieval date,
payload hashes and a local source path in
[source-controls.py](campaign-code/theory353/source-controls.py). Raw TeX
fetches failed because the web tool rejected application/x-tex. This is one
official reference, not a fourth research paper or an operator-law theorem.

Dominated convergence gives `k(t)->1/2` at zero. Thus nu(t) is asymptotic to
`1/(2t)` and has infinite total mass. Nevertheless `integral_0^1 t nu<=1/2`.
At infinity, put u=v/sqrt(t) and dominate by exp(-v²); this gives
`nu(t)~sqrt(3pi)/(8t^(3/2))`. The same bound gives an integrable tail.
The mean diverges: Tonelli gives `integral t nu dt=integral rho/lambda=∞`.
An infinite first moment does not obstruct a normalized positive law.

The actual law producer can be constructed without assuming it from the
source. Truncate nu to epsilon<t<M, with finite mass c. For h>=0, the compound
Poisson mixture `exp(-hc) sum_n (hc)^n/n! p^(convolution n)`, including delta0
at n=0, is a probability measure and has Laplace transform
`exp[-h integral_epsilon^M(1-exp(-at))nu(t)dt]`. For R>0 its tail is at most
`[1-exp(-h psi(1/R))]/(1-exp(-1))`: use the bounded positive function
`1-exp(-x/R)`. Since psi(a)->0 as a↓0 by domination with
`min(t,1)nu(t)`, the mixtures are tight. Every weak subsequential limit has
Laplace transform `exp(-h psi(a))`; uniqueness of positive-measure Laplace
transforms makes the limit unique. Their products imply the convolution law
`mu_h * mu_j = mu_(h+j)`, with mu0=delta0. This is a written receiver-local
construction requiring root review. Thorin mass1/2 is not half a probability;
doubling rho produces the different law mu_(2h), not a required normalizer.
No path-valued process, sampler, transition kernel evaluator or RDIC map is
created by this argument.

Kwaśnicki–Wszoła, 2609.24892v1, provides the orthogonal historical reopening.
Its actual producer is a nonnegative self-adjoint operator with a closed
quadratic form, not a chain dimension or a matching spectral label. The
resolvent contraction proof245–255 and form/spectral comparison288–328 retain
domains and subspace extension. For our scalar psi, positive Tonelli and
`log(1+a/lambda)=integral_lambda^∞ a/[s(a+s)]ds` give

    U(s) = integral_0^s rho = (1-exp(-r sqrt(s)))/2,
    psi(a) = integral a/(a+s) U(s)/s ds.

In the source's convention its CBF measure is `mu(ds)=pi U(s)/s ds`, because
the source has a prefactor1/pi. Near zero its density is O(s^(-1/2)); at
infinity it is O(1/s), giving the required weighted integrability. This is
an actual CBF representation, source-informed but reconstructed locally.
Spectral calculus on a supplied nonnegative self-adjoint L then defines
psi(L), with form domain `integral psi(lambda) d< E_L(lambda)u,u ><∞`.
Applying psi to A_b's eigenvalues is a changed receiver, distinct from the
scalar parameter response F(b). A Hilbert-space spectral contraction is not
a Markov operator on an unspecified positive cone. The existing diffuse
noncommuting A_b, original polygraphic object and RDIC chain-to-law receiver
therefore require explicit producer/comparison maps before importing a law.

There is a particularly cheap hostile control against silent restriction.
The source constructs the form of psi(-Delta) and then restricts it to D
at394–451; this differs from first killing -Delta and then applying psi.
Its main proof499–505 passes equality through resolvents to a common invariant
cyclic space;333–359 explains the holomorphic continuation and positivity
step. For nonmeromorphic psi on a bounded Lipschitz D, the inequalities
`psi(mu_n^Neumann)<lambda_n<psi(mu_n^Dirichlet)` are strict. Our positive
diffuse CBF measure is non-atomic, so this source criterion applies once that
native Laplacian receiver is actually selected. It falsifies an unguarded
equality between the two construction orders, while leaving RDIC unchanged.

The controls pass using exact rational Laurent polynomials and coefficient
checks: five reciprocal charts,25 power-map compositions, product/order
algebra, odd-sign hostile, Thorin Jacobian/mass, Gamma-half square completion,
CBF pi normalization and finite Poisson normalization. They do not machine-
check smoothness, dominated convergence, measure limits, source spectral
theorems or integral chain realization. All15standing v31 gates, original
C4=0/rank84/nonuniform-period debt, general heatFoxH, native Floer and
normalized RDIC remain unchanged. Most of each paper is unread. The strongest
orthogonal successor is a named Markov/RDIC generator and an exact comparison
of its restriction/subordination orders; the primary successor is still the
actual higher integral/form comparison with all maps retained.
