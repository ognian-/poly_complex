# Theory427 analytic receiver-local derivations

This advisory packet preserves the eight distinct mathematical families from
Theory426 and all 25 assigned tests. The prospective questions, actual
Theory426 backend queries and proposals precede the new constructors. Six
services are separately callable checked instances. The physical and NPT
programs are research scripts. Nothing here changes the native grammar or
promotes an atlas claim automatically.

## Actual selected half-Gamma normalizer

Keep the literal law with

    L(s)=exp[-alpha integral_0^infinity e^-y log(1+3s/(4y²))dy], alpha>0.

This is the original k=1,r=2,b=3/4 law. Earlier general bounded contour
normalizers remain valid; the following is a different direct positive
adapter, not the auxiliary incomplete-Beta source kernel of Theory426.
For X with this law, DLMF8.4.6 gives Q(1/2,X)=erfc(sqrt X), and
DLMF7.7.1 followed by positive Tonelli gives

    N(s)=E[e^-sX P(1/2,X)]
        =L(s)-(2/pi) integral_0^infinity L(s+1+u²)/(1+u²)du.

For U>0 the omitted integral is positive and at most

    R_U(s)=2 L(s+1+U²)/(pi U).

Indeed L is decreasing and integral_U^infinity (1+u²)^-1 du<=1/U.
The inequality log(1+q/y²)>=log q-2log y gives
L(v)<=exp(-2alpha EulerGamma)(3v/4)^-alpha. Thus R_U(s) is explicitly
O(U^(-2alpha-1)); it converges for every alpha>0. The mathematical
identity has no finite-cutoff restriction. The public implementation
supports rational alpha in[1/8,4], rational s in[1/64,16] and integer
cutoff4..256, and refuses when its enclosure does not certify positivity.

For numerical evaluation set c=sqrt(3s/4). Integration by parts gives

    I(s)=log(3s/4)+2EulerGamma
         +2 integral_0^infinity e^-y y/(y²+3s/4)dy.

The inherited sine/cosine integral identity evaluates this as
2[log c+EulerGamma-cos(c)Ci(c)-sin(c)(Si(c)-pi/2)]. The implementation
uses this holomorphic expression on a guarded right-half-plane
neighborhood of each real integration panel. An alternate E1 expression
was tried and retained as a research file; wide complex balls made its
quadrature estimates unusable at larger u. This was an enclosure failure,
not a mathematical obstruction or negative normalizer result.

The tail is enclosed in[0,R_U], with its sign retained before dividing by
the positive normalizer. P(1/2,x)>=P(1,x) supplies the independent lower
bounds N(0)>=1-L(1)>0 and N(s)>=L(s)-L(s+1)>0. At alpha5/2,U32 the
actual normalizer is enclosed by0.9935886750±5.03e-11. An independently
executed inherited414 contour calculation encloses0.99358868±5.74e-9
and intersects this new interval. The changed alpha7/3,s2/3,U64 case is
executed in the public controls. Exact rational interval endpoints are
the authoritative numerical output; displayed ball strings may round
outward. Other noninteger shapes in this direct adapter, arbitrary
requested precision beyond the cap, Fox-H/complex continuation, the
original density score/Fisher/RKHS and the physical clock remain open.

## Entropy on a nonhyperfinite ancillary core, and its domain boundary

Restrict the original81-PF/UHF algebra to the invariant head-diagonal
centralizer. Its reference is the finite trace

    tau(a)=sum_i pi_i (tr_UHF tensor tau_N)(a_i)

on81 copies of the UHF von Neumann closure tensored with any finite
tracial ancillary algebra N. This permits nonhyperfinite N, for example
L(F2); it does not assert a full offdiagonal/nontracial ancillary theorem.
The original reversible head generator, Gamma-Haar generator and
summable D tensor X_n flips preserve this centralizer and its trace.
Write A for their positive L2 generator, T_t=exp(-tA).

Suppose m1<=h<=M1, tau(h)=1 and h belongs to Dom_L2(A). Markov
positivity preserves these bounds. The L2 curve T_t h is C1 from the
right at zero, with derivative -AT_t h. On[m,M], the resolvent formula
for the logarithm proves its L2 Lipschitz bound1/m. The trace derivative
of f(x)=xlog x is tau(k(1+log h)): one can integrate the logarithm
resolvents, use the trace to cycle bounded factors, and dominate by m.
Because tau(AT_t h)=0,

    d/dt tau(T_t h log(T_t h)) = -tau(AT_t h log(T_t h)).

