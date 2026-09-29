# Theory325 — isolated actual-domain clusters through internal crossings

Baseline `c9a958f1e9db27dd32656d8d73c841dfdacd670d`. The paired blind
packet `theory325-blind-analysis.md` was frozen before this construction.
Authority: written common-domain analytic proof and exact bounded rational
witnesses; not kernel-checked analysis. `automatic_promotions = 0`.
No external source theorem is transferred in this lane.

## 1. A cluster theorem with no internal gap hypothesis

Let `A(a)=A0+aX` be a selfadjoint compact-resolvent family on one dense
operator domain, bounded below, with `0<=X<=I` bounded selfadjoint. On a
real parameter interval suppose its bottom `r` eigenvalues, counted with
multiplicity, lie at most `U`, and the remaining spectrum lies at least
`g>U`. Put `gamma=g-U`. Multiplicities and crossings **inside** this
bottom cluster are allowed. Let `P(a)` be its rank-r orthogonal spectral
projection and `S(a)=Tr(A(a)P(a))` the sum, not an individually labeled
eigenvalue.

The resolvent identity and its local Neumann expansion show that the Riesz
projection around the whole cluster is analytic locally in `a`. Contours
need only avoid the **outer** spectrum: degeneracy within the contour
causes no pole on it. These projections agree on overlapping neighborhoods,
so `P` and `S` are real analytic across internal crossings. The common
operator domain and bounded perturbation are essential here.

At a parameter value, choose an orthonormal eigenbasis `phi_i` in the
cluster and `phi_k` outside it. Differentiating `P^2=P` gives
`PP'P=(1-P)P'(1-P)=0`. Differentiating `[A,P]=0` therefore gives

    <phi_k,P' phi_i> = -<phi_k,X phi_i>/(lambda_k-lambda_i).

Every denominator is at least `gamma`, even if two cluster eigenvalues
are equal. Taking the finite cluster trace and using these off-diagonal
blocks yields

    S'(a)=Tr(PX),
    S''(a)=-2 sum_(i<=r,k>r) |<phi_k,X phi_i>|^2/(lambda_k-lambda_i).

The formulas do not differentiate an arbitrary basis of a multiple
eigenspace. They differentiate the analytic projection. Their sums are
absolutely bounded by the estimates below, which also justify their trace
evaluation. For each unit `phi_i`, writing `p_i=<phi_i,X phi_i>`,

    ||(1-P)X phi_i||^2
      <= ||X phi_i||^2-p_i^2 <= p_i-p_i^2 <= 1/4.

Consequently

    0<=S'<=r,             -r/(2 gamma)<=S''<=0,
    ||P'||_HS^2 <= r/(2 gamma^2).                              (1)

Here Hilbert-Schmidt norms and the trace refer to this actual Hilbert
receiver. Integrating `S''` on any segment inside the isolated interval
proves the two-sided Taylor statement

    -r delta^2/(4 gamma)
       <= S(a+delta)-S(a)-delta S'(a) <= 0.                    (2)

For negative delta the same bound follows from the signed integral
remainder. The theorem concerns the **bottom** cluster. For an interior
cluster, contributions from lower exterior eigenvalues have the opposite
sign, so its concavity cannot be inferred from (1). No such extension is
claimed here.

## 2. Multi-vector residual control of the exact cluster response

Let `W:C^r -> Dom(A)` be an isometry, `T=W*AW`, and
`R=AW-WT`. Assume `T<=uI` and the spectrum of `A` outside the bottom
rank-r cluster is at least `g>u`. Then `K=(1-P)W` satisfies the Sylvester
equation

    A_out K-KT=(1-P)R.

The integral solution is

    K=integral_0^infinity exp(-t A_out)(1-P)R exp(tT) dt.

It converges in Hilbert-Schmidt norm: the integrand is bounded by
`exp(-(g-u)t)||R||_HS`. The equation follows first on vectors in the
actual domain and then by the semigroup identity; the boundary term at
infinity vanishes with the same estimate. Thus

    epsilon := ||(1-P)W||_HS^2 <= ||R||_HS^2/(g-u)^2.           (3)

