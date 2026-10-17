# Theory429 analytic receiver constructions

This advisory lane preserves the 25 inherited tests and every original
completion predicate. The current428 atlas and October corpus were queried
before the proposal freeze. Eight mathematical families are shared among the
tests; consumer joins receive no independent mathematical or execution credit.
All claims below require root adjudication. No native grammar or Lean proof is
claimed. The current429 root/peer donors are separate inputs, with their own
receiver and review boundaries.

## Actual beta periods: fourth-order retained-detail error

Keep the actual selected octic scalar period
J_k(t)=E_nu[(1+t u)^(-a)], a=1/8, nu=Beta(k/8,5/8), k=1,2, t>0.
The earlier scaled holomorphic form, closed two-sheet radial cycle, beta/Gamma
normalization and principal real branch remain unchanged. Put f=(1+tu)^(-a),
b=-a u/(1+tu). Thus J'=<b,f>_nu. Uniform Cantor masses do not equal nu.

The previous conditional expectation retained one constant per dyadic cell.
Now retain constants AND first moments, using the orthogonal projection P1 onto
piecewise affine functions in L2(nu). On each cell [l,r], its Gram matrix is
[[m0,m1],[m1,m2]], m_j=integral_cell u^j dnu. It is strictly positive definite
because nu has positive density in every nondegenerate open cell. The projected
pairing is (f0,f1)G^(-1)(b0,b1)^T, with actual weighted moments, not an
unweighted interpolation. Orthogonality gives the exact identity

    J' - <P1 b,P1 f> = <(I-P1)b,(I-P1)f>.

A centered first-order Taylor polynomial on a cell of width h has pointwise
remainder at most sup|g''| h^2/8. Orthogonal projection is the best L2
approximation, so the product of the two residual norms is bounded by

    nu(cell) h^4 sup|b''| sup|f''| / 64
      <= nu(cell) a^2(a+1)t^3 h^4/[32(1+t l)^(a+5)].

Here b''=2at/(1+tu)^3 and f''=a(a+1)t^2/(1+tu)^(a+2).
Summing dyadic cells gives

    |J'-<P1b,P1f>| <= 9 t^3 16^(-n)/16384.

No sign for the second-order residual is assumed. The new projected pairing
strictly exceeds the old constant projection: their cell difference is the
product of the two strictly negative covariances with u divided by Var(u).
The implementations evaluate every Gram matrix and moment with ball arithmetic,
then compare the residual to an independent hypergeometric derivative.
Integrating the uniform bound on 0<t<=T over an interval of length L gives
L*9*T^3*16^(-n)/16384, in addition to initial-value and numerical integration
errors. This is a real controlled-continuation operand for the selected period.
It does not identify its observer with a geometric Gauss–Manin operator.

The fresh 2609.39171 mechanism is cellwise oscillation control (source lines
520–540). Its spherical equal-area theorem is not applicable to beta weights;
the estimate above rebuilds the strategy with the actual measure, derivative
bounds and local linear spaces. This is one source adaptation, not a claim that
that paper already proved this octic result.

There is also a useful negative comparison. The Euler cover
Y^8=u^k(1-u)^5/(1+tu) has valuations(k,5,-1,-k-4) and genus7 for k1, genus6
for k2 by Riemann–Hurwitz. The actual C_s quotient supplied in428 has genus3
for k1 and genus5 for k2. A nonconstant morphism from the k2 Euler cover to
that genus5 quotient would have degree at most10/8, hence degree1, which would
force equal genus. Such a morphism is impossible. A correspondence, a common
cover, a shared Jacobian factor or another map direction remains available.
This is not a no-correspondence result. The original24/Pham and integral
markings still require actual comparison maps.

## Noncentral bounded positive form-domain entropy

Let M=M81 tensor R_UHF tensor N, N any finite tracial von Neumann algebra.
Use its finite trace tau and sigma=81 diag(pi) tensor1. The original positive
Schrodinger generator is A*=Gamma+B*, where Gamma is the scalar tail generator
with eigenvalues lambda_n=psi(16^n) and B* is the bounded head/DX part. Gamma
has an expectation expansion

    Gamma = sum_(j>=0) c_j (I-E_j), c_j>=0,

