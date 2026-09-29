# Theory324 — actual-domain trial spaces, response bounds and heat remainders

Baseline `2788d9a7daa350fe35cee007c260806c3a6a4238`. The paired blind packet
`theory324-blind-analysis.md` was frozen before this work. This is a written
receiver-local analysis proof with exact rational certificates, not a
kernel-checked analytic proof. `automatic_promotions = 0`.

## 1. The operator and trace are not changed

Keep precisely Theory322–323's maximal right-cut, power-one nonharmonic
reducing pair. For a chosen branch `s=(29 +/- sqrt(233))/2`, amplitude `c>0`
and length `ell>0`, put `kappa=s*c^2` and `a=kappa*ell^4`. Unitary rescaling
to `(0,1)` identifies its two positive scalar squares with

    ell^-2 A_j(a),  A_j(a)=A_j(0)+a X,  Xv=t^2 v,
    A_s(0)v=-v''+2v/t^2,
    Dom A_s={v in H1, v(0)=0; v'+v/t in H1_0(0,1)},
    A_o(0)v=-v'',  Dom A_o=H2 intersect H1_0(0,1).               (1)

At the regular endpoint the first domain says `v'(1)+v(1)=0`; at the
singular endpoint the displayed factor domain remains authoritative. There
is no extra singular residue condition or chosen two-sided extension.
Theory322 proves positivity, simple scalar eigenvalues, compact resolvent,
and a complete selected-pair Dirac spectrum. Write the scalar eigenvalues
of `A_j(a)` as `mu_(j,n)(a)`, `n>=1`. Its calibration and min--max give

    (n*pi)^2 < mu_(j,n)(a) < (n*pi)^2+a,       a>0.              (2)

In particular `mu_2>36`, using `pi>3`. The weak versions suffice below.
The complete selected-pair Dirac has one scalar zero class and both signs
of the square roots of the two scalar lists. Tensoring with the fixed
standard complex Hilbert fibre `F=p M_N(C)` multiplies every scalar
multiplicity by `m=rank(p)*N`. Its normalized coefficient trace
`rank(p)/N` is a different quantity, never the spatial multiplicity.

## 2. Finite domain-valid spaces and exact certificates

For the singular square use the nested polynomial basis

    b_i=t^(2i)-(2i+1)/(2i+3)*t^(2i+2),  i=1,...,d.              (3)

It vanishes to second order, and `b_i'(1)+b_i(1)=0`. Also
`b_i'+b_i/t` is a polynomial vanishing at zero and one, so (3) really
lies in the factor domain (1), not merely the formal Robin expression.
For the regular square retain the old trial
`b_1=t-2t^3+t^4`, then use `b_i=t^i-t^(i+1)`, `i=2,...,d`.
These satisfy both Dirichlet conditions. The distinct lowest nonzero
powers prove independence in each basis.

For any such basis define, by actual polynomial integration,

    G_uv=<b_u,b_v>, K_uv(a)=<b_u,A_j(a)b_v>.

Both matrices are real symmetric and positive definite. Every strict
rational matrix inequality

    U G_n-K_n(a_hi) > 0                                        (4)

on a prefix of dimension n proves `mu_(j,n)(a)<U` for every
`0<a<=a_hi`: its whole n-dimensional Rayleigh quotient is below U, so
the actual min--max theorem applies. These are upper bounds on the
infinite operator's eigenvalues. Neither finite Ritz eigenvalues nor
roots of truncated secular series are identified with its actual spectrum.

The exact companion tests (4) by rational LDL pivots, finds a rational
strict upper bracket and bisects it. A zero pivot is rejected as not
positive definite. It also applies bounded rational inverse iteration to
`K(a_mid)^-1 G` starting from the old trial, rounding the coefficients to
dyadic rationals after each step. Rounding changes only the trial vector:
all its endpoint conditions are exact, and its resulting mean/residual is
recomputed exactly. Iteration convergence is not an authority assumption.
The old trial is retained among the witnesses, so its earlier ground-state
certificate is not lost if an iterate is unhelpful.

For a nonzero retained trial w let

    M(a)=<w,A(a)w>/||w||^2=M0+a P,
    V(a)=||A(a)w||^2/||w||^2-M(a)^2,
    P=<w,Xw>/||w||^2,                       0<P<1.              (5)

These are rational affine/quadratic polynomials at rational a. The
quadratic coefficient of V is the variance of X, hence is nonnegative.
The exact arithmetic certifies a rational enclosure `a_lo<a<a_hi` of the
actual quadratic-field potential. If `M(a_lo)<g=36`, Temple's argument
already proved in Theory323 gives

    mu_1(a) >= mu_1(a_lo)
              >= M(a_lo)-V(a_lo)/(g-M(a_lo)),
    mu_1(a) <= M(a_hi).                                        (6)

Intersect these bounds over retained trials and with `mu_1>9`. The
monotonicity used in the first inequality is the actual bounded-potential
min--max result. It is not an assumption about approximate Ritz roots.

## 3. Residual-certified response, with an explicit quadratic remainder

The following theorem is not restricted to polynomials. Let A(a)=A0+aX
be a selfadjoint compact-resolvent common-domain family, `0<=X<=I`, with
simple ground state and `lambda_2(a)>=g` in the parameter interval. For
a unit vector w in the operator domain, let M,V be its mean and variance.
If `M<g`, the spectral expansion gives

    eta := ||(1-P_ground)w||^2 <= V/(g-M)^2.                    (7)

Indeed every excited eigenvalue is at distance at least `g-M` from M.
After a phase choice write `w=sqrt(1-eta)*phi+sqrt(eta)*psi`, with
`psi` orthogonal to the normalized ground state phi. The two rank-one
orthogonal projections onto w and phi differ on their two-dimensional
span by a matrix with eigenvalues `+sqrt(eta),-sqrt(eta)`. Therefore,
using `||X||<=1`,

    |<phi,Xphi>-<w,Xw>| <= 2 sqrt(eta).                         (8)

This deliberately uses a safe bound; sharper positive-contraction bounds
are not needed. For the actual unknown `a in [a_lo,a_hi]`, convexity of V
and monotonicity of M give the fully rational uniform numerator/gap bound

    eta_bar=max(V(a_lo),V(a_hi))/(g-M(a_hi))^2,
    lambda_1'(a) in [max(0,P-2 sqrt(eta_bar)),
                    min(1,P+2 sqrt(eta_bar))].                 (9)

