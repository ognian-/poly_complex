# Theory400 analytic receiver-local derivations

Baseline e29bcd4dff3378daeac027f34aec0ef8eeae48f9. These are advisory results,
with current Theory399 selection v4 as operands. Root adjudicates every claim.
The complete literal predicates survive in the pinned 950-row binding handoff;
21 tests, shared families and 212 discovery-consumer passes are not independent
experiments per binding. Native ports and automatic promotions are integer zero.

## Original-law quantiles and the two Stein source legs

Write c0=EulerGamma+log(3/4)/2 and z=i sqrt(3c/4). The original time-five
Thorin law has L(c)=exp[-5(c0+log(c)/2+Re(exp(z)E1(z)))]. Its positivity and
identity are predecessor operands, not inferred from any new fitted family.
For an actual candidate x>0 set Z=exp(-X/x), a=exp(-1), and let
Q_k(z)=P(Bin(n,z)>=k). Expanding the polynomial gives the exact finite identity

    E Q_k(Z) = sum_(r=k)^n (-1)^(r-k) binom(n,r) binom(r-1,k-1) L(r/x).

All L values and the cancellation are computed with 8n+256-bit Arb, then
outward-enclosed. If k-/n<a<k+/n, Hoeffding gives

    E Q_k+(Z) - exp[-2n(k+/n-a)^2] <= F_X(x)
    F_X(x) <= E Q_k-(Z)/(1-exp[-2n(a-k-/n)^2]).

Only certified strict inequalities update the quantile bracket. An ambiguous
CDF sign returns a wider bracket. The changed 128-degree instances enclose
Q(1/4) in [4,32], Q(1/2) in [16,128], and Q(3/4) in [64,512]. These are deliberately
coarse actual-law enclosures. Shared stream labels, endpoints, Boolean degree
and non-rational input are rejected. The callable service accepts changed
probabilities/degrees and does not simply replay a frozen output.

For c>0 differentiation of the original E1 expression yields
A_c=-L'(c)/L(c)=5 Re(z exp(z)E1(z))/(2c). Equivalently
A_c=int s/(1+cs) nu(ds), where
nu(ds)=(5sqrt(3)/8)s^(-3/2) exp[-sqrt(3)/(2sqrt(s))]ds, of total mass5/2.
In particular 0<A_c<5/(2c), although int s nu(ds)=infinity. Positive Tonelli
and damping justify this particular identity independently of the source's
finite-first-moment theorem. For k(x,y)=exp[-c(x+y)], the two separately
integrated source legs give h_c(x)h_c(y), h_c(x)=(x-A_c)exp(-cx).

The actual X quantile intervals are propagated through h_c. Since
sup|h_c|<=A_c+1/(ec) and Var(h_c)<=A_c+2/(ec), exact quantile midpoint quadrature
with N cells has error at most Var(h_c)/N. The implemented oracle additionally
retains the interval range over each returned bracket; this is not an
arbitrary-accuracy complexity theorem. The inherited capped exponential
primitive has its actual cap/discretization error added independently to
each source leg. Three changed c values execute these bounds. At literal
s=1,s'=2, a shared exponential gives ss'/(1+c(s+s')), strictly greater than
the independent ss'/[(1+cs)(1+cs')]; sharing numerators cannot erase covariance.
Neither finite quantile values nor an integer-string interface supply native
instruction lowering or the original physical clock.

## Eighth-residue positive chart and independent next-coefficient/tail tests

The new regular observer p=3/2 is evaluated from
Gamma(p)^-1 int exp(pt)L(exp t)dt. A seven-node positive beta-prime(5/2,1/2)
mixture uses inverse scales z_j and tilted weights a_j=T w_j z_j^(5/2),
T=2exp(5c0)/sqrt(pi). With fixed z_7=60, its thirteen equations are eight
right Mellin residues (k=0,...,7), normalization, and p=1/2,1,3/2,2.
For the new p=3/2 equation the right side is (3pi/4)T M(3/2) and exponent -1.
The numerical proposal is positive with nodes approximately
.0599695,.247319,.678471,2.05949,6.74860,18.92899,60. Numerical residuals alone
have no authority. The initial broad parameter rectangle was interrupted
at depth14 without a complete cover. A subsequent bounded 64-cell pass
certified thirty local parameter boxes but not the complete rectangle.
Those failures and bounds are preserved; their partial boxes must never be
silently called a certificate at the unknown exact original observer tuple.

