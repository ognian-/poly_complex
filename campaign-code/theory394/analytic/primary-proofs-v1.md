# Theory 394 analytic advisory derivations

These are new receiver-local constructions on the Theory 393 inputs. Root alone
adjudicates atlas authority. No parent question is closed here; no native random
port, original E81 map, or physical event identification is inferred. The exact
question freeze and ordinary reviewed searches precede these probes. The code is
run with `OPENBLAS_NUM_THREADS=1 ./campaign-code/theory361/run-python.sh`.

## Horizon and depth must be scaled together (70; Pearson–Bellissard and Q-process)

Use the actual matrix Q with rows (8/15,4/15) and (6/25,9/25), and initial law
mu=(3/7,4/7). Its eigenvalues are l+=(67+sqrt1609)/150 and
l-=(67-sqrt1609)/150. Let k=l-/l+, P+=(Q-l-I)/(l+-l-),
a=P+1 and b=1-a. Then Q^n1=l+^n(a+k^n b). Both coordinates of a are positive;
the exact ordered field verifies 0<k<1/3 and max_i|b_i/a_i|<1. The same bound
holds for beta_mu=mu(b)/mu(a).

The limiting law of the *initial* conditioned path has initial distribution
pi_i=mu_i a_i/mu(a) and transition P_ij=Q_ij a_j/(l+ a_i). For a word w of length
d<=H+1 its survival-H probability divided by the corresponding Q-path probability
is exactly

    [1+k^(H-d+1)b_(last)/a_(last)]/[1+k^H beta_mu].

Consequently every cylinder of length at most d differs relatively by at most

    e(H,d)=(3^(-(H-d+1))+3^(-H))/(1-3^(-H)).

Total variation on the complete d-letter partition is at most e/2. The executable
checks all cylinders up to depths 4 and 8 at two changed horizons; the formula
also supplies horizons 32,64,100. This is not a stationary initial law: the
script proves pi, the stationary bulk distribution, and the endpoint QSD are
pairwise distinct.

For the declared PB metric diam[w]=mass[w]^2 and parameter s=1/2, the finite-grid
energy is a sum, over nodes w and opposing descendants u,v, of

    mass[w]^-3 mass[u]mass[v]/(mass[w0]mass[w1]) |f(u)-f(v)|^2.

There are two positive and five negative mass factors. Therefore the ratio of
any conductance in the survival form to the limiting Q form lies between
(1-e)^2/(1+e)^5 and (1+e)^2/(1-e)^5. Summation proves the same inequalities for
all finite-grid energies, without comparing eigenvectors on changing L2 spaces.
The script directly checks a nonconstant leaf indicator energy as an independent
finite reconstruction. If H-d(H) tends to infinity, the two bounds tend to 1.
At endpoint scale d=H+1 no such estimate decays. A stationary bulk limit also
requires an initial burn-in; the initial distribution cannot be renamed bulk.

The source choice-function energy and its canonical measure hypotheses are
retained. These finite-depth estimates do not prove common infinite graph domains
or identify a physical stopping event. The continuation after a finite survival
horizon is still an explicitly chosen P tail.

## Rigorous global trace evaluation (64)

The Theory 393 triangular representation is a necessary proof input:

    1+exp(-c0 t)(d/b)[sum_(k>=1) b^k16^(-kt/2)
       (exp(-t r(16^k))-sum_(n=0)^k C_n(t)16^(-kn))
       +sum_(n>=0) C_n(t)q_n^max(1,n)/(1-q_n)],
    q_n=b16^(-t/2-n), r(lambda)=1/2 integral_0^infinity
       exp(-x)log(1+4x^2/(3lambda)) dx.

The classical receiver uses (b,d)=(2,1); the matrix receiver uses (4,3). They are
not identified. The code constructs C_n by the exact formal recurrence from the
r coefficients and then evaluates them in complex balls. For |t|<=T the inherited
coefficient and Taylor estimates give majorants

    |C_n| <= exp(T)(2n)!(8/3)^n,
    |R_k| <= exp(7T/3)(2k+2)!(8/3)^(k+1)16^(-k(k+1)).

