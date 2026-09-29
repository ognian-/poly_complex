# Theory319 — logarithmic totalization, zero strata, and moment separators

Conditioned construction after the strict blind packet
`theory319-blind-rdic.md` was frozen. Baseline
`1d72a693f0d4f70f5b0ef6819bb10860c16190ac`. All statements concern the
named receiver below. Automatic promotions = 0. The finite service checks
rational identities and literal guards; the analytic assertions have the
written proofs here, not numerical or formal-kernel authority.

## 1. The actual vertical complex and its zero stratum

Retain Theory318's matrices J,S, contraction K, and projections P0,P1:

    J=[[-1,1,-1],[-1,-3,3],[2,0,0],[-1,1,-1]],
    S=[[-1,0,0,1]],  P0=vv*/2, v=(0,1,1),
    P1=hh*/38, h=(3,2,4,3),  Q0=I-P0,
    KJ=Q0, JK+S*S/2=I-P1, SJ=0.

Here star is conjugate transpose. All coordinate matrices are rational real.
Let A=L-infinity((0,t),M_n(C)), E=pA, where p is an actual nonzero
orthogonal projection of rank k. Write tau=k/n and use the unrenormalized
trace integral of Tr_n/n. Fix 0<t<=1, 0<=b<=t, c>0, and put L=t-b.
The weight vanishes on Z=(0,b) and, with x=u-b, has one of two supplied
forms on U=(b,t):

    power: w=c*x^a, a>=0;
    flat:  w=c*exp(-1/x^a), a>0.

The value at the single point b is irrelevant to measurable modules. These
are bounded central weights. Define the genuine bounded right-module
cochain maps `d0=wJ:E^3->E^4`, `d1=S:E^4->E`. Their square is zero.
This is not a nonlinear matrix-valued marked-ruler polynomial lift.

On U the L2 closure of im(d0) is im(J). Indeed cut off any y in that
coordinate range to `{w>=1/N}`, and apply K/w to the cutoff; the resulting
primitive is in L2 and its image tends to y by dominated convergence. On Z
the image is zero. Therefore the harmonic projections in degrees 0,1,2 are

    on U: (P0,P1,0),
    on Z: (I3,P1+JK,0) = (I3,I4-S*S/2,0).

Consequently the *vertical* reduced cohomology trace dimensions are

    (tau*(t+2b), tau*(t+2b), 0),

and the image-support trace dimension is 2*tau*L. These are module trace
dimensions, not spatial or cochain degrees. A null set of zeros makes no
change; a positive-measure zero set adds two coordinate directions per
degree on that set. No numerical rank cutoff enters the proof.

## 2. Actual primitives, closed range, and a surviving native residual

Let z=Je1=(-1,-1,2,-1), so ||z||²=7. The supported closed cycle
`y=1_U*z tensor p` is reduced-zero. Its unique pointwise minimal primitive is

    xmin=1_U*e1 tensor p/w,
    ||xmin||²=tau*integral_0^L 1/w(x)^2 dx.

Every other primitive adds a pointwise orthogonal kernel section, so it
cannot cancel divergence. If L>0, the power family gives an L2 primitive
exactly when a<1/2, with squared norm
`tau*L^(1-2a)/(c²*(1-2a))`. A bounded primitive exists exactly when a=0.
For the flat family no L2 primitive exists: for sufficiently small x,
`exp(2/x^a)>=x^-2`, since `x^-a/log(1/x)` tends to infinity. Its reciprocal-
square integral therefore diverges for every a>0.

The unsupported constant cycle `z tensor p` has harmonic part
`1_Z*z tensor p`, of squared norm 7*tau*b. If b>0 it is not even
reduced-zero and has no primitive. This must not be merged with the
supported-cycle missing-primitive phenomenon.

The image is closed exactly when U is empty or the power exponent is zero.
In the nonempty constant case K/c on U is bounded. In every other case
w tends to zero at the U endpoint, so normalized kernel-complement sections
supported in `(b,b+epsilon)` have image norms tending to zero. This
contradicts the bounded-below criterion for a closed injective restriction
to the kernel complement. An explicit missing primitive also exists:
choose on U

    f(x)=w(x)*x^-1/2,    y_f=f(x)*z tensor p.