The right side is continuous by L2 continuity of AT_t h and of the
bounded logarithm. This proves the entropy identity on every finite time
interval without finite-dimensional approximation of N.

For comparison with the inherited canonical production, E_n retains the
head, first n qubits and the entire ancilla. It commutes with A. Its range
has a bounded system generator even when N is infinite. The same
finite-trace differentiation applies there. E_n h tends to h in L2,
AE_n h=E_n Ah tends to Ah in L2, and log(E_n h) tends to log h in L2.
Thus the finite-system productions converge to the displayed trace
pairing. Conditional-expectation Pythagoras and data processing show
their monotonicity. This identifies, on the stated core, the canonical
monotone production with the actual generator/logarithm expression.

The public control takes h=1+epsilon Z_n tensor v, where v is a tracezero
selfadjoint unitary in N. This is allowed inside L(F2), by a diffuse
abelian subalgebra. With lambda_n=psi(16^n), the original D² head mean
r=sum pi_i D_i² and lambda_eff=lambda_n+2^(1-n)r, it gives exactly

    H= [(1+epsilon)log(1+epsilon)+(1-epsilon)log(1-epsilon)]/2,
    P=lambda_eff epsilon atanh(epsilon),
    E(h,h)=lambda_eff epsilon².

The program imports the literal PF head and verifies
E/(1+epsilon)<P<E/(1-epsilon) for changed levels and epsilons.

A new hostile distinguishes the form domain from this operator core.
Let n_j=2^j and

    h=1+(1/4)sum_(j>=1) 2^-j j^-1/2 Z_(n_j).

The series converges in norm and3/4<=h<=5/4. Its entropy is finite.
The original rates satisfy nlog4+c0<=lambda_n<=nlog4+cu, with
c0>0 and cu=1+log(7/4)/2. Orthogonality of Rademacher coordinates gives
finite form energy sum O(2^j)4^-j/j. On this commutative sector the
positive jump-form identity and the1/m Lipschitz bound for log give
finite E(h,log h). But the squared Gamma-generator norm dominates
(log4)²/16 sum_j1/j, hence diverges. The original head/DX part is
bounded, so adding it cannot restore generator-domain membership.
Consequently finite entropy, bounded positive density and even finite
production do not imply the L2 operator-domain trace formula. A maximal
extension needs the closed form pairing or a separately justified
L1/log domain. The inherited all-state type-I AC theorem remains valid.

## The chosen Lip metric controls the original generator, one way

Keep the actualM81/UHF carrier and the exact Theory426 seminorm

    L(a)=max(||E0 a-phi(a)1||,sup_(n>=1)4^n||D_n a||).

Every E_n commutes with the original dynamics. The head/DX and Gamma
semigroups are UCP contractions preserving phi. Hence
L(T_t a)<=L(a); this establishes dynamical contraction for this chosen
metric on its actual carrier.

For centered a with finite L, ||a||<=4L/3. The Gamma part satisfies

    ||A_Gamma a|| <= L sum_(n>=1)(nlog4+cu)4^-n
                  = L(4log4/9+cu/3).

The original bounded head/DX part has norm at most13, so

    ||Aa|| <= (4log4/9+cu/3+52/3)L(a).

Finite-stage approximants and closedness of the norm generator prove
actual domain membership, not just a formal sum. The original GNS
Dirichlet energy is at most4/3 times this constant times L(a)².
The public service computes that energy directly for changed actual
Z_n words, retaining the head D² rate rather than dropping the coupling.

The reverse comparison fails: a=sum2^-n Z_n is norm convergent and has
finite original energy sum O(n)4^-n, while L(a)=sup2^n=infinity.
This is a strict domain distinction on the same algebra. It neither
identifies the chosen Lip metric with Work2/K3 geometry nor replaces the
original cable potential/domain; those require actual maps.

## PD operation memory changes the map and its cohomology action