where E_j retains the entire head, the first j qubits AND ALL of N, and the
coefficients are successive differences of the increasing lambda_n. There is
no finite-dimensional exhaustion assumption on N. Sigma is fixed by every
E_j. The closed quadratic form is
E_Gamma(r)=sum_j c_j ||r-E_jr||_2^2.

Suppose tau(r)=1 and m sigma<=r<=M sigma, with E_Gamma(r)<infinity. This is
strictly broader than the old L2 generator domain. Since the finite head
reference has scalar lower and upper bounds, write a1<=r<=b1 for fixed
0<a<b. Define

    P_Gamma(r)=sum_j c_j tau[(r-E_jr)(log r-log E_jr)].

Each term is nonnegative. The resolvent formula for log gives the exact
Hilbert-space Hessian bounds

    ||X-Y||_2^2/b <= tau[(X-Y)(log X-log Y)]
                        <= ||X-Y||_2^2/a

whenever a1<=X,Y<=b1. Indeed integrate Dlog along the line segment and then
use the positive L_X R_X resolvent quadratic form; the endpoints need not
commute. Therefore E_Gamma/b<=P_Gamma<=E_Gamma/a. The identity replacing
log E_jr by log sigma in the Gamma contribution follows because the difference
is in the range of E_j and E_j is tau-self-adjoint.

The bounded contribution is P_B(r)=tau[B*r(log r-log sigma)]. It is finite
and continuous in L2 on this bounded positive interval. The actual full QMS
preserves m sigma<=r_t<=M sigma and commutes with E_j. Its head/DX factor has
uniformly bounded L2 norm on compact time intervals (the head space is finite,
DX is bounded, and the ancillary algebra is unchanged). Thus r_t is continuous
in the Gamma form norm and its tail form energies are dominated by a constant
times those of r_0. The same bounds make the series defining P_Gamma uniformly
convergent after discarding an arbitrarily small tail. Its finite partial sums
are continuous by the log resolvent inequality. Hence P=P_Gamma+P_B is
continuous, including at t=0.

Approximate by E_n r. These are in the Gamma operator domain, keep the full
ancilla and satisfy the old428 core theorem. The Gamma productions converge
by the just established form bounds; B* contributions converge in L2; entropy
converges by bounded functional calculus. Passing to the integrated core
identity proves

    D(r_t||sigma)=D(r_0||sigma)-integral_0^t P(r_s)ds,
    d/dt D(r_t||sigma)=-P(r_t).

This is a canonical form-domain production, not the undefined expression
<A*r,log r> when r is outside Dom(A*). No maximal unbounded/logarithm-domain
claim is made.

For a concrete strict extension choose unequal PF weights i,j, a tracezero
ancillary symmetry v, and

    r=sigma+epsilon sqrt(pi_i*pi_j)(Eij+Eji)
                        tensor sum_(n>=1) n^(-3/2) Z_n tensor v.

The head trace normalization is converted consistently. Since sum n^(-3/2)<3,
0<epsilon<=1/8 gives (1-3epsilon)sigma<=r<=(1+3epsilon)sigma. Every summand
is an exact original eigenoperator with eigenvalue
psi(16^n)+(Gii+Gjj)/2+(Di-Dj)^2/2+2DiDj*2^(-n).
The eigenvalues are comparable to n: in the original positive Thorin integral,
a compact y interval gives a linear lower bound in n, and
log(1+3*16^n/(4y^2))<=n log16+log(1+3/(4y^2)) gives a linear upper bound.
Consequently sum lambda_n/n^3 converges while sum lambda_n^2/n^3 diverges.
This noncentral bounded density belongs to the form domain and not the L2
operator domain. Finite-cutoff entropy and production are computed over all
2^N actual sign sectors, with changed unequal head pairs and epsilon controls.

The new trace-power companion addresses the source's mass-change guard.
For the actual full trace-one PF density rho and a noncommuting2x2 block M,
put rho_t=(rho+t bb*)/(1+t beta), beta=||b||^2. The source2609.28447 increment
inequality immediately yields

    Tr(rho_t^p) >= [Tr(rho^p)+(m+t alpha^2)^p-m^p]/(1+t beta)^p.

Both changed examples verify the matrix order premise and strict bound.
Trace is preserved, but the conditional head marginal is changed. It is still
not an NPT quotient derivative, a preserved-reference deformation or a theorem
that entropy improves. That exact missing producer remains in the backlog.

## The cable needs memory beyond every signed orthant