The new evaluator chooses K until twice each first omitted majorant, multiplied
by a rational upper bound for the prefactor, is below its error allocation. The
successive ratios for both tails are explicitly below 1/2 and decrease thereafter.
The pole tail also checks |q_n|<=1/2. The finite r integrals use Arb's rigorous
complex quadrature, passing the analytic flag to the logarithm. For its real
integration path, the omitted positive tail is bounded by

    (2/(3 lambda)) exp(-X)(X^2+2X+2),

using log(1+y)<=y. No floating estimate is substituted for this tail. Complex
roundoff, integral enclosure, and the two global tails are included in the final
rectangle; its exact rational width is checked against 2^(-requested_bits).

The public campaign invocation accepts an exact JSON schema with rational real
and imaginary parts, the declared receiver, and 20..200 absolute bits. The compact
execution budget is |Re t|+|Im t|<=10. This is a bounded evaluator of a globally
meromorphic formula. Pole or unresolved pole boxes are rejected. Numeric floats,
unknown fields/receivers, expressions in rational fields, boolean precision, and
out-of-budget inputs are rejected before numerical work. Four original changed
receivers plus a separate strict-service input were executed, and eight strict
hostiles were rejected. This is a separately callable checked instance proposal;
it is not registered native composition or a probability-law constructor.

## Nonperturbative angular direction and NPT boxes (9,45)

Keep the same diagonal reference sigma=diag(1/18,1/9,1/6), geometric angular mode,
q=991/200, and lambda=Psi(2973/200) in [1,10]. Set

    W=[[0,1,13/10],[1,0,9/8],[13/10,9/8,0]],
    rho_t(x)=sigma+tW+10^-12 g(x)E12,
    g=(1+B)^-1((cos(u1)-mu(cos(u1)))/2), B=Psi(A+3q)-Psi(3q).

The Markov resolvent gives |g|<=1 and |Bg|<=2. At epsilon=0, all eigenvalues and
spectral projectors of the rational 3x3 matrix are computed in the exact algebraic
field. Interval logarithms then evaluate D, I/lambda and the Frechet derivative

    Dlog_A(W)=sum_(i,j) log^[1](li,lj) Pi W Pj.

This avoids a truncated small-amplitude series. The perturbation is controlled
pointwise with a common lower spectral floor m=1/10000, ||log A-log A0||<=eps/m,
and ||Dlog_A(W)-Dlog_A0(W)||<=eps||W||/m^2. The last inequality follows directly
by inserting the resolvent identity in the derivative integral and integrating
2/(m+s)^3. The logarithm difference from the reference is bounded by 30. Dimension
3 trace bounds produce all six product errors in the quotient numerator. Dividing
production by lambda is safe since lambda>=1; the additional Bg term costs at
most 2eps. The saved intervals certify a negative radial derivative at t=3/200
and a positive one at t=1/50. Convexity of the positive cone keeps the entire
intervening ray faithful. Continuity therefore gives an actual stationary point
along this nonconstant-state ray. It is not a simultaneous three-gradient zero,
and the state/generator map to the separate entangled receiver is still absent.

For the actual M9 pinching, C2 reset q=2/5 and M3 ancilla, retain the full fixed
expectation of dimension 243. The predecessor NPT construction is now evaluated
on 16 nondegenerate eta intervals and four changed population triples. Each
2x2 changed block has determinant p_i p_j(1-eta^2)/27^2>0, and the partial
transpose has a congruent corner I-eta(J-I), negative in the all-ones direction
for eta>1/2. Exact two-eigenvalue logarithms enclose the entropy ratio throughout
each interval. Every tested box has its ratio above 1.9865032 even at the lower
allowed lambda=17/10. This is a certified family rejection, not an unrestricted
complete optimum or a scalarized fixed algebra.