Retain B=F3[t,d]/d27, J=(d9), gamma3(a d9)=a³c(t)d18.
For the affine/scaling automorphism f(t)=at+b, f(d)=ud with a,u inF3*
and b inF3, direct evaluation gives

    f(gamma3_source(d9))=c_source(at+b)u18 d18,
    gamma3_target(f(d9))=u27 c_target(t)d18.

Thus f is a PD map exactly when c_source(at+b)=u9 c_target(t).
The degree2 relation is ordinary division by2, all operations of degree
at least4 vanish, and the scalar/additivity identities extend this
generator check to J. The inverse is checked explicitly by the service.

In particular c1=1,c2=2 have identical classical filtered PD de Rham
complexes, but their identity map fails the gamma3 condition. The map
d->2d succeeds. This is a loss of the distinguished-operation/map
predicate under forgetting; these two examples are not abstractly
nonisomorphic PD rings. Changed c1=1+t³,c2=2+2t³ also execute.

The fresh source2609.34819 polynomial Cartier mechanism supplies a
useful hostile on the actual singular factor R=F3[d]/d27. Its ordinary
differential has rank18, H0 basis d^(3j), H1 basis d^(3j+2)dd, j0..8.
The naive inverse-Cartier formula

    d^i dd -> class(d^(3i+2)dd)

has rank9 and kernel span d^i dd for i9..26, dimension18. The smooth
polynomial source theorem cannot simply be transported through this
nilpotent quotient. Tensor with the t-complex gives, over F3[t³], ranks
9,18,9 in degrees0,1,2. This is not the de Rham-Witt V kernel.
The actual valid PD map d->2d multiplies the H1 basis by the alternating
signs2,1,2,1,2,1,2,1,2. Thus operation-aware transport has observable
cohomology action even when the classical complexes coincide. Original
coefficient transitions, AS3 filtered/polarized maps, original95,
Nygaard and solid comparisons remain separate obligations.

## Actual initialized force pair obstructs B(r)y+C(r); CK supplies an escape

The original old389-0 and old389-2 points have equal initial x=3265/26112
and different required final x,4033/26112 and4129/26112. Their actual
distinct y addresses are retained from Theory402. For every member of
the Theory426 stationary stream family B(r)y+C(r), dr/dt=B(r)/r is
independent of y. Local uniqueness therefore gives equal radii at every
common time of existence. No member of that entire eight-parameter
family can simultaneously meet this pair. Its local analytic existence
theorem is unchanged. Individual endpoint formulas were already
constructed in408 and receive no new credit.

To pursue the missing y-dependent producer, retain an unrestricted
stationary analytic stream psi(r,y). Weighted divergence is automatic.
The actual momentum curl has leading radial coefficient exactly1 at
psi_rrrr. Solving for this derivative gives the explicit rational
analytic RHS in physical-ck-output-v1.json. Every RHS derivative has
total order at most4 and radial order less than4. On r>0 the line
r=r0 is noncharacteristic. Cauchy-Kowalevski therefore supplies a genuine
local analytic solution for any four analytic initial functions
psi,psi_r,psi_rr,psi_rrr of y. The curl-free residual has a local pressure.

At the literal pair's r0=29377/26112, the implemented quadratic initial
psi has psi_y/r0 equal to1/34 and9/272 at their two actual y coordinates;
the other three initial functions are zero. The exact forced fourth
derivative is computed. This escapes the y-independent velocity
obstruction through an actual analytic PDE solution, rather than a
finite polynomial-y solution ansatz. The two chosen initial speeds
equal the requested unit-time displacements only as numbers. They do
not certify the unit-time endpoints. Quantitative common-time shooting,
all12 endpoints, the third routing coordinate, boundary data and the
original iid/recorder clock remain open.

## Quantile localization has a source-bit bound; arithmetic cost remains distinct

For a Gamma(a) variable Q and mesh h, let K=floor(Q/h). Its mean is at
most a/h. Relative entropy against the geometric distribution with that
mean gives

    H_2(K) <= log2(1+a/h)+1/log(2).

For a CDF bin of length p and a uniform U conditional on that bin, the
probability that its n-bit dyadic cell still crosses either endpoint
is at most min(1,2^(1-n)/p). Summing at and beyond
ceil(log2(1/p))+1 gives E[bits|bin]<=log2(1/p)+4. Therefore

    E[source bits] <= log2(1+a/h)+1/log(2)+4.