For tighter independent observers, let ell=pt-phi(exp t). Since the Thorin mass
is5/2, |ell'|<=max(p,5/2-p) and |ell^(r)|<=5/8 for r=2,3,4. Hence
|f''''|/f <= L^4+6L²(5/8)+3(5/8)²+4L(5/8)+5/8. The corrected midpoint rule
h f(mid)+h³ f''(mid)/24 has remainder bounded by
h^5 sup|f''''|/1920. Here phi_t'=(5/2)Re(z exp(z)E1(z)) and
phi_t''=(5/4)Re(z(1+z) exp(z)E1(z)). Explicit tails at log(c)=±64 remain.
The final certification status and full parameter coverage are stated in the
seven-scale certification receipt, not inferred from this numerical discussion.

The ninth right coefficient and the large-X tail are independent tests.
The original small-c exponent is (5pi sqrt(3)/4)sqrt(c)+o(sqrt(c)); this follows
by x=sqrt(3c)y/2 in (5/2)int exp(-x)log(1+3c/(4x²))dx and dominated convergence,
using int_0^infinity log(1+y^-2)dy=pi. Thus its density-tail coefficient, when
using the already established regular variation density operand, is
5sqrt(3pi)/8. The mixture coefficient is (8/(3pi T))sum a_j z_j^-3.
Even without a density Tauberian claim, the corresponding sqrt(c) Laplace
coefficient is the same independent test by direct beta-prime integration.
Near zero the leading exponent5/2 and first eight coefficients are the fitted
ones. No whole-law equality follows from their fit.

For the displayed squared residual objective, at any certified zero with
invertible Jacobian the Hessian is2 J^T W J>0 for positive W. This statement is
local and specific to that objective. Colliding nodes give repeated amplitude
columns; a zero amplitude makes its node column zero. Those boundary Hessians
are singular. Global classification, Fisher/KSD equality and unexamined pole
families remain open.

## Spatial phase Hessian on the actual original amplitude cube

Take the original positive real 3x3 amplitude matrix A=sigma+V and the actual
profile rho_x=A+epsilon eta(x)H, with eta=g+Bg/lambda and the retained
lambda=Psi(2973/200). The predecessor bounds |eta|<=3 and the amplitude cube
radius1e-7 are operands. Diagonal phases commute with the diagonal reference,
so entropy and local pinching terms are invariant. For U_t(x)=exp(it f(x)T),
the unchanged symmetric jump form gives

    I''(0) = int (f(x)-f(y))² C_xy J(dx,dy),
    C_xy = -1/2 Tr([T,rho_x][T,log rho_y]+[T,rho_y][T,log rho_x]).

There is the analogous local diffusion limit if that component is present.
Two independent diagonal generators diag(1,0,0), diag(0,1,0) give the full
2x2 mixed matrix; the scalar phase has been removed. Its exact spectral
calculation at A has minimum eigenvalue >.01172064. For delta=3e-7+3e-12,
spectral floor m=1/25, ||V||<=.06 and relative-log bound2, each entry changes
by at most3[8delta+4(.06)delta/m+4delta²/m]. Twice that entry bound bounds
its matrix norm. The uniform positive margin remains >.01169544.

Thus all nonconstant diagonal spatial phases are positive throughout the
actual amplitude cube, including the original amplitude critical point.
Real-amplitude/imaginary-phase mixed derivatives vanish by conjugation
symmetry; the off-diagonal spatial-phase entries were actually evaluated.
The fourth commutator derivative, with bounded phase components, has a
conservative remainder <=512 t^4 times total phase energy. At t=1e-6 this
is below the positive quadratic margin. This positive sector coexists with
the adopted fixed-real negative direction: the critical point remains a
saddle. Nothing here identifies all non-diagonal unitary directions or a
global optimum. The separate bounded nine-gradient search uses the actual
54-dimensional pinching/reset receiver and ends in PPT proposals near1.986503;
none is promoted as a certified NPT critical point or original angular map.

## Changed continuation and stronger fixed-domain multipliers

Let P be the exact radical Doob kernel of the original killed two-state
matrix. Its transition and stationary probabilities exceed1/4. Change every
tail level j>=1 by P_j=P+epsilon a^j [[1,-1],[1,-1]], with0<epsilon<1/16.
All rows remain positive and stochastic. Infinite likelihood ratios converge
uniformly, with |log r|<=2epsilon a/[(1/4)(1-a)]. Thus the adopted uniform
kernel/density variational estimate gives norm-resolvent O(epsilon) for this
new continuation and its own canonical mass metric. This is not a replay
of an exact-P continuation or a physical event identification.