The actual degree-one full cable form has vertex term
(sum_incident sign(v,e) f_e(v))^2, with eight incident traces at each vertex.
Conjugating an edgewise positive cone by arbitrary constant edge signs merely
changes each of the eight incidence signs. Among eight signs at least twelve
unordered pairs have equal sign: the minimum is C(4,2)+C(4,2)=12. Disjoint
positive endpoint hats on any such pair have strictly positive cross form,
contradicting semigroup positivity in that orthant. Equivalently, the three
pair-sign products around any local triangle multiply to+1, while three
nonpositive offdiagonal signs would multiply to-1. Every edgewise signed
orthant fails. Scalar shifts and positive multiplication still cannot repair
these disjoint cross terms. This does not exclude arbitrary nonorthant cones.

The constructive alternative retains hidden coordinates. On the literal324
edges, restrict the actual form to edgewise constants. In the unnormalized
constant basis,

    M=diag(ell_e), K=B^T B+diag(v_e),
    v_e=integral_0^ell W = ell/4-(1-1/(1+ell))/4 >0.

B is the literal81-by324 incidence and ell the existing three edge lengths.
This is a full324-dimensional Galerkin form, not an invariant subspace of the
full operator: constants need not satisfy its derivative/flux boundary domain.
Retain P, the four outgoing edges of a caller-specified vertex, and Q its320
complement. Exact Schur elimination gives

    [(K+sM)^(-1)]_PP
      =[K_PP+sM_P-K_PQ(K_QQ+sM_Q)^(-1)K_QP]^(-1).

Woodbury reduces both rational inverses to the literal81-dimensional vertex
matrices; all identities are checked over Q. Discarding the Schur term gives
a different resolvent, with a positive definite tested difference. In time,
eliminating Q yields

 M_P x'=-K_PP x+integral_0^t K_PQ exp[-M_Q^-1 K_QQ(t-u)]
                         M_Q^-1 K_QP x(u)du
                     -K_PQ exp[-M_Q^-1 K_QQ t] y0.

The memory kernel at0 is nonzero. This exhibits both the omitted initial data
and a genuine time-dependent memory term. The source2609.33329 scalar-pivot
strategy is used as linear algebra; no Morse theorem or differential-square-
zero assertion is transported to K. Full-cable convergence, Work2 energy/state
intertwining, a PF Markov receiver and the physical clock remain separate.

## Actual Gamma density and its selection-score threshold

The exact original Thorin law is
L(s)=exp[-alpha E log(1+3s/(4E^2))], E exponential of mean1.
The Gamma–Dirichlet representation from James–Roynette–Yor (equations33–38,
PDF pages11–12) supplies X=G_alpha M, with independent G_alpha and the actual
Dirichlet mean M of the marks3/(4E^2). Therefore X has positive smooth density

    f(x)=x^(alpha-1)/Gamma(alpha) E[M^(-alpha) exp(-x/M)], x>0.

On every compact positive x interval, every differentiated integrand is
bounded by a constant since y^q exp(-x y) is bounded for y=1/M. Thus ordinary
differentiation and the density-score formula are legitimate without assuming
negative moments of all orders. In particular
f'/f=(alpha-1)/x-E_x[1/M] under the tilted mixing law.

The exact negative alpha moment is obtained directly from the transform:
(1+sM)^(-alpha) and monotone convergence give
E[M^(-alpha)]=lim s^alpha L(s). Subtract log s inside the original exponent;
E|log(3/(4E^2))| is finite, and an integrable logarithmic dominator justifies
passage to the limit. Hence

    C=E[M^(-alpha)]=(3/4)^(-alpha) exp(-2alpha EulerGamma).

This also proves f(x)~C x^(alpha-1)/Gamma(alpha) as x downarrow0, by dominated
convergence, agreeing with the source's finite-Thorin-mass density statement.

Under actual Gamma(a) selection, f_sel(x)=P(a,x)f(x)/N_a(0). Consequently the
new score contribution is exactly

    chi_a(x)=d_x log P(a,x)=x^(a-1)exp(-x)/(Gamma(a)P(a,x)).

For0<a<=1 it is positive and strictly decreasing, since
chi'=chi[(a-1)/x-1-chi]<0. Direct integral bounds give
 a exp(-x)/x<chi<a/x. The service evaluates P by its positive series with a