## Strict CP return represented by a correspondence (10)

For the actual heat-smoothed partition, put p_i(x)=P_(h^2)1_(cell_i)(x). Positivity
of the compact connected heat kernel makes each p_i smooth and strictly positive;
sum_i p_i=1. Define K=direct_sum_i L2(M,p_i dmu), V f=(f)_i, and
pi(a)(f)_i=(a_i f_i). Then V is an isometry and V*pi(a)V is multiplication by
J_h(a)=sum_i p_i a_i. In particular

    J_h(a*a)-J_h(a)*J_h(a)
      =V*pi(a)*(1-VV*)pi(a)V.

The right side is positive and gives the strict variance already encountered.
A changed rational three-outcome instance reconstructs the identity exactly.
Transfer K to ordinary de Rham modules by multiplication by sqrt(p_i); the
connection acquires dlog(p_i)/2. This specifies a module with a compression and
an honest smooth graph domain for fixed h. The actual ordered return remains
R_h P_(2h^2)E_h, not identity. Uniform h→0 connection estimates and a Riesz theorem
for this correspondence remain open. A Stinespring representation is not a
multiplicative inclusion into the original smooth function algebra.

## Lower excursion normalization and its clock obstruction (11)

For killed Brownian motion with generator dzz on (0,3), choose scale s(z)=z and
normalize n0(F)=lim_(z↓0) E_z[F; beforeT0]/z. Then n0(T3<T0)=1/3. Its entrance
density is partial_z k_D(t,0,y)dy. Conditioning an excursion to reach 3 gives the
probability entrance density y partial_z k_D(t,0,y)dy and the h=z transform
L=dzz+2/z dz, killed at 3. Its physical occupation density is y(3-y)/3, with
mean physical lifetime 3/2; the unconditioned excursion occupation is (3-y)/3.
These identities follow by differentiating the killed Green function at 0.

For this lower entrance the additive functional integral_0^t Z_u^-2 du is
infinite for every t>0. Otherwise Ito's formula for log Z would give a continuous
local martingale with finite quadratic variation and a finite drift integral
near the entrance, hence a finite limiting log Z, contradicting Z→0. Equivalently,
the finite-clock log generator is dww+dw, so a process started at epsilon has
log value log epsilon+s+sqrt2 B_s. Its finite-clock limit as epsilon→0 is 0, not
an interior entrance. Thus the newly normalized lower excursion cannot equal
the predecessor upper entrance's nonzero q=2 clock density (3-y)/9 under the
unshifted clock. A two-sided or renormalized clock is a new, explicit producer
obligation; this comparison does not identify the original physical excursion.

## Fixed-metric contact cover and full graded seam algebra (12,59)

For the genuine degree-n^4 Heisenberg cover delta_n, horizontal derivatives scale
by n and the central derivative by n^2. With one fixed positive metric,

    A_fixed J_n=J_n(n^2 A_horizontal+n^4 A_vertical).

The toral modes force any putative scalar rescaling to be n^2. A central mode
(m,k) has horizontal eigenvalue 2pi|m|(2k+1) and vertical eigenvalue 4pi^2 m^2;
its remaining defect is (n^4-n^2)4pi^2m^2>0. The changed calculations retain
n=3,4, three nonzero charges, three Hermite levels, and the |m| versus n^2|m|
central multiplicities. This rules out the single-clock fixed-metric candidate
while giving an actual anisotropic generator on the target.

Normalized Haar pullback and averaging over the n^4 preimages remain state
preserving and satisfy R_nJ_n=Id. The expectation J_nR_n belongs to the full
graded seam algebra, not one charged nonunital line module. Smooth seam cores
and their Sobolev completions are transported by the covering. Functional
calculus gives Psi(A_fixed)J_n=J_n Psi(n^2 Ah+n^4 Av). The prior changed-metric
scalar intertwiner is retained as a different map. A negative central metric
coefficient would make the spectrum unbounded below, so the pseudo-Riemannian
formulas supply a hostile control, not a positive heat theorem. Original RDIC
state/core, uniform curvature/collapse and Robin boundary hypotheses remain
separate missing operands.

