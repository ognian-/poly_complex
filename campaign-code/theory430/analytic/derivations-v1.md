# Theory430 analytic receiver constructions

Advisory receiver-local mathematics; root adjudication is required. The complete
25-test view and all literal, source, discovery and discussion references were
resolved before implementation. Nine mathematical families below are shared
producers, never thousands of independent executions. Completed local operands
and root429 qualification v3 take precedence over obsolete residual wording.
These are written derivations and separately callable exact/interval checkers;
there is no native grammar or Lean authority.

## Actual elliptic periods and the marked arc phase

Let E be y²=x³−1, ω_E=dx/(2y), with positive square root on x>1. The real
oval traverses [1,infinity] on one sheet and returns on the other, giving
Ω=integral_1^infinity dx/sqrt(x³−1). Substitution u=x^(−3) gives

    Ω=B(1/6,1/2)/3=Γ(1/6)Γ(1/2)/(3Γ(2/3)).

The one-sheet path is Ω/2. Replacing ω_E by dx/y would double all periods.
The primitive real oval and equianharmonic lattice (DLMF23.5.v) give
Λ_E=Ω(Z+ζ6 Z), ζ6=exp(pi i/3), with the displayed positive orientation.
No original quaternion marking is inferred from this abstract lattice alone.

For the actual closed lifted unit-circle arc δ0 from1 toζ3 and back on the
other sheet, parametrize x=e^(iθ),0<θ<2pi/3, and choose

    y=e^(i(3θ/4+pi/4))*sqrt(2sin(3θ/2)).

The return sheet cancels the factor2 in ω_E. Thus its period I is
integral_0^(2pi/3) e^(i(θ/4+pi/4))/sqrt(2sin(3θ/2)) dθ. Put φ=3θ/2.
DLMF5.12.E6, with a=1/2,b=1/6, gives exactly

    I=(sqrt2/3)e^(i pi/4) integral_0^pi sin(φ)^(-1/2)e^(iφ/6)dφ
     =e^(i pi/3)*2pi Γ(1/2)/(3Γ(5/6)Γ(2/3))
     =ζ6 Ω.

The last equality is Gamma reflection, Γ(1/6)Γ(5/6)=2pi. All powers in
the source formula have their principal values; sinφ>0 on the path. This is an
exact evaluation, independent of the separate192-bit interval quadrature.
The source formulas are retained under sources/ with URL and digest provenance.
Rotation τ:(x,y)↦(ζ3x,y) pulls back ω_E toζ3ω_E. Consequently δ1=τδ0
has period−Ω. An abstract coordinate with period Ω(u+ζ6v) therefore maps
to δ-coordinates(v,−u), matrix N=[[0,1],[-1,0]], determinant1. The exact
formula establishes this period marking; the original lattice comparison still
needs root's actual integral map and polarization/orientation guards.

For every odd d the literal map C_(3d):y²=x^(3d)−1→E,(x,y)↦(x^d,y)
has degree d and pulls ω_E back to d*x^(d−1)dx/(2y). For d5 this supplies
the C15 elliptic factor. Its Gamma period fixes a genuine geometric scale,
but cannot supply the missing CM-minus15 tensor character, identify the
primitive C15 fourfold with this elliptic quotient, or produce an original
open-divisor/group isomorphism. FoxH/Gamma stochastic inversion and finite
root-labelled Haar cup diagonalization are different, explicitly typed maps.

## Retained beta moments now perform continuation and inverse reconstruction

Retain J_k(t)=E[(1+tu)^(-1/8)], u~Beta(k/8,5/8), k1or2, t>=0, and
Theory429's actual weighted piecewise-affine projection P1 on level n cells.
Its certified projected derivative Q_n(t) obeys

    |J'_k(t)-Q_n(t)|<=9*t³/(16384*16^n).

The source oscillation strategy from2609.39171 was rebuilt on this beta
receiver in429. Here it is actually composed into temporal continuation,
using M equally spaced midpoint evaluations on[start,end]. For L=end−start,

    J(end)=J(start)+(L/M)sum_j Q_n(t_j)+error,
    |error|<=9(end⁴−start⁴)/(65536*16^n)
             +L³ a(a+1)(a+2)E[u³]/(24M²), a=1/8.

The temporal midpoint remainder applies to the exact J'; its second derivative
is J''' and |J'''|<=a(a+1)(a+2)E[u³]. The spatial midpoint sum of t³ is
at most its integral by convexity. Certified ball quadrature in each inherited
P1 call and the initial hypergeometric ball are added, not ignored. Direct
hypergeometric values at the endpoint are held-out validation, not the
continuation algorithm.