The derivative identity is the actual-domain Hellmann–Feynman identity
proved in Theory323. A rational upper square-root enclosure makes (9) a
finite exact certificate. In (1), the physical squared eigenvalue is
`lambda_1(kappa,ell)=ell^-2 mu_1(kappa*ell^4)`, so
`partial_kappa lambda_1=ell^2 mu_1'(a)` at fixed ell. The API returns both
units; it does not silently identify differentiation in a and in kappa.

There is also a controlled nonlinear response. Suppose `a_lo-r>0` and
some trial supplies a common ground upper bound `U<g` throughout
`[a_lo-r,a_hi+r]`. Monotonicity of its mean allows evaluation only at
`a_hi+r`. Ground-state analyticity follows from the simple secular roots
on the fixed actual domains, as in Theory323. Differentiating its normalized
eigenvalue equation and projecting off the ground state yields

    lambda_1''(a)
      =-2 <(X-lambda_1')phi,
             (A(a)-lambda_1)^-1_perp (X-lambda_1')phi>.         (10)

The reduced inverse is positive and has norm at most `1/(g-U)`.
For `0<=X<=I`, its variance is at most `P-P^2<=1/4`. Thus

    -1/(2(g-U)) <= lambda_1''(a) <= 0.

Integrating the second derivative proves, for every real `|delta|<=r`
about the actual center a,

    -delta^2/(4(g-U))
       <= lambda_1(a+delta)-lambda_1(a)-delta*lambda_1'(a) <=0. (11)

Here (11) uses unit-interval eigenvalues. In physical eigenvalues its
remainder is multiplied by `ell^-2`. The perturbation is in the actual
positive scalar potential; it corresponds to a positive amplitude but
does not assert the changed amplitude must remain rational. The executable
certificate gives r, U and the exact quadratic coefficient. Failure of
the separation gate declines this certificate, not the original operator.

## 4. Finite heat intervals with an infinite remainder certificate

Fix `h>0`. The scalar physical heat trace is

    S_j(h)=sum_(n>=1) exp(-h*mu_(j,n)(a)/ell^2).

For a requested prefix N, use (6) for its ground interval, (4) for available
higher upper bounds, and (2), `3<pi<4`, for the remaining rational bounds

    9n^2 <= mu_(j,n)(a) <= 16n^2+a_hi.                         (12)

For each interval `[L_n,U_n]`, certified exponential intervals give
`exp(-h U_n/ell^2) <= exp(-h mu_n/ell^2) <= exp(-h L_n/ell^2)`.
The entire omitted scalar tail has the bound

    0 <= sum_(n>N) exp(-h*mu_n/ell^2)
      <= exp(-q*(N+1)^2)/(1-exp(-q*(2N+3))), q=9h/ell^2.        (13)

For `n=N+1+k`, `n^2 >= (N+1)^2+(2N+3)k`; summing the resulting
geometric series proves (13), with no unverified truncation remainder.
Replacing numerator and ratio by certified rational upper bounds preserves
the inequality provided the upper ratio is strictly below one. The
companion checks that denominator literally.

The exponential checker uses the alternating series at a rational
`0<=y<=1`, even and odd truncations, outward dyadic rounding, and repeated
squaring. For exponent `x>=bits`, it may use `[0,2^-bits]` since `e>2`.
This is an explicit rounding floor, not a claim that a positive exponential
is zero. Consequently increasing N alone at fixed precision need not drive
the *reported* tail certificate to zero; the analytic tail (13) does go to
zero, and precision is a separate bounded control.

The complete selected-pair heat trace is enclosed by

    H(h)=m+2m*(S_s(h)+S_o(h)).                                 (14)

Its `m` zero contribution is retained. Coincidences between the two scalar
lists add multiplicities, and no unrestricted RDIC heat trace is inferred.

There is a certified heat-response remainder too. Every scalar eigenvalue
has `0<mu_n'(a)<1`; on compact positive heat intervals, (12) dominates
the derivative series. Thus

    partial_a S_j(h)=-(h/ell^2)*sum_n mu_n'(a)
                                      *exp(-h*mu_n(a)/ell^2).  (15)

Use (9) on the ground term and `[0,1]` on the other derivatives. The omitted
derivative tail has absolute value at most `(h/ell^2)` times (13).
Summing the signs correctly in (15), then multiplying by `2m`, gives the
API's ordinary Dirac heat-response interval and its omitted-tail bound.

## 5. Strict executable scope and observed improvement

`apoly/theory324_rdic.py` exposes the closed literal `analysis(spec)` API.
It revalidates the supplied arrows, sign, nonzero rational orthogonal
projection, branch, weight, actual right-cut boundary, fixed metric and
Lebesgue measure through the inherited native receiver. All external
numerals are canonical bounded rational strings. Executable bounds are:

    trial dimension 1..4; inverse steps 0..4;
    precision bits 8..24; heat prefix 1..32.

The amplitude, length, heat time and response radius are positive. Additional
mathematical acceptance gates are the positive full radius interval, an
actual Temple/isolation witness, uniform radius separation below 36, and a
strictly positive rounded tail denominator. These bounds restrict this
finite companion, not the general trial-space or response theorem.

For the plus branch at `c=ell=1`, the default dimension-four certificate
improves the old squared selected-pair gap interval from approximately
`[15.24849,16.13418]` to `[15.58675,15.61256]`; the authoritative output is
the exact rational interval, not those display decimals. With `h=1/3` and
the fixture `m=2`, the full heat trace is enclosed in approximately
`[2.02459,2.02546]`, including its zero mass. Ground response intervals
for both scalar squares are strictly inside `[0,1]`. Both branches are
retained as one mathematical family, not independent evidence by duplication.
No universal strict improvement is asserted for every finite iteration.

Tests reconstruct integrals independently, verify all Ritz majorants by
Sylvester determinants rather than the production LDL routine, compare
exponential bounds against a distinct long rational series, check dilation
and trace normalization, and reject domain/field/overclaim/rounding hostiles.
The original Theory323 one-vector intervals reappear exactly in dimension
one. No floating-point eigenvalue roots or numerical quadrature are used.

## 6. Authority and client receipt

Lie and condensed-perfectoid receive compact **no-change** receipts. A
better actual-domain spectral or heat-response certificate still supplies
no named lattice action, panel/globalization comparison, solid tensor/limit
adapter, specified perfectoid tower/site or effective descent. The earlier
scoped solid exchange is not affected. Harmonic transmission, all-rank
coefficient fibres, other powers/weights, and additional singular extensions
are not added to this receiver. There is no corpus theorem transfer in this
lane. The analytic authority is the displayed proof and inherited actual
domains; the code checks finite witnesses and rejects invalid requests.