This describes localization with exact CDF comparisons. The public
implementation actually calls the inherited guarded positive-series
Gamma CDF/quantile arithmetic on retained dyadic prefixes, and accepts
only when both CDF boundary inequalities are certified. At a7/3,h1/16,
the supplied tape accepts after9 bits with Q in[45/16,23/8]; the supplied
remaining bits are retained. Changed a3/2 and mesh1/8 also execute.

The expectation concerns source bits, not the precision cost of a CDF
comparison arbitrarily near a boundary. The finite public run records
actual comparison/series counts; no all-input arithmetic complexity is
inferred. Both the G_alpha and selection Gamma(a) ports can use the
bound. Reciprocal exponential marks, logarithm/power errors, stopped
dependence and the original physical recorder clock still require
their own analysis. In particular the earlier expected stopping-attempt
bound cannot be multiplied by an unconditional per-attempt cost bound
without controlling the dependence.

## Full NPT stationarity is explicitly rejected at the current point

Reconstruct the exact normalized425 state and all eight426 rational
updates. Recompute the full trace-projected BKM quotient gradient on
M27 directsum M27, dimension1457, using the same conditional entropy
and both reset-coupled corners. The inherited block invariance shows
that all omitted offblock and imaginary first derivatives vanish;
this is the full first derivative, not a population-only direction.

At the final426 point, the minimum eigenvalue is about0.0047424646
and an actual partial-transpose minor is about-1.3053637e-10. The
state is strictly inside the positive NPT region. A rational
tracezero approximation H to minus the gradient gives

    dR[H] = -1405.21957911...,
    ||H||_HS =37.48625853699...,
    ||grad R||_HS >= -dR[H]/||H||_HS >37.4862585372.

Both signs of the exact step10^-14 remain positive and NPT. Two
positive steps give certified quotient decreases. This excludes
stationarity and any boundary-KKT interpretation at this exact point.
The tiny partial-transpose margin explains why larger descent steps can
leave NPT despite an ordinary positivity margin. It does not identify
the eventual PPT-boundary infimum or any global optimum. Source
EP>=2alpha D still makes half the quotient an MLSI upper bound.

All inherited original geometric markings, native constructions,
physical clocks and broad benchmark questions remain attached to their
exact tests. Current C49 expanded-period and integral-lattice donors
are consumed separately; no dimension or period-shape coincidence
identifies them with the octic, Work2/K3 or the analytic operator.


## Changed full-cable donor: the actual constant mode

Theory427 integral/history now supplies an actual Work2 weighted-norm
isometry into the full cable space, all85 literal readouts, and a global
coercivity estimate Hplus >= (5525/242064) I. Its bubble subspace has a
positive generator residual, so that particular norm isometry does not
intertwine generators. The new donor removes any claim that no such
Work2/cable norm map exists.

There is also a different, more general obstruction at our actual analytic
receiver. The original conservative head, DX and Gamma-Haar generator A
satisfies A1=0: head differences, commutators and every positive Haar
detail annihilate1. If T is an exact generator intertwiner with T1 in
Dom(Hplus), then Hplus T1=T A1=0. Coercivity implies

    (5525/242064)||T1||^2 <= <T1,Hplus T1> =0.

Thus T1=0, excluding every injective such intertwiner, in particular any
unit-preserving state embedding with this equality. This does not exclude
a centered source, a shifted cable Hamiltonian, an approximate comparison
or a map with initial detail; each changes the domain/state proposition
that must be proved. It is conditional on the peer's actual full-domain
coercivity proof, not a second independent proof of that donor.

The current root C49 observer is injective on its saturated eight-span;
the former two-dimensional observer kernel is now detected by an actual
phi-even period. Root also supplies64 labelled projected central octic
ideal presentations and an integral signed norm onto the retained rank300
target. These are completed local operands. Neither finite marked cycle
reconstruction nor signed-norm surjectivity supplies a marked operator/state
map for the selected Euler period or cancels its strict covariance derivative
defect. Central ideal equations are distinct from effective equations on the
curved branch. The homological I^4 computation and abstract cohomological
dual argument retain their separate lattice conventions. The exact consumer
comparisons and source pins are in current-donor-consumption-v1.json.