On[0,4], −J'(t)>=m=(a*b/c)*5^(−a−1), b=k/8,c=(k+5)/8. Every input
observed period interval strictly inside[J(4),1] has unique inverse points.
If I is the continuation enclosure at a trial T, every inverse lies within
T±max|I−observed|/m. The public checker returns that rigorous enclosure,
including temporal and spatial error. This is actual scalar reconstruction;
original24/Pham markings, full geometric Gauss–Manin, correspondences and
algebraic cycles remain distinct obligations. The completed moving-two
construction and current plane equations are operands, never reset to missing.

## Original Gamma–Thorin density and base-score inversion

For the original k1,r2,b3/4 law, the Laplace transform is
L_alpha(s)=exp(−alpha E log(1+3s/(4E²))), E an exponential variable of rate1.
James–Roynette–Yor's Gamma/Dirichlet mechanism supplies the actual positive
smooth density and its Gamma-mixture interpretation, already proved in429.
The new negative-axis boundary gives a usable numerical inverse. Put
G=4E²/3, F_G(t)=1−exp(−sqrt(3t/4)), a=sqrt(3t/4), and

    A(t)=E log|1−t/G|
        =2log a−exp(−a)Ei(a)+exp(a)E1(a)+2EulerGamma.

The formula follows by splitting log|E²−a²| into log|E−a|+log(E+a) and
integrating by parts, using the real principal-value Ei. On the upper side
of the negative axis, log(1−t/G+i0)=log|1−t/G|+i*pi*1_(G<t).
Hence −Im L_alpha(−t+i0)/pi is

    h_alpha(t)=exp(−alpha*A(t))*sin(pi*alpha*F_G(t))/pi.

For0<alpha<=1 this is nonnegative. The usual slit-plane Cauchy deformation
is applicable here: L is analytic off the negative real axis, tends to1 at0,
and decays O(|s|^(−alpha)) at infinity. These bounds follow from the displayed
E1 formula in sectors and its boundary limits; the logarithmic Thorin measure
has finite mass alpha and finite log moment. The large circle in the Cauchy
formula for L(s)/(s−z) vanishes, and the small circle has lengthO(epsilon).
Thus L(s)=integral_0^infinity h_alpha(t)/(s+t)dt for s>0. Tonelli identifies

    f_alpha(x)=integral_0^infinity exp(−xt)h_alpha(t)dt,
    f'_alpha(x)=−integral_0^infinity t*exp(−xt)h_alpha(t)dt.

The transform uniquely identifies the original law. The ratio f'/f is its
base-density score, a producer absent in429. This positive representation is
restricted toalpha<=1; foralpha>1, sin(pi alpha F_G) changes sign and this
service's positivity proof no longer applies.

The checker substitutes t=4a²/3. It integrates the analytic interior using
ball arithmetic and exact Ei=gamma+log a+a*2F2(1,1;2,2;a), avoiding negative
complex-axis branch ambiguity. At0<a<=1/4, write Ei=gamma+log a+Splus and
E1=−gamma−log a−Sminus. The elementary estimates |S±|<=a exp(a),
cosh a−1<=a²exp(a)/2 and a²|log a|<=1/(2e) give |A|<3. Since F_G<=a and
sin(pi alpha F_G)<=pi alpha a, the omitted lower integrals for derivative
order j0or1 cost at most

    (8alpha/3)*(4/3)^j*exp(3)*delta^(2j+3)/(2j+3).

For a>=2,0<exp(−a)Ei(a)<1. At a2 the bound follows from its convergent
series; its differential equation u'=1/a−u prevents upward crossing of1.
Also exp(a)E1(a)>0. Therefore A>=2log a+2gamma−1. For t>=T>=16,
h_alpha(t)<=C*T^(−alpha), C=exp(alpha(1−2gamma))*(3/4)^(−alpha)/pi.
The upper tails are bounded by C*T^(−alpha)*exp(−xT)/x and the same
prefactor times(T/x+1/x²) for−f'. These are added as one-sided positive
errors to the computed integral. Domainsx[1/2,8],alpha[1/4,1],T[16,64]
are explicit work bounds. A separate45-digit deHoog inversion of the original
complex Laplace transform agrees, with distinct numerical authority.

The inherited selection-score correction chi_a can now be added to this base
score when its original normalizer/domain guards hold. This does not execute
all81 observer/Fisher/RKHS maps; the sharp alpha+a>2 added-score threshold,
wholecomplex FoxH continuation, full arithmetic complexity and physical/native
realizations remain separately pending.

## A nonfaithful noncentral endpoint with preserved marginal

