# Theory373 bounded cusp and source-regularity review

Advisory only. Receiver-local root adjudication remains the sole promotion
boundary; automatic_promotions = 0. This review does not write the atlas,
grammar, scope, continuity ledger, or corpus. It starts at repository commit
67cd8404f943fe2a03620960b538c90262053617. The source anchors and all consumed
file digests are frozen in the companion JSON. No first-origin, native-port,
optimality, or formal-kernel claim is made.

## 1. What the source actually assumes

The pinned source is arXiv:2609.15805v1, the local TeX file
`../poly-assist/sources/arxiv/2609.15805v1/source/SincEquationAug2026__1_.tex`.
The introduction, lines 116–125, defines a finite Borel measure on the positive
half-line and mentions unspecified mild assumptions. The specific earlier
analytic lemma, lines 172–185, and entire-function proposition, lines 190–207,
have their own explicit analytic or entire hypotheses. Those hypotheses are
not attached to the subsequent finite-measure paragraph or factorization
lemma.

Lines 256–258 assert a finite measure's continuous Fourier transform extends
analytically to the complex plane. Lines 262–277 give an ODE lemma with an
explicit assumption that both f and G are differentiable with locally bounded
derivatives. That conditional lemma is not refuted by the examples below.
Lines 281–290 instead invoke the ODE lemma after asserting that finiteness
alone makes f and G continuously differentiable. No finite first moment,
compact support, or exponential moment is imposed there. The Cauchy measure
below meets even the stronger bounded-monotone/BV Stieltjes interpretation.

Two additional convention guards matter. Lines 214–220 display a Fourier
normalization factor 1/sqrt(2 pi), whereas the sinc-to-average computation in
line 288 uses a characteristic-transform convention with factor 1. Our
formulas below explicitly use G(x) = integral exp(i x s) dmu(s); switching to
the displayed source normalization scales G and the associated identity.
The regularity counterexample survives that nonzero scaling. Line 288 also
replaces the measure by its symmetrization. The sinc integral sees only the
even part of a measure, so this replacement changes the raw Fourier transform
unless the receiver explicitly selects the even part. Symmetry implies a
real even transform for a real measure; a symmetric complex measure need not
give a real transform.

## 2. Exact Cauchy counterexample

Take the finite positive probability measure on R

    dmu(s) = ds / [pi (1+s^2)].

Its CDF is F(s) = 1/2 + arctan(s)/pi, a bounded monotone function of bounded
variation. Its absolute first moment diverges. For x>0, close the integral of
exp(i x z)/(1+z^2) in the upper half-plane. On a radius-R semicircle, the
exponential has modulus at most 1 and the remaining integral is bounded by
pi R/(R^2-1), which tends to zero. The pole at i has residue exp(-x)/(2i),
giving G(x)=exp(-x). Close in the lower half-plane for x<0, or use symmetry;
at x=0 normalization follows from the arctangent integral. Thus

    G(x) = exp(-|x|).

For the sinc convention sinc(0)=1, bounded-kernel Fubini is valid because mu
is finite. The identity sinc(z)=integral_0^1 cos(t z) dt gives

    f(x) = integral_R sinc(x s) dmu(s)
         = integral_0^1 exp(-t |x|) dt
         = (1-exp(-|x|))/|x|  (x != 0),    f(0)=1.

Equivalently use the introductory half-line measure
`dS(s)=2 ds/[pi(1+s^2)]`, s>=0, and its symmetric extension mu. The raw
one-sided complex Fourier transform of S must not be substituted for G.

The origin expansions are

    G(x)=1-|x|+O(x^2),
    f(x)=1-|x|/2+O(x^2).

Hence G has right/left derivatives -1 and +1; f has right/left derivatives
-1/2 and +1/2. Neither is differentiable at zero. Neither has an entire
extension agreeing with its real restriction. For mu, the complex integral
also diverges at every nonreal argument because of exponential growth on one
tail. For the positive half-line S, the sinc integral on either imaginary
axis direction diverges because sinh(|y|s)/(|y|s) grows exponentially.

For x!=0 set r=|x|. Direct differentiation gives

    x f'(x)+f(x)
      = r d/dr[(1-exp(-r))/r]+(1-exp(-r))/r
      = exp(-r)=G(x).

This is an exact hostile example to the finite-measure regularity assertions.
It is not a hostile example to the correctly guarded ODE lemma, because that
lemma's differentiability hypotheses fail.