signed geometric tail, so chi and chi' have certified intervals. No numerical
base-density inversion is needed to compute this exact added score term.

Near0, P(a,x)~x^a/Gamma(a+1), chi~a/x, and
f_sel~C x^(alpha+a-1)/(Gamma(alpha)Gamma(a+1)N_a(0)). It follows that
E_sel[chi_a(X)^2] is finite iff alpha+a>2. Equality gives logarithmic
divergence. For x>=1 the term chi is bounded, so no tail moment hypothesis
is needed. This is a sharp actual-law local Fisher-observer guard, not a full
original81 Fisher matrix or whole complex Fox–H inversion.

## A genuine higher-Witt detector on the changed thickness

Use the absolute p-typical de Rham–Witt complex with p=3. The original ring map
F3[t,e]/e10 -> F3[t,d]/d27 sends e to d3 and kills e9; the previous universal
all-map obstruction at thickness27 remains proved.

For N=28,29,30 the same map is valid and u=1+d27 survives. Since
u=(1+d)^27, functorial Teichmuller multiplicativity gives

    dlog_n[u]=27 dlog_n[1+d].

It is zero at n<=3 because the Witt complex in length n is killed by3^n.
To prove nonzero at n=4, map the ordinary complex to the LOG complex of the
prelog ring (F3[d]/dN,N0), with1 mapped to d. No injectivity of this map is
assumed: it suffices to produce a nonzero image.

Geisser–Hesselholt's explicit polynomial log decomposition (Appendix A.1) has
an integer-weight-one component b_0,1 [d]dlog d with coefficient W_n(F3).
Proposition A.1.1 says truncation kills its coefficient filtration Fil^v exactly
when3^v*1>=N. For28<=N<=30 this component is Z/81 at length4; atN27 it is
Z/27. Restriction to length1 identifies the coefficient of dlog[1+d] modulo3
with that of d/(1+d)dlog d, namely1. Therefore multiplication by27 produces
coefficient27 mod81, which is nonzero. This proves the ordinary class is
nonzero at length4, without assuming singular Verschiebung injectivity.
At every length n>=4 restriction to length4 proves nonzero again.

More generally, 1+d27 h(t)^27=(1+d h(t))^27, and specializing t to1 with
h(1)=c nonzero gives coefficient27c mod81. The service requires this actual
root family and its nonzero specialization. It tests N27/N28–30 and lengths
on both sides of4. It does not compute all singular F,V,R,d kernels.
Coefficients g(t) that are not cubes can already contribute an ordinary dt
component d27 g'(t)dt; the old zero-ordinary-differential remark is applied
only to the displayed root family, never to arbitrary g.

For comparison, in the source A=e10 the constant unit1+e9 first has its
weight-one detector at length3: 9dlog[1+e] has coefficient9 mod27. Its target
at N28 first appears at length4. Thus a surviving unit does not imply every
finite-length dlog transition is injective. Actual crystalline/Nygaard,
original95/polarization and solid tensor-limit maps remain unprovided.

## All twelve paths share one common-time kinematic flow

Write the actual initialized planar points in coordinates(r=1+x,y), and
z_i(t)=a_i+t(b_i-a_i),0<=t<=1, i=1,...,12. For every one of the66 pairs,
||z_i-z_j||^2 is a rational quadratic; its exact minimum on[0,1] is positive.
This supplies uniform noncollision, including the nearly coincident historical
points. All r_i stay positive. Let v_i=b_i-a_i and

 Phi_i(t,z)=product_(j!=i)(||z-z_j(t)||^2/||z_i(t)-z_j(t)||^2)^2,
 psi(t,r,y)=sum_i r_i(t)[v_i,r(y-y_i(t))-v_i,y(r-r_i(t))] Phi_i(t,r,y).

This rational-in-time, polynomial-in-space expression is analytic on a common
neighborhood of the paths. The spatial polynomial degree is45. At node i the
basis factor is1; at every other node its value and first derivatives vanish.
The linear factor vanishes at its own node. Therefore
u=(psi_y/r,-psi_r/r) has u(t,z_i(t))=v_i for all t. Mixed partials prove
 div(r u)=0 exactly. ODE uniqueness makes every z_i a trajectory of this ONE
field on the SAME time interval. All48 node/time first-jet checks are exact;
the product proof covers all times, not just those checks.