Use ordinary head trace, sigma0=diag(pi). The normalized-head-trace density
is r=81rho; the factor81 also multiplies the perturbation. For any actual
unequal PF pair i,j and a literal tail qubit Z_n, set

    rho0=sigma0+sqrt(pi_i*pi_j)(Eij+Eji) tensor Z_n tensor v,

where v is a tracezero symmetry in any finite tracial ancillary algebra.
Both sign blocks have determinant0, while the head trace remains1 and the
conditional tail expectation is exactlysigma0. The original full generator
makes this off-diagonal mode decay by exp(−lambda*t), with the actual Gamma,
head and DX contributions tolambda retained. For every t>0 the state is
faithful and the earlier bounded-domain identity applies.

Writing p=pi_i,q=pi_j, the two varying eigenvalues are
r±=(p+q±sqrt((p−q)²+4pq exp(−2lambda*t)))/2. Therefore

    r−=2pq lambda*t/(p+q)+O(t²),
    P(t)=2pq lambda/(p+q)*log(1/t)+O(1).

Entropy is finite and continuous at0, but its right derivative is−infinity.
A finite C1 extension to every nonfaithful form-domain state is false. The
log singularity is integrable, so passing the faithful identity from[tau,t]
to tau0 proves the improper integrated entropy identity for this family.
This is a precise endpoint result, not a maximal log-domain theorem.

The regularization rho_epsilon=(1−epsilon)rho0+epsilon*sigma0 preserves both
trace AND the exact conditional marginal. It is faithful and, by relative
entropy convexity, D(rho_epsilon||sigma0)<=(1−epsilon)D(rho0||sigma0).
The service checks changed actual pairs, tail modes, times and regularizations.
This remedies the marginal-change defect of the old trace-power perturbation
for this entropy regularization; it does not turn that perturbation into an
NPT quotient gradient or establish sharp original completeMLSI.

## Cable form-core and retained-memory convergence