Both `P` and `Q=WW*` have rank r. In their principal-angle two-planes,
`P-Q` has eigenvalues `+sin(theta_i),-sin(theta_i)` (with the limiting
orthogonal cases included). Hence Cauchy-Schwarz gives

    ||P-Q||_1 = 2 sum_i sin(theta_i)
               <=2 sqrt(r) ||(1-P)W||_HS.

Trace duality now bounds the **exact** response, not the derivative of
an approximate Ritz eigenvalue:

    |S'(a)-Tr(W*XW)| <= 2 sqrt(r epsilon).                     (4)

When residuals and compression bounds hold throughout an interval, (3)–(4)
hold uniformly there. If `(3)` is larger than r the inequality remains
valid but can be uninformative; candidate precision does not grant theorem
authority. No separation among eigenvalues of `T`, or inside `P`, is used.

## 3. Native rank-two pilot with a forced crossing

Retain exactly Theory324's two scalar squares on `(0,1)`:

    A_s(a)=-d^2/dt^2+2/t^2+a t^2,
    Dom A_s={v in H1: v(0)=0, v'+v/t in H1_0(0,1)},
    A_o(a)=-d^2/dt^2+a t^2,
    Dom A_o=H2 intersect H1_0(0,1).

The regular endpoint condition for the first is `v'(1)+v(1)=0`, but its
factor-domain condition at the singular endpoint is not replaced by this
formal Robin shorthand. Set

    H(a,b)=(A_s(a)+bI) direct-sum (A_o(a)-bI),
    X=diag(t^2,t^2),       Y=diag(I,-I).                       (5)

These are bounded perturbations of one unchanged direct-sum domain. The
positive-contraction theorem applies to variation in `a`, **not** directly
to `b`, since `Y` is not positive. The latter has an explicit solution:
each scalar spectrum is shifted rigidly and its eigenvectors unchanged.

Let `mu_s1,mu_o1` be the true scalar ground eigenvalues. Suppose rational
trial certificates give upper means at most `M` on an a-window and choose
`|b|<=B<9` with

    U=M+B < g=36-B,       gamma=36-M-2B>0.                   (6)

The inherited actual-domain min-max bounds give `mu_j1>9` and
`mu_j2>36` for both sectors throughout the positive a-window. The two
ground states of (5) are therefore positive, bounded below by `9-B`,
and at most `U`; both sectors' second eigenvalues are greater than `g`.
This proves the cluster is **exactly** the bottom two states rather than
assuming a count from finite Ritz roots. No crossing with an excited state
can occur in the certified box.

Inside the cluster there is a genuine crossing at the exact parameter

    b_star(a)=(mu_o1(a)-mu_s1(a))/2.                            (7)

Its eigenvalue difference is `2(b-b_star)` and changes sign. Ground
intervals `[L_s,U_s]`, `[L_o,U_o]` give the rational location interval
`[(L_o-U_s)/2,(U_o-L_s)/2]`. For the plus-branch default fixture, the
whole enclosure lies strictly in `(-4,-3)`, hence inside `[-4,4]`, and
the uniform outer gap in (6) is greater than 5. No exact algebraic value
for the true scalar eigenvalues is invented. The projection is
`P_s(a) direct-sum P_o(a)`, independent of b but nontrivially dependent
on a. The cluster response is thus meaningful through the crossing, while
ordered individual eigenvalue labels exchange there. This is an explicit
block-preserving crossing client, not a claim about generic avoided
crossings or an off-diagonal coupling construction.

For each scalar block the port obtains an actual-domain polynomial trial
from the bounded Theory324 inverse-iteration witness list. Normalizing
the two trials in their orthogonal summands yields W. Its compression is
diagonal with entries `mean_s(a)+b,mean_o(a)-b`, and

    ||R||_HS^2=variance_s(a)+variance_o(a).

The variances are convex quadratic polynomials, so their separate endpoint
maxima bound this residual over the whole a-window. Their means are
increasing affine functions, so the upper endpoint proves (6). All these
values are computed by rational polynomial integration. Symbolic
normalization uses norm ratios, not floating-point square roots. Equations
(3)–(4) give a genuine two-vector cluster response enclosure. At the base
quadratic-field a enclosure it is intersected with the inherited separate
scalar response intervals, a clearly labeled refinement available because
each block's ground state remains simple even at the **cross-block**
crossing. This stronger interval is not labeled uniform over the enlarged
a-window; the block-residual interval is uniform there.

The actual center is `a=s*c^2*ell^4`,
`s=(29 +/- sqrt(233))/2`. The physical operator is `ell^-2 H`.
All cluster sums, Taylor bounds, and projector Hilbert-Schmidt bounds in
the port are **before** coefficient-fibre multiplicity. Physical sums
and Taylor remainders divide by `ell^2`; differentiation with respect to
`kappa=s*c^2` at fixed ell multiplies the unit a-response by `ell^2`.
The b-response of the cluster sum is exactly zero, not an application of
positive-contraction concavity to `Y`.

## 4. Shifted heat traces with a certified infinite remainder

For each fixed accepted b and each sector use its inherited physical
eigenvalue enclosure and add respectively `b/ell^2` or `-b/ell^2`.
These intervals remain positive by (6). If a scalar shift is z, then

    sum_(n>N) exp(-h*(mu_n+z)/ell^2)
      <= exp(-h*(9(N+1)^2+z)/ell^2)
          / (1-exp(-9h(2N+3)/ell^2)).                         (8)

Indeed `mu_n>9n^2`, and for `n=N+1+k` one has
`n^2 >= (N+1)^2+(2N+3)k`. The same geometric proof as the inherited
unshifted receiver applies with the shifted numerator. Exact outward
exponential intervals are used, and a rounded denominator not strictly
positive is rejected. The a-derivative tail is bounded by `h/ell^2`
times (8), since each unshifted scalar derivative lies in `[0,1]` and b
is fixed. No finite heat truncation is identified with the full trace.

Tensoring (5) with `F=pM_N(C)` multiplies heat traces by
`m=rank(p)*N`, not by the normalized coefficient trace `rank(p)/N`.
The output reports this **block-square** heat trace. Only when `b=0`
does the original selected-pair Dirac square trace reappear as
`m+2m Tr(exp(-h ell^-2 H(a,0)))`, including its zero mass and both
Dirac signs. At nonzero b, (5) is an explicit new bounded-perturbation
square receiver; no first-order RDIC realization or new singular
selfadjoint extension is asserted.

## 5. Executable boundary, hostiles, and evidence

`apoly/theory325_rdic.py` exports `fixture()` and strict `analysis(spec)`.
The new literal request adds `shift` and positive `shift_radius` to the
inherited fields. Every external numeral is a canonical rational string.
Inherited bounds remain trial dimension 1..4, inverse steps 0..4,
precision 8..24 bits and heat prefix 1..32. The entire a-radius window
must be positive, the original native arrows/branch/domain/metric/measure
and projection are revalidated, and (6) is an additional strict gate.
No user-supplied gap certificate, metric substitution or spectrum list is
accepted. A crossing enclosure outside the requested shift window is
reported as such; it does not falsely invalidate a still-isolated cluster.

The eight focused tests independently reconstruct the actual polynomial
endpoint conditions, means and residuals, verify the exact crossing
enclosure and unit conversions, test a finite model with a degenerate
rank-two cluster and nonzero exterior coupling, preserve heat multiplicity,
and reject missing outer isolation, inadmissible shift, wrong domain,
noncanonical numerals, changed metric and over-budget requests. The finite
model's `A0=diag(1,1,5)`,
`X=(e1+e3)(e1+e3)^*/2` gives `S''(0)=-1/8` without an internal gap.
It is a hostile/control calculation, not a replacement for the actual-domain
proof. No old test suite was replayed merely for trust.

Validation recipe (avoids importing the unrelated symbolic package root):

    PYTHONPATH=apoly python apoly/test_theory325_rdic.py -v
    PYTHONPATH=apoly python apoly/theory325_rdic.py

The certificate's zero and shifted examples belong to **one** mathematical
family, not independent training/evidence samples. The learned proposal
lane receives no automatic promotion or training authority from them.

Lie and condensed-perfectoid broad gates are unchanged. No named lattice
action, incidence map, building globalization, measurable boundary, solid
coefficient transport or specified perfectoid descent is constructed.
Theory271's scoped all-solid exchange remains intact. The next genuinely
new spectral receiver would add a native off-diagonal bounded coupling or
an interior cluster with separately signed exterior terms; neither is
smuggled into this bottom, block-preserving pilot.
