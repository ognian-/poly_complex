# Theory323 — parameter control and heat bounds on actual spectral receivers

Baseline `5fb4ad11d03a58980123717a485b7cb2e1de5e44`. The blind packet
`theory323-blind-analysis.md` was frozen before this work. This is a written
receiver-local proof with exact finite arithmetic companions, not kernel-checked
analysis. `automatic_promotions = 0`.

## 1. Fixed operators, fixed meaning of trace

Inherit precisely the two receivers of `theory322-rdic.md`: the power-one
maximal right-cut nonharmonic reducing pair and the free-outer harmonic
transmission block. No new selfadjoint extension is selected. For a branch
`s=(29 +/- sqrt(233))/2`, positive amplitude `c` and length `ell`, put
`kappa=s*c^2`. The nonharmonic scalar squares are

    T_s = L*L + kappa*x^2, L u=u'+u/x,
    Dom T_s={u in H1, u(0)=0; L u in H1_0(0,ell)},
    T_o = -u''+kappa*x^2, Dom T_o=H2 intersect H1_0(0,ell).

The singular regular-end condition is `u'(ell)+u(ell)/ell=0`. At the singular
end the factor domain remains authoritative; no extra residue is imposed.
Write `lambda_(j,n)(kappa,ell)` for the increasing positive eigenvalues,
`j=s,o`, `n>=1`. Each scalar list is simple; collisions between lists add
multiplicities. Theory322 proves the complete selected-pair Dirac spectrum is
`{0} union +/-sqrt(lambda_s,n) union +/-sqrt(lambda_o,n)`.

The coefficient fibre is the fixed standard Hilbert space `F=p M_N(C)`,
`m=rank(p)*N`. All heat traces below are ordinary complex-Hilbert traces on
the full indicated Dirac block tensored with `F`. The normalized coefficient
trace `rank(p)/N` is not its eigenvalue multiplicity. The singular block has
one scalar zero class; the harmonic block also has one. These classes must
not disappear from a total heat trace.

## 2. All-eigenvalue simultaneous perturbation

The unitary `U_ell u(t)=sqrt(ell)*u(ell*t)` takes the actual scalar domains
to fixed domains on `(0,1)`, including `v'(1)+v(1)=0` for the singular square.
Direct differentiation gives

    U_ell T_j(kappa,ell) U_ell^-1
      =ell^-2 (T_j(0,1)+a*t^2),       a=kappa*ell^4.                 (1)

The potential is a bounded selfadjoint multiplication operator. Its addition
does not change either operator domain or form domain. For real `a1,a0>=0`,
min--max on that common domain gives, with `delta=a1-a0`,

    min(0,delta) <= mu_j,n(a1)-mu_j,n(a0) <= max(0,delta).          (2)

If `delta!=0`, both inequalities are strict. For positive delta use the
finite-dimensional spans of the first n eigenfunctions at the two endpoints:
on each such unit sphere `integral t^2 |v|^2` has a minimum strictly greater
than zero and a maximum strictly less than one. Applying min--max in the two
directions gives strictness. Reverse the parameters for negative delta.
There is no uniform-in-n positive strictness margin claimed.

Consequently the actual simultaneous endpoint/coefficient comparison is

    r*lambda_j,n(kappa0,ell0)+min(0,d)
      <=lambda_j,n(kappa1,ell1)
      <=r*lambda_j,n(kappa0,ell0)+max(0,d),                         (3)
    r=(ell0/ell1)^2,  d=(kappa1*ell1^4-kappa0*ell0^4)/ell1^2.

It holds for every n and both actual squares, strictly when d is nonzero.
In particular at a fixed length the Lipschitz constant in kappa is `ell^2`.
For `ell1=b*ell0`, `c1=c0/b^2`, d vanishes and the complete nonzero Dirac
frequencies scale exactly by `1/b`; zero multiplicities remain unchanged.

For completeness, differentiability is not assumed from a finite companion.
The locally convergent Frobenius series in Theory322 depends analytically on
`(a,lambda)` by its recurrence and uniform majorants. Its secular zeros are
simple by the actual-domain Green identity, hence the implicit-function
theorem supplies local differentiable eigenvalues/eigenfunctions. After
normalization and differentiation of the eigenvalue equation, selfadjointness
on the common domain cancels the eigenfunction derivative and yields

    d mu_j,n/da=integral_0^1 t^2 |v_j,n|^2,                 0<...<1,
    partial_kappa lambda_j,n=integral_0^ell x^2 |u_j,n|^2,  0<...<ell^2,
    partial_c lambda_j,n=2*s*c*partial_kappa lambda_j,n,
    partial_ell lambda_j,n=-2*lambda_j,n/ell
                           +4*kappa*ell*d mu_j,n/da.              (4)

The last formula differentiates length at fixed kappa. Its two terms have
opposite signs; this argument does not assert a sign for the singular length
derivative. Formula (3), not a guessed monotonicity, controls that change.