This is a constructive relaxation of the physical problem: time dependence
is allowed. The original stationary forced Navier–Stokes/CK equation, its
pressure and boundary conditions, third coordinate and physical iid recorder
clock are still obligations. The previous stationary ten-line CK data are not
replaced or called a common-time solution. The earlier expansion49 and exact
weighted Jacobian r_initial/r_final remain necessary and compatible with this
new kinematic flow.

## Elementary log/power arithmetic under retained random precision

For a positive dyadic U<1, write U=2^(-k)m,1<=m<2. DLMF4.6.4 gives
log m=2 sum_(j>=0) z^(2j+1)/(2j+1), z=(m-1)/(m+1)<=1/3.
The omitted tail after N terms is bounded by
2 z^(2N+1)/[(2N+1)(1-z^2)]<=9/(4*3^(2N+1)). Apply the same series to log2.
Choosing N with(k+1)9/(4*3^(2N+1))<=2^(-j) gives a rational enclosure for
log U. N is O(j+log(k+1)), and k is at most the input bitlength.
A common denominator divides b^(2N+1) product_(i<N)(2i+1), so intermediate
integer sizes are polynomial in input bitlength and N. The service reports
actual rational operations and largest integer sizes; it does not call a
floating logarithm as an exact comparison.

For U^theta, theta in a fixed positive rational compact interval, apply the
log enclosure and exp(-x). Reduce x=2^k y,0<=y<=1; the alternating Taylor
error is at most1/(N+1)!. Repeated squaring has Lipschitz factor at most2^k
on[0,1], so2^k/(N+1)! controls the final error. Since2^k<=2max(1,x), the
numerator/denominator growth and number of rational operations are polynomial
in precision, retained input length and E=-log U. The implementation propagates
both endpoints and verifies the final requested width.

The previous reciprocal-prefix bound is polynomial in j,E,log^+(1/E).
For E exponential, both E and log^+(1/E) have exponentially decaying tails,
hence all polynomial moments. The same envelope controls the added precision
needed by U^theta on a fixed theta interval. Thus these elementary arithmetic
ports have finite second cost moments of polynomial growth in j. Applying
Cauchy–Schwarz to the existing geometrically decaying stopping tail gives finite
expected stopped elementary cost; stopping and cost need not be independent.
Gamma-CDF comparisons near random boundaries, full inverse Gamma/Beta acceptance
complexity, native unbounded execution and the physical clock remain distinct.

## A global bound and a new strict-NPT construction

Keep exactly q=2/5 and lambda=17/10 on M27 directsum M27. Let D dephase the
27 coordinates in each corner, R reset the two corners to(qS,(1-q)S),
S=rho0+rho1, and E=DR=RD. These are the original commuting reference-preserving
expectations (R is stated in Schrodinger variance). For every faithful state,

 H_E=D(rho||E rho)
    =D(rho||D rho)+D(D rho||D R rho)
    <=D(rho||D rho)+D(rho||R rho)

by the conditional chain rule and data processing. Each expectation generator
has production equal to the forward plus reverse relative entropy. Therefore

 EP=lambda EP_D+EP_R >= min(lambda,1) H_E = H_E.

The proof survives every finite matrix amplification; with finite tracial
ancillas the same trace argument applies on bounded faithful densities. In the
source convention EP>=2alpha D_E, this gives alpha_complete>=1/2 for this
receiver. This is nonsharp and has no PPT/NPT hypothesis. It is not a theorem
about a silently enlarged original spatial or unrestrictedM54 generator.

To stress the global search beyond the inherited local basin, construct fresh
rational positive states. In corner0, use diagonal weights1/10 at0,10;2 at1,9;
1 elsewhere, and coherence c at(1,9). Normalize that corner to mass w. In
corner1 use diagonal weights2 at9 and1 elsewhere, coherence1/5 at(1,9), and
normalize to mass1-w. For1/8<=c<=3/2,1/4<=w<=3/4, both states are strictly
positive, while the first partial transpose has determinant proportional to
1/100-c^2<0 on coordinates0,10. This is the actual M9|M3 split.
The service recomputes the FULL conditional marginal E rho and the quotient.
The first c=1,w=1/2 example gives about2.49706, already below the previous
428 boundary value2.62833. A bounded parameter scan explores further changed
instances; its exact best request and certified evaluation are retained.
No stationarity, global optimum, sharp constant or unseen bipartition claim
follows from this improved upper witness.