For power a>0, `f` is L2 because its squared exponent is 2a-1>-1. For
flat weights, exponential decay likewise makes f L2. Its minimal primitive
is `x^-1/2*e1 tensor p`, not L2. Thus all reduced-zero L2 cycles fill
exactly in the closed-image cases. This statement is stronger than the
threshold for the one supported constant test cycle.

The actual inherited second-order residual r=(1,-1,1,1) remains closed and
obstructed: its harmonic part is P1r on U and r on Z, with squared norm

    tau*((32/19)*L+4*b)>0.

Even closed image never makes all closed cycles fill. If U is empty,
the supported test cycle is zero and its primitive question is vacuous;
the service records that case separately.

## 3. Determinant class is a third independent observer

The vertical degree-one Laplacian is
`Delta1=w² JJ*+S*S`. Its positive branches are 2 on the whole interval
and `w² lambda_-`, `w² lambda_+` on U, where
`lambda_++lambda_-=29`, `lambda_+lambda_-=152`. Its kernel trace is
tau*(t+2b). Hence, on the kernel complement,

    logdet'(Delta1)=tau*[t log2+L log152+4 integral_0^L log w(x) dx].

The positive part of the logarithm is bounded, so determinant class is
exactly integrability of the negative part. For nonempty U, the power
family is always determinant class and gives

    tau*[t log2+L log152+4L logc+4a*(L logL-L)].

The flat family is determinant class exactly when a<1, with value

    tau*[t log2+L log152+4L logc-4L^(1-a)/(1-a)].

For a>=1 the reduced log determinant is minus infinity. Thus flat a=1/2
has finite reduced logarithmic determinant but no primitive for the
supported constant cycle; flat a=1 has the same reduced ranks but fails
determinant class. Power a=1 also has no such primitive, but remains
determinant class. No determinant value or trace rank by itself implies
closed range or a uniform filling bound. The full determinant is zero
because there is always a nonzero harmonic kernel.

The positive vertical spectral gap is zero for nonconstant positive weights,
`min(2,c² lambda_-)` in the nonempty constant case, and 2 if U is empty.
When U is empty the reduced log determinant is tau*t*log2; formulas with
L logL or negative powers of L are not evaluated.

## 4. Parallelism: metric obstruction and logarithmic repair

On U consider connections `nabla_q=partial_u+Aq` with fixed coordinate
metrics. Metric compatibility forces Aq skew-Hermitian. If d0 is parallel,

    d0'+A1 d0-d0 A0=0.

Taking the derivative of `tr(d0* d0)` and substituting this equation leaves
only a trace commutator, hence gives zero. But `tr(d0* d0)=29w²`, with
derivative 58ww'. Both nonconstant supplied families have w'>0. No metric-
compatible parallelizing connection exists there. This obstruction is
unchanged by orthogonal coordinate gauges and extends to every fixed
nonzero coefficient projection p.

The canonical nonmetric connection on U is

    A0=alpha Q0, A1=A2=0,
    alpha=w'/w = a/x (power), or a/x^(a+1) (flat).

Then `d0'+A1d0-d0A0=w'*(J-JQ0)=0`, and the d1 equation is zero. On Z
choose all connections zero. For inherited orthogonal gauge fields B_i^q,
use `A_i^q=B_i^q A^q(B_i^q)*-(B_i^q)'(B_i^q)*`; direct substitution
gives the chart transformation law and local parallelism. Connections are
defined on smooth sections and obey Leibniz for smooth coefficients, not
right-A-linearity over arbitrary measurable coefficients.

The modified metric `G0=P0+w²Q0`, G1=I4,G2=I, satisfies
`G0'=A0*G0+G0A0`. It makes the same connection compatible, but when w tends
to zero it is not uniformly equivalent to the fixed metric. Using its L2
completion would change the receiver and must not erase the old obstruction.

If 0<b<t, the vertical rank changes from zero to two at b. No connection
smooth on the entire interval can make this differential parallel:
parallel transport would conjugate d0 at different points by invertible
linear maps and preserve its rank. This holds even without metric
compatibility. For power a=0 the step differential is already nonsmooth;
for flat weights the differential is smooth across b but the rank argument
still applies. The positive and zero strata are not silently glued.