For the PB form at s=1/2, the level-k jump rate is bounded by C(1/4)^(-4k):
the local choice coefficient is proportional to mu(v)^-3 divided by the
child probability at x. The new u=sqrt(r) has cylinder oscillation bounded
by C epsilon a^k, since the unshared likelihood begins only after that
cylinder. Therefore Gamma(u) is uniformly bounded if a²/(1/4)^4<1. This
makes multiplication by u and1/u bounded on the fixed form domain.
If a/(1/4)^4<1 the absolute level sum for A u is uniformly bounded as well.
The jump product formula and Cauchy-Schwarz bound for the cross-carre term
then give bounded multiplication on Dom(A) with its graph norm; the inverse
has the same tail regularity. These are fixed-generator multiplier maps.
They do not prove Dom(U A_epsilon U^-1)=Dom(A), which would require an
additional comparison of the changed generators. Changed ratios1/1024,
1/32 and1/4 respectively pass both sufficient guards, only the form guard,
and neither. Failure of these upper bounds is not nonconvergence.

## A nonreducing moving support and its exact entropy tail

In block j use M_(2^j) tensor M2, with weight2^-j, diagonal pinching ratej²
on the first factor and Hamiltonian j sigma_x on the second. The generators
commute, so the product is a time-homogeneous trace-preserving QMS. Begin with
a pure uniform first-factor vector tensor |0><0|. Its support
P_j(t)=I tensor U_j(t)|0><0|U_j(t)* moves; [sigma_x,P_j(0)] is nonzero.
The generator is consequently a declared change from the symmetric PF one.
The conditional reference E(rho_t) moves with the second factor.

Unitary invariance reduces entropy and production to the known explicit
pinching eigenvalues. The new conditional tail is bounded by
(N+2)2^-N log2, uniformly in time; relative to the fixed normalized ambient
trace it is bounded by(N+3)2^-N log2. Tonelli and these tails give the integrated
production equality and no initial atom. Eight changed states check positive
production and actual escape mass sin²(jt). Keeping the *initial corner*
reference fixed instead makes relative entropy infinite whenever that escape
mass is positive. This hostile distinguishes a valid moving-support identity
from a false fixed-reference claim. An unchanged original PF generator still
requires its own construction.

## Bilateral F/V repair retains a restriction defect

Extend the perfect-Ainf receiver to h in Z with xi_h=phi^-h(xi), the original
T_h=[[0,xi_h³],[-xi_h²,0]], and the common-denominator product lattice.
Define F x_h=phi(x_(h+1)), Vx_h=3phi^-1(x_(h-1)). Then FV=VF=3 and both
commute with delta=1-S. Fixed shifts preserve the declared product topology
and integral lattice. This repairs the relations on a changed bilateral carrier.

Restriction r to h>=0 commutes with F, but
(rV-Vplus r)x has coordinate0 equal to3phi^-1(x_-1). If a subspace is invariant
under both F and V and this defect vanishes for every element, V-invariance
forces all negative coordinates to vanish (3 is injective); F-invariance then
forces all nonnegative coordinates to vanish. Thus no nonzero such subspace
repairs both original restriction relations with the old zero boundary V.
A legitimate extension can retain the boundary memory instead.

The supplied nonzero vertical differential diag(3,0) over(Z/9)^2 has kernel
Z/3 plus Z/9, of order27, and therefore actual negative cohomology to preserve.
Integral-history's new original singular Witt computation is stronger:
forR=F3[e]/e10, L_R/F3=[R --e9-->R] has nine negative classes; F kills e4 and
has no preimage of e, at every Witt level. Perfect inverse-F constructions
cannot be transported to that original coefficient ring. Full Galois,
restriction, higher forms and completed/solid geometric comparison remain
literal missing maps, not removed by the bilateral model.

## Cover crossing, connected singular heat, and original metric comparison

At the source crossing nstar²=17-1/(2pi), the signed m=±1 lowest charged
pair and eight toral norm17 labels span rank10. Under degree-d^4 normalized
cover J_d, A_n J_d=J_d A_(dn). At target nstar/d the pulled toral labels have
norm17d² and charged m=±d². Equating the target charged eigenvalue with the
crossing value and separating rational and1/pi coefficients forces m=d²,k=0.
The full charged target multiplicity is2d². For d3 the toral norm153 shell
still has eight labels: full target rank26, while J P T has rank10. It is a
proper invariant spectral subprojection. The exact changed d2,d4,d5 checks
give ranks16,40,74. Neither averaging TJ=id nor common elliptic domains
identify a full spectral projector. At unchanged time the d3 forcing defect
is J(8A_h+80A_v)u. Both original positive components forbid one common clock.

A new connected conservative singular receiver is available. For each actual
positive AF level Lambda_j of multiplicity m_j, join m_j+1 equal legs of
length pi/(2sqrt(Lambda_j)) at a common hub, with Neumann outer endpoints.
Assign group speed mass2^-j, multiplying energy and speed by the same per-leg
weight. The common-hub H1 form is closed: a fixed leg controls the hub trace.
Constants are its unique kernel, and L_j->0 plus summable speed masses makes
the form embedding compact. The sum-zero amplitudes within a group give
m_j independent Dirichlet-hub/Neumann-end modes with eigenvalues
(2k+1)²Lambda_j. Thus the original first positive levels occur with exact
multiplicity, but the full trace is necessarily larger:

    Tr exp(-tA) >= 1 + sum_j m_j sum_(k>=0) exp[-t(2k+1)²Lambda_j].