## 3. Complete heat bounds, with the zero class retained

Let `Q(z)=sum_(n>=1) exp(-pi^2*n^2*z)` for `z>0`. The inherited eigenvalue
calibration and (2) give

    (n*pi/ell)^2 < lambda_j,n(kappa,ell)
                      < (n*pi/ell)^2+kappa*ell^2.

Thus the full selected-pair Dirac-square heat trace exists for every h>0 and

    H_sing(h)=m+2*m*sum_n(exp(-h*lambda_s,n)+exp(-h*lambda_o,n)),
    m+4*m*exp(-h*kappa*ell^2)*Q(h/ell^2)
       < H_sing(h) < m+4*m*Q(h/ell^2).                            (5)

These strict inequalities are for positive c. They become equalities at the
uncoupled calibration kappa=0, which is not the literal input receiver.
If `R=H_sing-m`, (3) yields the endpoint/parameter heat comparison

    exp(-h*max(0,d))*R0(r*h) <= R1(h)
                         <= exp(-h*min(0,d))*R0(r*h).             (6)

This includes negative d; replacing the upper multiplier by one in that case
would be incorrect. The bounds are strict when d is nonzero. At fixed ell,
differentiation of the summable series is justified on compact positive
h-intervals by `0<partial_kappa lambda<ell^2` and the Gaussian envelope:

    -h*ell^2 < partial_kappa log R(h) < 0.                        (7)

The elementary monotone-integral comparison

    max(0,1/(2*sqrt(pi*z))-1) <= Q(z) <= 1/(2*sqrt(pi*z))          (8)

provides non-series envelopes if wanted; positivity of Q gives a sharper
lower bound than zero. No truncated exponential or secular roots are used.

## 4. Rational ground-state intervals from actual-domain trial vectors

On the unit interval use the explicit vectors

    w_s(t)=t^2-(3/5)*t^4,
    w_o(t)=t-2*t^3+t^4.

The first satisfies the singular factor domain, including
`w_s'(1)+w_s(1)=0`; the second lies in `H2 intersect H1_0`. Neither is merely
a formal solution at the singular endpoint. For
`A_j(a)=T_j(0,1)+a*t^2`, polynomial integration gives the Rayleigh mean M
and variance V of the normalized trial vector:

    M_s(a)=10+(61/99)*a,
    V_s(a)=5+(100/99)*a+(6836/127413)*a^2,
    M_o(a)=306/31+(193/682)*a,
    V_o(a)=108/961+(276/10571)*a+(208675/6046612)*a^2.              (9)

All arithmetic in (9) is rational. The second eigenvalue of either A_j(a)
is at least `4*pi^2>36` for a>=0, using only `pi>3`. Whenever `M_j(a)<36`,
the Temple bound follows without a numerical spectral oracle:

    M_j(a)-V_j(a)/(36-M_j(a)) <= mu_j,1(a) <= M_j(a).             (10)

Here is the short spectral proof. For a normalized trial w with mean M,
variance V, and first eigenvalue lambda1, the spectral expansion gives
the spectral quadratic form `integral (t-lambda1)*(t-36) d<w,E_t w>`
is nonnegative: its first term vanishes and each remaining
term is nonnegative. Expanding gives
`V+(M-lambda1)*(M-36)>=0`, hence (10). Rayleigh supplies the upper bound.
The argument is valid for the actual unbounded operator because these trial
polynomials are in its operator domain and have finite `||Aw||`.

For a branch-dependent irrational a, the checker encloses sqrt(233) between
`floor(2^b sqrt(233))/2^b` and that number plus `2^-b`, using integer square
root and checking both squared inequalities. It thereby obtains rational
`0<a_lo<a<a_hi`. Monotonicity, (9), (10), and `mu_j,1>pi^2>9` certify

    ell^-2*max(9,M_j(a_lo)-V_j(a_lo)/(36-M_j(a_lo)))
      <=lambda_j,1(kappa,ell)<=ell^-2*M_j(a_hi).                  (11)

Both Temple gates are checked literally. If either fails, this bounded
executable receiver rejects the request; the general written theorems (1)--(8)
do not fail. The two intervals also bound the squared positive gap of the
selected Dirac pair: take the smaller lower endpoint and the smaller upper
endpoint. This finite exact certificate is independent of truncated secular
root finding. The standard fixture's lower squared-gap endpoint is strictly
greater than 15, so it improves the coarse `pi^2>9` rational control.

## 5. Unequal transmission with independent length and rho changes