## 3. Correct continuous and distributional receiver

For any continuous G on R, define

    f(x)=integral_0^1 G(t x) dt,
    H(x)=x f(x)=integral_0^x G(s) ds,

with f(0)=G(0). Then H is C1 and H'=G everywhere. The function f is
continuous everywhere and C1 on R minus {0}; it satisfies xf'+f=G there.
The distributional product rule gives

    D(x f)=x Df+f=G

on all of R. This statement neither asserts nor requires f'(0). The off-zero
quantity xf'+f has the continuous extension G(0) at zero, but writing
0*f'(0)+f(0) as a classical evaluation is invalid when f'(0) does not exist.

Conversely, for continuous f and G with D(xf)=G, the function
xf-integral_0^x G(s) ds is distributionally constant. Its value at zero is
zero by continuity, so f is the average above. On the two punctured
half-lines the separate homogeneous constants are C_+/x and C_-/x;
continuity at zero forces both to vanish. This gives the repaired continuous
uniqueness statement without imposing unnecessary differentiability on G.

For a finite real or complex measure mu, the universally valid sinc identity
is

    integral sinc(x s) dmu(s)
      = (1/2) integral_{-1}^1 G(t x) dt
      = integral_0^1 G_even(t x) dt,
    G_even(x)=(G(x)+G(-x))/2.

For example mu=delta_1 gives f=sinc(x), raw G=exp(i x), and
integral_0^1 G(t x)dt=(exp(i x)-1)/(i x), which differs from f. The raw ODE
quantity xf'+f is cos(x), the transform of (delta_1+delta_-1)/2. Thus one
cannot recover a nonsymmetric raw measure from its sinc transform. This is
independent of the Cauchy regularity obstruction.

A sufficient C1 guard is integral |s| d|mu|(s)<infinity. Dominated
differentiation gives G'=integral i s exp(i x s) dmu(s) and a continuous
derivative; the average then has f'(0)=G'(0)/2. For a symmetric measure both
derivatives are zero. This moment guard is sufficient, not asserted necessary.
A sufficient entire guard is integral exp(R|s|) d|mu|(s)<infinity for every
R>0; compact support is a stronger sufficient condition. A single finite
exponential moment instead provides a strip, not automatically the whole
complex plane. Raw/even transform selection and normalization remain
separate guards.

## 4. Literal whole-Gamma clock: direct origin asymptotic

The assigned literal clock, for lambda>=0, is

    Psi(lambda)=(1/2) integral_0^infinity exp(-t)
                log(1+3 lambda/(4 t^2)) dt,    Psi(0)=0.

This is finite: near zero its positive integrand has integrable logarithmic
growth, and at infinity log(1+3lambda/(4t^2))<=3lambda/(4t^2).
For lambda>0 put b=sqrt(3lambda)/2. Substitution t=b y yields

    Psi(lambda)=(b/2) integral_0^infinity exp(-b y) h(y) dy,
    h(y)=log(1+y^-2).

The function h is integrable: h(y)=O(|log y|) near zero and O(y^-2) at
infinity. Moreover integration by parts, with y h(y) tending to zero at both
endpoints, gives

    integral_0^infinity h(y)dy
      = -integral_0^infinity y h'(y)dy
      = 2 integral_0^infinity 1/(1+y^2)dy
      = pi.

Dominated convergence, using 0<=exp(-b y)h(y)<=h(y), therefore proves

    Psi(lambda)/sqrt(lambda) -> pi sqrt(3)/4 =: c,
    Psi(lambda)=c sqrt(lambda)+o(sqrt(lambda))  as lambda decreases to 0.

This is an independently written analytic derivation, not a quadrature claim
or a formal-kernel proof. It also gives the exact global bound
0<=Psi(lambda)<=c sqrt(lambda).

For the useful alternate route, differentiation under the integral is valid
at every lambda>0: on a compact positive-lambda interval the derivative is
bounded by a constant near t=0 and by an exponential-integrable function
elsewhere. Consequently

    Psi'(lambda)=(3/8) integral_0^infinity
                         exp(-t)/(t^2+3lambda/4) dt,
    Psi'(lambda) ~ pi sqrt(3)/(8 sqrt(lambda)).

For x>0 write k=sqrt(3)x/2 and Phi(k)=Psi(x^2). Differentiating with respect
to k and substituting t=k y gives

    Phi'(k)=integral_0^infinity exp(-k y)/(1+y^2) dy.