## 5. A genuine total complex and an explicit minimal closed L2 domain

On each open stratum put spatial forms in degree r=0,1, independently of
cochain degree q=0,1,2. Define on smooth forms

    D|_(q,r)=d_cochain+(-1)^q*d_nabla.

The connection has zero curvature on the one-dimensional stratum, the
vertical square is zero, and `d_nabla d_cochain=d_cochain d_nabla` by
parallelism. The two cross terms have opposite signs; hence D²=0.
Omitting the displayed sign does not give this totalization. If b=0 or
b=t this is defined on the entire open interval. Otherwise it is a cut,
stratified totalization, not smooth transport through the rank jump.

There is also an actual closed L2 realization with explicit domain. Use
the inherited fixed Hilbert metric on the finite direct sum of all (q,r)
components and the finite-dimensional coefficient space pM_n(C). Let C be
the compactly supported smooth sections in the union of the open strata,
in every component. C is dense, D(C) is contained in C, and D²=0 on C.
The coefficients of D and its formal adjoint are smooth on each stratum;
integration by parts on compact supports shows that the adjoint has dense
domain containing C. Therefore D on C is closable. Define D_min to be
its graph closure, degree by degree.

This closure still squares to zero in the unbounded-operator sense. For
f in Dom(D_min), choose f_j in C with f_j->f and Df_j->D_min f. Then
g_j=Df_j belongs to C, g_j->D_min f, and Dg_j=0. The definition of graph
closure implies `D_min f` belongs to Dom(D_min) and
`D_min(D_min f)=0`. Thus D_min is a closed Hilbert complex, not merely a
formal differential expression. This proof requires the invariant core;
arbitrary choices of closed extensions need not preserve the square.

The chosen domain is a minimal cut-domain boundary condition. It does not
glue the internal rank-jump point, select all other extensions, or compute
the total cohomology or total spectral gap. In particular the trace-
cohomology and determinant formulas in sections 1–3 refer only to the
bounded, right-A-linear *vertical* complex. The spatial total operator is
not right-A-linear, so those module-dimension formulas cannot be copied
onto it. No selfadjoint total Laplacian or general elliptic solver is claimed.

## 6. Completion and equivariance controls retained from the blind pass

On intervals `(b+L/(N+1),t)`, every supported constant cycle has a compatible
bounded primitive. Such compatible local L2 sections come from global L2
exactly when their norms are uniformly bounded, by monotone convergence.
This gives a concrete completion guard; it is not a solid/perfectoid
comparison or an ordinary/completed tensor identification.

At b=0 the base reflection g(u)=t-u is measure-preserving. Pure pullback
has native defect `(w(u)-w(t-u))*J*f(t-u)`. No coordinate-unitary chain
lift repairs this when w varies, by the same Frobenius invariant. The smooth
nonunitary lift `R0=P0+[w(t-u)/w(u)]Q0`, R1=R2=I has the chain and C2
cocycle identities, but is unbounded on the inherited L2 space. This
separates a smooth action from a continuous/unitary completed action; it
does not supply a lattice action, building map or rigidity theorem.

## 7. Finite receiver and non-claims

`apoly/theory319_rdic.py` exports `fixture()` and `receive_packet()`.
It requires an actual rational nonzero orthogonal projection, literal J,S,
canonical rational parameters with the inherited length/bit bounds, the
named fixed metric/coefficient/handedness, one of the two supplied weights,
and the canonical degreewise logarithmic numerators. It exactly verifies
the two parallel equations, projections and Frobenius invariant. Extra
asserted conclusions, changed arrows, false projections, wrong domains,
noncanonical numerals and connection defects reject. The formula strings
are bound to the returned exact parameter dictionary; no transcendental
value is guessed from a floating-point sample.

The tests independently check the signed mixed term, reflection cocycle,
zero versus small support, all moment thresholds, changing actual
projections, and strict hostile input guards. The certificate keeps the
distinct regimes. None of these computations is a formal analytic proof.
All broad Hodge, categorical Kahler, discrete-Lie and condensed-perfectoid
gates remain open; no new native producer of those required output types
is asserted here.