The extra contribution is at least sum_j m_j exp(-9tLambda_j), besides radial
modes. This honest trace change repairs connectedness and conservation;
it is not original isospectrality. Root's new natural boundary Re(s)=2 for
the actual irregular AF zeta is a separate operand and cannot be replaced
by the old geometric pole lattice. Its boundary heat generator is also a
separate state/core: nonzero commutators with F2 unitaries block an equivariant
physical or angular identification despite modular/gauge compatibility.

For the original metric chart, the nine weight-five top symbols
v_l(v_i b_j-v_j b_i) have exactly one Pluecker relation and rank8. Three changed
rational nonlinear Jacobians execute the rank8 quotient action, inverses and
triple-overlap cocycle. Lower third jets disappear only in this quotient;
full jets still carry Jb+3H(v,a)+C(v,v,v). This does not supply global
holomorphic rank-three gluing, ampleness, all85 marks or the original physical
law map. Root's cable/memory and geometry's integral K3 constructions are
consumed with their own period, state and clock guards.

Finally, three changed two-dimensional streamfunction proposals preserve
ordinary divergence but fail div((1+x)u)=0 exactly. Simultaneous original
stationary density and incompressibility force the x component to vanish.
For supplied smooth same-data solutions, weighted difference energy and
Gronwall give uniqueness under an integrable gradient bound. This excludes
the tested original-data substitutions in that class, while retaining other
initialized observers and random initial data as explicit pending questions.

## Source and authority accounting

The exact mirrored source windows and external PB/subordination/complex-heat
hypotheses are pinned. PB yields the local form formula; Gaussian complex
heat still needs Davies-Gaffney, continuous kernel and the named doubling
estimate; holomorphic subordination needs its bounded holomorphic C0 core.
The Stein source's undamped first-moment hypothesis fails and is not asserted.
The new damped identities are independently derived. The nonprimitive fixed
algebra, ordered adjoints, timelike-central exclusion, Robin gap hypotheses,
original event20/81, force, branch, initialization and time remain literal.
Root alone performs final adoption and publication. No broad parent is closed.

The corrected-midpoint tail implementation additionally avoids unreliable wide
large-imaginary E1 enclosures by its elementary integral expansion. For z=iq,
exp(z)E1(z)=int_0^infinity exp(-t)/(z+t)dt. Truncating the geometric expansion
after N terms gives error <=N!/q^(N+1), since |z+t|>=q. The implementation uses
N=24 for log(c)>12, encloses both real and imaginary errors, and only then forms
the derivative combinations. This is a changed certified tail evaluation,
not an assumption that floating E1 values have small errors.

There is also an explicit complex-heat source guard on the connected star.
On a low-weight leg choose x=L_j/3 and radius r=L_j/4. The small ball has mass
w_j L_j/2; the radius2r ball includes at least length L_j/6 of a fixed heavy
leg, once L_j is sufficiently small. Its doubling ratio is at least
w_1/(3w_j), unbounded when w_j tends to zero, as on the actual AF-weighted
construction. Thus the ordinary metric-volume doubling route does not apply.
A different theorem-V function or kernel estimate would need a new proof.

Root's later cable computation supplies Q(z)=L+zM-z²P*(A_D+z)^-1P and the
positive edge coefficient ell³[[8,7],[7,8]]/360. The nonzero z² term proves
that a constant boundary mass cannot remove the interior memory. Its initial
interior forcing is separate from the nested finite Work2 memory. The shared
quintic DAG likewise supplies an actual inverse branch and initialized mass
error bound(25/24)(h-l), while native arithmetic lowering and physical time
remain open. These producer changes are consumed after their arrival, with
no duplicate primary implementation credit in this lane.

The final tail-stabilized certificate **covers the entire four-observer rectangle in one box**. Its positive ordered seven-node branch matches normalization, eight residues and all four actual regular observers. Its ninth-coefficient interval is disjoint from the original exact coefficient, and its opposite-tail coefficient interval lies strictly below the original one. These are two independent whole-law rejections of this new positive branch. The earlier failures remain historical evidence of insufficient enclosures.

The final geometry revisit consumes the primitive-six four-dimensional factor and its eight anti-involution divisor directions as retained-choice existence results. An explicit O-basis, ordered16 Pham comparison and primitive2/3 gluing remain separate producers. Multiplier12 and conditional Chow idempotence do not turn the analytic holomorphic period into an algebraic class or identify the original84 marks. Frozen peer snapshots and exact consumer passes are in producer-revisit-output-v1.json.