Integrating in k by positive Tonelli gives

    Phi(k)=integral_0^infinity (1-exp(-k y))/[y(1+y^2)] dy.

Thus Phi'(0+)=pi/2 and d/dx Psi(x^2)->c as x decreases to zero through
positive values. This second route agrees with the direct scaling proof.
The Phi representation and initial slope are already written inputs in
`campaign-code/theory372/analytic/proofs-v1.md`, lines 121–125. The present
review consumes that lineage as a necessary cross-source regularity control;
it does not claim a new first origin for the asymptotic.

## 5. Cusp, sinc average, and the finite-atom falsifier

For a fixed real u>0 define

    G_u(x)=exp[-u Psi(x^2)].

It has expansion G_u(x)=1-u c|x|+o(|x|); its right/left derivatives are -u c
and +u c. It is continuous but not differentiable at zero. It is smooth off
zero. For u=0 it is the constant 1 and the cusp obstruction disappears.
Its average f_u(x)=integral_0^1 G_u(t x)dt satisfies

    f_u(x)=1-(u c/2)|x|+o(|x|),

since an epsilon bound for the remainder of G_u(y) on |y|<=|x| integrates
against t and integral_0^1 t dt=1/2. Thus f_u also fails differentiability at
zero, with right/left derivatives -u c/2 and +u c/2. The identities in
section 3 apply unchanged. In particular x f_u is C1, and the full-line
equation holds distributionally.

Let a finite positive atomic clock have finite weights alpha_j>=0 and
strictly positive finite rates r_j>0, j=1,...,N:

    Psi_N(lambda)=sum_j alpha_j log(1+lambda/r_j).

This includes the finite t_j>0 quadrature of the assigned clock, with
alpha_j=w_j and r_j=4t_j^2/3 (the weight convention may absorb the factor
1/2). For each fixed finite clock,

    M_N=sum_j alpha_j/r_j<infinity,
    Psi_N(lambda)=M_N lambda+O(lambda^2),
    G_{u,N}(x)=exp[-u Psi_N(x^2)]
              =1-u M_N x^2+O(x^4),
    G_{u,N}'(0)=0.

Its averaged f_{u,N} likewise has derivative zero at zero. For u>0 the
whole-clock right derivative is -u c and the averaged right derivative is
-u c/2. Therefore each finite positive atomic approximation has an exact
origin right-derivative mismatch u c (respectively u c/2). No sequence of
these finite clocks can converge in C1 on a half-neighborhood including
zero, or satisfy an origin-inclusive uniform derivative-error bound smaller
than this mismatch. The whole curve is not even C1 on a full neighborhood.

This does not obstruct value convergence, convergence of a declared moment,
or derivative convergence on a domain lambda>=lambda_0>0 or |x|>=x_0>0.
There is no positive lower bound asserted on value error. A countable clock
with rates accumulating at zero, a non-atomic clock, or a receiver excluding
zero can change this guard. A rate at zero is outside the displayed finite
clock formula. Choosing N as a function of x and taking a diagonal limit
does not justify exchanging derivatives and limits.

## 6. Bounded receiver conclusion and reopening conditions

Accept as a receiver-local advisory obstruction: finite measure alone does
not permit the pinned source's analytic/C1 assertion or its unguarded
classical all-real factorization invocation. The literal whole-Gamma curve
and its average exhibit the same classical-origin obstruction for every
u>0; finite strictly positive clock atoms preserve derivative zero and hence
cannot repair it by an origin-inclusive derivative certificate.

The finite-measure sinc identity, correctly symmetrized, and the continuous
identity D(xf)=G remain available. The source's conditional differentiable
ODE lemma remains available when its actual hypotheses are proved. Reopen a
classical C1 source port if the actual receiver supplies an adequate moment
or direct differentiability guard, uses a changed clock, sets u=0, or excludes
the singular origin. Reopen an entire port only after proving an actual
entire/exponential-integrability guard. A changed raw measure must retain its
odd part separately; sinc data alone cannot select it.

These conclusions do not construct a native law/state map, identify an
original81 or recorder receiver, close a broader parent, select a finite atom
approximation, establish new entropy/reset bounds, or promote a source claim.
Source hypotheses, exact examples, independent analytic derivations, and
root adoption are distinct authority steps.