## Genuine finite quantum production on a cusp family (35)

Take the target M3 pinching E tensored with an M3 ancilla and reference I9/9.
The state R=(1/2)I9/9+(1/2)|Omega><Omega| is faithful, and its partial transpose
has a negative eigenvalue. For every faithful matrix rho and trace-preserving
conditional expectation E,

    I_E(rho)=Tr[(rho-E rho)log rho]
            =D(rho||E rho)+D(E rho||rho)>=0.

If the faithful reference is fixed by E, its logarithm contributes zero. The
exact isotropic state's production is log(10)/3. This supplies a real positive
quantum production form on a declared finite receiver. Let
L=Psi(A_geometric) tensor Id+Id tensor(I-E). These components commute, preserve
the product reference, and the second semigroup is e^-t Id+(1-e^-t)E.
For the original monotone scalar cusp caps g_N and this fixed entangled R,
rho_N=g_N R/Z_N factorizes spatially. Relative entropy and production are sums
of their spatial and matrix terms. The Theory 393 integrated spatial identity
and the smooth finite matrix identity therefore yield the integrated identity
for the limiting cusp with this nontrivial quantum component. The existing
entropy-tail and initial-layer estimates are necessary inputs, not new replay
credit. This is not the unsupplied original deck/quantum form and does not prove
an arbitrary entangled LlogL or arbitrary-ancilla-family theorem.

## Quantitative sector improved by a median comparator (34)

For X~Exp(1), compare the literal Levy measure with
nu_m(ds)=exp(-(4/3)m^2 s)/(2s)ds. Frullani and absolute Tonelli give
||nu-nu_m||TV<=E|log X-log m|. This is minimized at the median m=log2, since the
derivative with respect to log m is 2P(X<m)-1. Integration by parts gives

    E|log X-log m|=EulerGamma+log m+2E1(m).

Rigorous Arb integration of E1(m) to 180, with tail at most exp(-180)/180,
puts this quantity below 0.969 and, in particular, below 1. Thus the commuting
bounded generator perturbation has complete norm below 2, in place of 4.
The original Gamma integral estimate now gives, on |z|<=6 and
|arg z|<=3pi/8, the bound 3exp(12+pi^2*36/48)<10^10. The actual T2 kernel bound
10000 from Theory 393 is unchanged and covers the large-z region. Hence a
complete sector constant 10^10 and the inherited rotated-Laplace resolvent
constant 3*10^10 are valid on this actual geometric scalar receiver and all fixed
finite matrix amplifications. The source holomorphic-subordination hypotheses
and common spectral core remain explicit. No original E81 map follows.

## Two matched residues still fail a whole law (13)

Set alpha=5/2 and allow X=theta BetaPrime(alpha,beta). The first two time-five
Mellin residues are both matched by

    theta=3(alpha+beta)/8,
    theta^-alpha Gamma(alpha+beta)/Gamma(beta)=exp(-5c0).

The amplitude is strictly increasing in beta: its logarithmic derivative is
psi(beta+alpha)-psi(beta)-alpha/(beta+alpha)>0. Indeed trigamma(u)>1/u by its
positive series versus integral, and the resulting logarithm exceeds
alpha/(beta+alpha). Arb endpoint signs isolate the unique root
beta≈0.0719891767275, theta≈0.964495941273. Yet the candidate p=1 Mellin value
beta/((alpha-1)theta)≈0.04975945 is disjoint from the literal certified interval
[0.09402,0.10060]. Its physical left strip endpoint is -beta instead of -1/2.
The candidate's third-to-first residue ratio is
(alpha+beta)(alpha+beta+1)/(2theta^2). The literal ratio is 544/63, obtained from
C2(5)=680/9 and alpha(alpha+1)=35/4. The intervals are disjoint. These first
three poles are simple; neither the matching of two nor failure at the third
settles an unrestricted finite Fox-H representation or positive mixture.