Keep the actual degree-one form on directsum_e H1(0,ell_e):

    a(f)=sum_e integral(|f'_e|²+W_e|f_e|²)
          +sum_v |sum_incident sign(v,e)f_e(v)|²,
    W_e(x)=1/4−1/[4(1+x)²].

Its form domain has independent endpoint values on different edges; imposing
continuous vertex values would change the receiver. W is bounded and the
finite vertex traces are continuous on the H1 sum, so a+s|| ||² is a closed
coercive form for every s>0. The nested spaces V_n of edgewise continuous P1
functions on dyadic subdivisions have union dense in H1 by smooth-function
density and one-dimensional interpolation; endpoint convergence follows from
the trace inequality. They are therefore an actual full form core, unlike
the old single space of edgewise constants.

For u=(Hplus+s)^−1f and its Galerkin solution u_n, coercive orthogonal
projection in the a+s inner product gives ||u−u_n||_(a+s)→0. Thus the
extended Galerkin resolvents converge strongly. For the fixed L2 projection
P onto four retained outgoing edge constants, finite rank upgrades P R_n(s)P
to operator-norm convergence to P(Hplus+s)^−1P. Finite Schur elimination is
exact on each V_n and retains its hidden initial-data term. Consequently the
retained resolvent/memory approach converges in this Laplace sense. No uniform
time-domain memory-kernel rate or invariant memoryless compression follows.

Executable exact checks use the literal324-edge incidence. The constant
embedding U into V_n satisfies D_n U=B, hence recovers exactly the old vertex
form U^T D_n^T D_n U=B^T B. Every distinct actual edge length has exact
rational mass and stiffness matrices with P^T M_(n+1)P=M_n and the analogous
stiffness identity. Since0<=W'<=1/2, left/right rational potential matrices
sandwich the true potential and differ by at most hmax/2 times the mass form.
Their Galerkin resolvents differ by at most hmax/(2s²), only the potential
quadrature error. Spatial Galerkin convergence is proved separately and no
numerical rate for it is invented. The source2609.28986 form-core/Gram-energy
strategy is rebuilt locally; its singular Kähler/RCD hypotheses are not
transported. Other cones, original PF/Work2 state/energy maps and clock remain.

## Finite logarithmic Witt transport, including nonconstant root coefficients

In A_N=F3[t,d]/d^N,27<=N<=30, put v=1+d*h(t) and
w_n=dlog_n[1+d^27*h(t)^27]=27*dlog_n[v]. These identities hold before any
specialization. For the actual logarithmic root family,

    F(w_n)=R(w_n)=w_(n−1), d(w_n)=0,
    V(w_n)=27V(F dlog_(n+1)[v])=81dlog_(n+1)[v]=0.

The last equality uses VF=p and v^81=1, since d^N=0. This is a real
V-kernel statement for this family, with no generic singularV injectivity.
AtN27 the unit is already1. AtN28..30 a nonzero specializationh(t0)=c
and the retained Geisser–Hesselholt log normal form give the weight1 coefficient
27c modulo3^min(n,4); first survival is n4. R andF send that first survivor
to0 at length3, while the length5 survivor maps to the length4 survivor.
All are killed by3 andV. At length4 the survivor lies inkerR, the top standard
restriction filtration. At generaln it lies inker R^(n−3). These are finite
standard-filtration statements, not an unconstructed Nygaard comparison.
The original e10 source detects its e9 family first at length3; its d3
pullback is killed at targetlength3 and revives at length4 forN>27. Arbitrary
coefficients that are not27th powers can have ordinary dt detection and are
not admitted by this checker. Crystalline, original95 and solid limits remain.

## Gamma-CDF comparison cost with its exact independence guard

DLMF8.7.E1 yields the positive series
P(a,x)=x^a exp(−x)/Γ(a+1)*sum_(j>=0) x^j/(a+1)_j. Rational terms have
ratio x/(a+j+1); after that ratio is below1, the remaining tail is bounded
by nextterm/(1−ratio). The implementation uses exact rational coefficients
and a ball specialfunction prefactor, returning an actual CDF enclosure and
coefficient bit counts on bounded rational a,x and requestedprecision.

Let H be retained history, x measurable inH, and U conditionally fresh uniform
independent ofH. At precision m, a dyadic U prefix has width2^−m and the
CDF enclosure has width<=2^−m. Failure to decide a comparison implies U is
within a fixed multiple of2^−m of P(a,x). Therefore
Pr(N>m|H)<=min(1,4*2^−m), uniformly inH; every precision moment is finite.
This bound can enter dependent stopping arguments by conditioning, without
assuming different stopping times are independent. It cannot apply to a
threshold constructed from the sameU: choosing P(a,x)=U makes every comparison
tie. The full inverseGamma/Beta sampling algorithm, random unbounded thresholds,
rational Gamma-prefactor bit complexity and unread-source physical clock are
still missing. The service does not relabel specialfunction calls as a rational
all-law arithmetic implementation.

## New strict-NPT family below quotient2

On the same M27 directsum M27 receiver, q2/5, reset rate1, dephasing17/10,
choose A_delta with diagonal1 at indices1,9 and delta² at the other25 indices,
with offdiagonal(delta/2) at(1,9),(9,1), divided by2+25delta². Set
rho=(w A_delta,(1−w)A_delta). Every delta>0 in the checked range gives a
strictly positive state. Under the actual M9|M3 partial transpose its crossed
(0,10) minor has determinant(delta⁴−delta²/4)/(2+25delta²)²<0, so both
corners are strictlyNPT.

The conditional marginal is recomputed exactly:
E_*rho=(q diagA_delta,(1−q)diagA_delta). Additivity gives

    D_E(rho)=D_Bern(w||q)+D(A_delta||diagA_delta),
    EP(rho)=(w−q)log[w(1−q)/(q(1−w))]
             +(17/10)Tr[(A_delta−diagA_delta)(logA_delta−logdiagA_delta)].

The two quantum terms tend0 asdelta→0. Hence the strictNPT infimum is at
most the classical reset quotientQ_q(w). At w1/2,q2/5,
Q=1.9865031724845...<2; the finite faithful witnessdelta1/1000 gives
1.98651182879052... . This improves429's2.04056 upper witness without a
stationarity or optimality claim. InEP>=2alphaD convention, divide every
quotient upper bound by2. The old nonsharp complete lowerboundalpha>=1/2
remains. The limiting state is rank deficient andPPT; an NPT infimum may be
approached there without being attained. FullM54/spatial/Floer/clock remain.

## Stationary obstruction for the newly completed kinematic paths

The429 all12 paths are z_i(t)=a_i+t v_i. Their same-time separation remains
strictly positive. Independently solving z_i(t)=z_j(s) with t,s in[0,1]
finds32 actual pairs with v_i!=v_j. A stationary single-valued field cannot
assign two different velocities to the same point, even at different times.
Thus those particular parametrized affine paths cannot be stationary
trajectories. This is prior to, and therefore also applies under, the original
rho=r, force(0,r−1), viscosity1, pressure and boundary constraints.

This obstruction concerns the fixed affine paths, not the endpoints alone.
A stationary solution could use different curved paths. The completed
common-time time-dependent constructor and previous local stationary CK
families are preserved; quantitative stationary shooting, original third
coordinate, pressure/boundary and physical iid clock remain pending.