Let `a,b,rho>0` be the left/right lengths and value-transmission factor. Keep
the inherited primal domain `u_+(0)=rho*u_-(0)`, free outer values, and the
adjoint annihilator `v_-(0)=rho*v_+(0)` with zero outer values. The positive
squares `lambda_n=k_n^2`, n>=1, are simple. The zero scalar eigenvalue is
handled separately. Use t in `(-1,0)` and `(0,1)` and write

    u_-(a*t)=v_-(t),   u_+(b*t)=rho*v_+(t),
    v_-(0)=v_+(0).

This is an invertible coordinate/variable substitution, not a declaration
that the physical metric is rho-weighted. On the common space `H1(-1,1)`,
the physical Rayleigh quotient is q(v)/M(v), where

    q=(1/a)*E_-+(rho^2/b)*E_+,
    M=a*N_-+rho^2*b*N_+,
    E_+/-=integral_+/- |v'|^2,  N_+/-=integral_+/- |v|^2.          (12)

For two parameter triples let

    e_- =a0/a1,       e_+=(rho1/rho0)^2*b0/b1,
    n_- =a1/a0,       n_+=(rho1/rho0)^2*b1/b0,
    A=min(e_-,e_+)/max(n_-,n_+),
    B=max(e_-,e_+)/min(n_-,n_+).

Termwise comparison in (12) followed by min--max, including the zero
eigenvalue at index zero, proves the complete all-n bound

    A*lambda_n(a0,b0,rho0) <=lambda_n(a1,b1,rho1)
                                <=B*lambda_n(a0,b0,rho0).        (13)

If both lengths scale by d and rho is fixed, A=B=d^-2 exactly. If only rho
changes by factor r, A=min(r^2,r^-2), B=max(r^2,r^-2). In particular the
rho=1 comparison, whose interval length is a+b, gives with
`C=min(rho^2,rho^-2)`

    C*(n*pi/(a+b))^2 <=lambda_n<=C^-1*(n*pi/(a+b))^2.             (14)

Differentiability follows from the simple secular roots as above. Differentiate
the generalized eigenvalue equation on the fixed form domain (12). With M
the actual norm of v, cancellation of derivatives of v gives

    partial_a lambda =(-E_-/a^2-lambda*N_-)/M <0,
    partial_b lambda =(-rho^2*E_+/b^2-lambda*rho^2*N_+)/M <0,
    partial_log(rho) lambda
       =2*(rho^2*E_+/b-lambda*rho^2*b*N_+)/M,
    |partial_log(rho) log(lambda)| <=2.                          (15)

Strict endpoint signs follow because a nonzero positive-eigenvalue solution
cannot vanish identically on either interval; transmission and ODE uniqueness
would then force it to vanish on both. Unlike the endpoint derivatives, the
rho derivative has no universal sign. Indeed the known 1:2-length family has
branches `((n*pi+theta)/a)^2` increasing with rho and
`((n*pi-theta)/a)^2` decreasing, while `(n*pi/a)^2` is constant. Thus even a
strictly increasing first gap does not make every eigenvalue increase.

The complete harmonic Dirac-square heat trace is

    H_tr(h)=m+2*m*sum_(n>=1) exp(-h*lambda_n),
    m+2*m*Q(h/(C*(a+b)^2)) <=H_tr(h)
                          <=m+2*m*Q(h*C/(a+b)^2).               (16)

Writing R=H_tr-m, (13) also gives
`R0(B*h)<=R1(h)<=R0(A*h)`. Independent enlargement of either interval
strictly increases R at every positive h, by (15) and termwise positivity.
All traces converge by (14); zero multiplicity is invariant under these
positive-parameter changes.

## 6. Exact receiver, hostiles and remaining debt

`apoly/theory323_rdic.py` accepts literal finite coefficient projections and
the inherited arrows, sign, fixed metric and Lebesgue measure. It validates
both parameter endpoints through the inherited native receiver, computes
exact scale/error and Rayleigh-form constants, and certifies (11) by rational
polynomial integration and integer square-root bounds. It accepts only its
named fields and bounded precision; it does not numerically approximate the
infinite heat trace. `tests/test_theory323_rdic.py` independently checks trial
polynomial integrals, coordinate scaling, interval enclosures, parameter ratios,
zero multiplicities and rejection of malformed or overclaiming packets.

The inherited harmonic exact-companion restriction on reduced rational lengths
(`m+n<=64`) remains an implementation guard, not a restriction of (12)--(16).
The singular Temple mean gate and precision range `4..32` similarly bound only
the executable companion, not the general perturbation or heat theorems.

Lie and condensed-perfectoid remain compact no-change clients: these outputs
are controlled spectra and heat bounds on the same specified Hilbert receivers.
They supply neither lattice actions/panel coherences nor solid tensor/limit or
perfectoid descent data. Infinite coefficient fibres, two-sided singular
extensions, general powers/weights, absolute heat traces of the unrestricted
RDIC complex and universal rigidity claims remain excluded. No external source
result or corpus theorem is transferred. All infinite-dimensional authority
rests on the displayed written arguments and the pinned Theory322 domains.