## Compactification makes nonattainment explicit (41)

Write phi_c(u)=u/(1+(c-1)u), u=s/(1+s),v=t/(1+t). Then the nonconstant part of
the exact source objective extends continuously to the compact triangle
0<=u<=v<=1,0<=w<=1:

    F0=sum_c L(2c)[w phi_c(u)+(1-w)phi_c(v)-Psi5'(2c)]^2.

The code freshly encloses the actual Laplace values and derivatives by Arb
quadrature and explicit positive tails. Interpolation still forces the support
product P<0 in the strict interior, now in a narrow interval around -6.980514.
Thus no interior stationary point exists. All boundary strata are covered:
w=0 or 1 and u=v are the one-atom curve; u=0 is the zero-support boundary; v=1
is the infinite-support boundary. Their intersections are included.

After multiplying the one-atom derivative by its positive denominators, the
Bernstein coefficients have signs ------++. Variation one, with opposite
endpoint signs, proves a unique stationary point. Endpoint bisection isolates
it; it is the one-atom minimum. Both remaining two-dimensional compact strata
are covered by outward interval branch-and-bound with 5000 splits each. Lower
bounds use the distance of each residual interval from zero; upper bounds are
actual midpoint values. Every discarded box has a lower bound above an already
admissible value; the union of live and discarded boxes retains full coverage.

The infinite-support upper bound is strictly below both the zero-support lower
bound and the entire one-atom minimum. Therefore every compactified minimizer
lies on the infinite-support stratum, away from its one-atom intersections.
The finite positive two-atom family has no attained global minimum. Its infimum
is enclosed by [9.6727221260e-7,9.8315619191e-7] for F0 (the same omitted source
constant applies throughout). This is a global value enclosure and nonattainment
proof, not an exact or unique boundary optimizer. The Fisher/KSD variance gap
remains: a squared independent-copy mean is not a same-copy second moment.

## New beta mechanism and finite damped source Gram (14, source 28)

For independent Gamma(a),Gamma(b), a=2/7,b=5/11, set U=A/(A+B),T=A+B. The
Jacobian of (U,T)↦(UT,(1-U)T) is T, so the joint density factors into Beta(a,b)
and Gamma(a+b). Integration by parts gives
E[U(1-U)f'(U)+(a-(a+b)U)f(U)]=0. Independent gamma size-bias gives
E[U f(U)]=a/(a+b) E[f(Beta(a+1,b))]. Eight rational moment checks execute both
routes. A negative power beyond -a fails the endpoint boundary term and is
rejected. Replacing a denominator primitive while keeping T destroys the
Jacobian factorization; primitive dependencies are retained. This is one newly
frozen family, not eight training examples. Root owns policy evaluation.

On the actual time-five Thorin law, use centered damped features
h_c(x)=exp(-cx)(x-kappa(c)), with c=1/7,5/4,3. The 3x3 same-copy Gram is

    L(c+d)[kappa(c+d)^2-Psi5''(c+d)
      -(kappa(c)+kappa(d))kappa(c+d)+kappa(c)kappa(d)].

Arb integration and the explicit tails certify all leading principal minors
positive. In independent primitive copies the centered mean products are zero,
so they cannot be replaced by this nonzero same-copy Gram. The domination
s/(1+cs)<=1/c and Thorin mass 5/2 justify both shifted integrations for these
positive damping values. This supplies a finite feature envelope; it does not
admit the undamped infinite first moment, arbitrary RKHS envelopes or a physical
stream map.

## Distributional stream realization versus the prescribed dynamics (8,30,49,65)

Recursively split each interval into fractions 5/9 and 4/9. Its six-level tree
has exactly the Bernoulli4/9 cylinder masses. On the declared geometric space
([0,1],2x dx), F(x)=x^2 transports this tree to genuine positive-length physical
intervals [sqrt(l),sqrt(r)], with probability r-l. Conditioning a finite prefix
leaves unused digits independent; even and odd unused digits are disjoint
primitive streams. This is an actual measurable distributional constructor,
not the previously rejected null endpoint image. It has its own finite-prefix
stopping event. It does not intertwine the original -12 dynamics, force, or
initialized machine event.

A changed tilt proportional to 1+b0*b1 couples the two streams. The complete
16-entry rational table, carry C=floor((U+V)/4), positive mutual information,
H(V|U), and H(V|U,C) are computed from that joint table. Disjoint coordinate
labels alone do not preserve independence after tilting. For the inherited
shared-numerator Gamma DAG X=A/B,Y=A/C, shapes 3/5,11/4,13/5, the checked
covariance is a/((b-1)(c-1))>0. Declaring all three primitives independent does
not make the two ratios independent; the shared numerator must remain shared.

The supplied fixed-force shear supplies a separate dynamical test:
xdot=0, ydot=V(x), V=-x^2/4+x/2-log(1+x)/2. Its derivative is
-x^2/(2(1+x)), so V<0 on (0,1). With the explicitly declared two horizontal
cells and no wrapping before exit, every word is 1^a0^b; words 010 and 101 have
empty preimages. Short constant-word cylinders do have positive volume. Thus
this actual prescribed-force solution plus this natural partition cannot
produce arbitrary initialized symbolic histories. A new marked partition or
recurrence and the original event map remain explicit obligations. Source PDE
construction credit belongs to integral-history; this lane credits only the
new itinerary test.

## Global marked model and original marking debt (52)

For the exact all-integer reciprocal overlaps, let X=z_n-n and W=r_n-z_n^3.
Both are invariant under z_n=z_0+n, r_n=r_0+(z_0+n)^3-z_0^3. Thus
alpha_j=X^j dW, j=0..94, are global sections on the explicitly declared product
box in (W,X,Y). For its Euclidean metric and normalized uniform X in [-1,1],
their global Gram has entries 0 in odd total degree and 1/(i+j+1) otherwise.
Monic Legendre norms are 2^(2j)/((2j+1)binom(2j,j)^2)>0, so the 95x95 determinant
is their positive product, even though the pointwise span has rank 1. A direct
7x7 rational determinant is checked as well. This illustrates exactly why a
pointwise rank bound does not bound a global L2 Gram rank. These are declared
model sections, not the original 95 marking columns; no original period or
84-dimensional integral embedding is inferred. The exact dual convention,
original density/force, and global marked source map remain required.

## Actual tail factors support a changed nontrivial expectation (62)

Use the actual fifteen-step AF tail M81 producer, and iterate the same tail
construction for two successive fifteen-step blocks. In M81=M9 tensor M9 define
E_new as the three-M3-block pinching on the first M9 and identity on the second.
It has fixed dimension 27*81=2187. Tail matrix units act in the old-prefix
commutant. The actual PF density may vary across old prefix/base tags; it is
identity on each balanced tail factor. Therefore E_new preserves PF and the
nine central phase projections even when the complete PF state is nontracial.
This consumes root's corrected PF density, not the withdrawn tracial claim.
The grade expectation is identity on these same tail units and is not E_new.

The two-level declared generator 2(I-E_new,1)+5(I-E_new,2) has eigenvalues
0,2,5,7. Literal subordination gives 0,Psi(2),Psi(5),Psi(7). Since the Thorin
measure is positive, log((1+2s)(1+5s)/(1+7s))>0 implies
Psi(2)+Psi(5)>Psi(7). Hence subordinating the sum cannot be renamed a tensor
sum of the subordinate clocks. This is a state-preserving center-retaining
finite AF construction. Original geometric invariance, nontrivial original E81,
and the complete original state/core square are still absent.

## Post-producer Galois graph-domain pass (26,27)

Integral-history supplies the actual transported diagonal recurrence
C_n=diag(a_n,b_n), C_(n+1)=diag(b_n q_n^2,a_n q_n^3), where q_n=g(xi_n)/xi_n is
an Ainf unit. It verifies C_n g(T_n)=T_n C_(n+1) for the actual original T_n.
Because g(I)=I and every multiplier is a unit, this actual action is an isometry
in every uniform I-adic c0 seminorm. This uniform action is now supplied, not
reasserted as missing. The new exact check consumes its pinned output and verifies
the transported identity and central-scalar commutation independently.

For a common localized graph domain, use the I-adic *lattice gauge*, not the
trivial topology from extending the ideal I to Ainf[1/3]. The identity
(I^n:3)=I^(n-1) follows by reducing a presentation of 3a in I^n modulo 3 and using
the nonzero divisor [varpi] in Ainf/3, then dividing the remaining coefficients
by 3. Thus multiplication by 3 raises I order by exactly one and the lattice
gauge extends consistently by ||3^-k a||=3^k||a||.

Let D_rapid consist of arrays x_(h,j) such that for every N their weighted
coefficients 3^(-Nj)x_(h,j) lie in uniform c0 along h, uniformly in j, completed
in these graph seminorms. Multiplication by 3^-j maps seminorm N to seminorm N+1.
The actual G action preserves every seminorm and commutes with this multiplier.
The source13 row inverse, a sum of integral transition products against a uniform
c0 tail, is continuous in each seminorm and hence on D_rapid. It commutes with
the scalar terms. Finite cohomological width then permits a continuous total
splitting with the declared bicomplex signs. An explicit noncentral phase swap
has nonzero commutator and is rejected.

This is a declared proper graph domain. The actual full normalized Roos product
contains the point-section (1,0) at every row, which is outside c0. Therefore its
identity coordinate map into D_rapid does not exist. The actual section-to-proper-
decay map or a different nonidentity completion remains necessary, as do the
original completed tensor/total K comparison and infinite-width totalization.
Source13 effort is credited to integral-history; only the new graph composition
is counted here.

## Watched producer: stop and restart on the actual density-conjugated baker

After the earlier distributional and shear tests, integral-history supplied a
new positive-volume producer on the actual stated cube density
45(1-u^2)(1-z^2)^2/128, using its exact polynomial CDFs and a generalized baker.
This is a changed piecewise diffeomorphic map; it is not the prescribed smooth
force flow. The analytic post-pass consumes its pinned physical cylinder and
asymmetric child, rather than replaying the independent model above.

Inside the supplied future prefix, the remaining CDF coordinate is uniform on
[0,1]; the new child restricts it to [0,2/3]. With bit 1 the lower branch of
length 4/9, the next-bit probability is therefore 2/3, not 4/9. Intersecting all
four-bit weighted cylinders with [0,2/3] gives the complete rational joint table
for the two interleaved two-bit streams. Its mutual information is positive;
the saved conditional entropies use its actual carry map. The original biased
IID statement cannot be applied immediately after this non-cylinder cut.

There is, however, a new exact restart. Read until the weighted cylinder is
wholly below or wholly above 2/3. On the accepted child the stopping time T is
finite almost surely. At depth n at most one cylinder remains unresolved, with
length at most (5/9)^n. Thus conditional survival of the decision procedure is
at most (3/2)(5/9)^n, and E[T|accepted]<=27/8. On each accepted stopping cylinder,
the remaining Bernoulli4/9 tail is independent of the stopped prefix. Summing
over the countable stopping cylinders proves this same independence conditioned
on acceptance, without adding randomness. Three disjoint streams after T can
therefore supply Gamma primitives A,B,C, with A deliberately reused in A/B,A/C.

This answers an actual changed physical-distribution interface under its declared
baker and event. It does not supply the original smooth-force semiconjugacy,
clock/tag macro compatibility, or native random port. Integral-history owns the
positive-volume CDF/baker source implementation; this lane counts only the new
conditional joint-law and stopping-restart implementation. Both are retained as
separate change events in the packet.
