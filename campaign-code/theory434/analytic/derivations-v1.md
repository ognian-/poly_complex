# Theory434 analytic receiver proofs and authority boundaries

Baseline is 5ba358b90c2a579fc842c9b36ede735048813032. All results below are
advisory until receiver-local root review. `automatic_promotions=0`. No Lean
proof or native grammar construction is claimed. The 25 full materialized tests,
including their original guards, completed operands and consumer pointers, are
preserved in materialized-tests-v1.json. A new bounded facet does not close a
compound test or its broader parent.

## Complete three-halves physical branch obstruction

Use the literal `curl` from Theory424: density r, viscosity1, force(0,r−1),
stationary stream psi=A(r)y²+B(r)y+C(r), r>0. Theory433 proved that nonzero
pure-power A=a r^p forces p=0 or3/2, and excluded the constant-leading branch.
The new work resolves every irrational B mixture in the p=3/2 branch.

Write pminus=(17−sqrt313)/8, pplus=(17+sqrt313)/8 and
P={0,3/2,pminus,pplus}. The y² coefficient forces
32r³B'''−88r²B''+40rB'+18B+9=0, so B is a linear combination of the
four powers in P, with constant coefficient−1/2. The y coefficient, multiplied
by its nonzero scalar denominator, is

    4a r⁵ C'''−8a r⁴ C''+5a r³ C'
    −4a²r^(11/2)−2r^(9/2)B''''
    +2r^(7/2)(BB'''−B'B''+B''')
    −4r^(5/2)(BB''+B'')+4r^(3/2)(BB'+B')=0.

The homogeneous C Euler roots are 0,3/2,7/2. Since the C operator sends
r^q to a q(4q²−20q+21)r^(q+2), every forced C solution has generalized
power support inside

    Q={0,3/2,7/2} union(P−3/2) union(P+P−3/2).

At resonances powers multiply polynomials in log r; this changes no exponent.
This statement includes all homogeneous constants and all mixed forcing terms.
There are no further solutions of this constant-coefficient Euler equation.

The constant curl coefficient is

    a r^(−1/2)(B+2)+C''''−1
    −r^(−1)(B+1)C'''+r^(−1)B''C'
    +2r^(−2)(B+1)C''−2r^(−3)(B+1)C'.

All its terms except−1 have generalized exponents in
(P−1/2) union(Q−4) union(P+Q−4). Exact arithmetic in Q(sqrt313) checks
that this set (24 distinct elements, using the harmless overapproximation of
Q) does not contain0. Distinct real powers times log-polynomials are linearly
independent on every positive open interval: put r=exp x and apply the
constant-coefficient annihilator for their distinct exponential frequencies.
Therefore−1 cannot cancel. Every p=3/2 branch fails, with arbitrary values of
all three B-mode amplitudes and all C homogeneous constants. Combined with
the inherited constant-leading proof this excludes every nonzero pure-power
quadratic leading coefficient. General non-power A, higher-y streams, local
kinematic solutions, pressure/boundary/global continuation, all12 actual
common-time endpoints and the physical iid clock remain separate obligations.
`physical_probe_v1.py` rebuilds the literal curl, prints the coefficients and
checks the full exponent-support obstruction, including logarithmic resonances.

## Actual PF81 residual conditioner

The literal head has stationary pi in Q(sqrt1609), and
G=(I−E1)+(3/2)(I−E2), where E1 conditions on i>=40 and E2 on i modulo3.
Both are orthogonal projections in L²(pi). Their common fixed space consists
of constants. The first range has dimension2 and the second dimension3.
On the centered first range put u=1_[i<40]−M, M=sum_[i<40]pi_i, and
c²=||E2u||²/||u||². The executed calculation gives 0<c²<1.
The principal-angle plane has G eigenvalues

    lambda±=(5/2±sqrt(1/4+6c²))/2.

The remaining centered E2 direction has eigenvalue1, and the orthogonal
complement of the sum of the two ranges has dimension77 and eigenvalue5/2.
The code independently checks the full81-column annihilating polynomial
G(G−1)(G−5/2)(G²−(5/2)G+(3/2)(1−c²))=0.
The multiplicities above follow from projection dimensions and c strictly
between0 and1, rather than from approximate eigenvalue clustering. Thus on
mean-zero vectors the exact inverse norm is1/lambda_minus. A residual/state
error parallel to the lambda_minus eigendirection attains the bound, and the
unconditioned coefficient1 is false. This executes the source2610.12017
trace-constrained residual mechanism on the actual classical head. It is not
a conditioner for the unbounded quantum/UHF receiver, where other spectrum
and trace constraints must still be checked.

## Actual head commutators and a noncentral production domain

Let q_ij=−G_ij for i!=j, q_ii=0, sigma=diag pi, and
V_ji=sqrt(q_ij)E_ji. The actual Heisenberg generator is

    L(x)=sum_ij (1/2{V_ji*V_ji,x}−V_ji*x V_ji).

It acts by G on diagonals and by(G_ii+G_jj)/2 on off-diagonal matrix units.
Detailed balance pi_i q_ij=pi_j q_ji makes it GNS symmetric and modular
commuting. The actual matrix commutator derivation

    delta(x)=([V_ji,x]/sqrt2)_ij

into the direct sum of weighted Hilbert spaces satisfies the genuine Leibniz
identity. Invariance of sigma and expansion of the commutators give
||delta x||²=Re Tr(sigma x*Lx). The code checks this identity exactly on three
changed sparse noncentral matrices; these checks supplement the all-matrix
algebraic identity. For theta(x)=sigma^(1/4)x sigma^(−1/4), modular commutation
and cyclicity give

    ||delta(theta x)||²=Tr(sigma^(1/2)x* sigma^(1/2)Lx).

This is an explicit realization of the actual finite KMS form. The pulled-back
map has theta-twisted Leibniz. It is not automatically a self-dual
*-correspondence satisfying all(i)–(v) of source2610.09678 Theorem char_bdd:
constructing its J, modular group, total bimodule and source Leibniz on standard
L² remains an explicit residual. A square-root factorization alone does not
prove those conditions.

Here is a larger genuinely noncentral, closed sufficient production domain.
Take the actual finite UHF cylinder at Haar level2n in each block of the
finite tracial ancilla with weights2^−n. Let L_n* be the density generator
and sigma_n its fixed reference; retain the same named conditional marginal
when that extra constraint is imposed. Prescribe numbers
0<m_n<=1<=M_n with sum_n 2^−n log M_n finite, and c_n=max(|log m_n|,|log M_n|)>0. Consider the state slice

    m_n sigma_n <= rho_n <= M_n sigma_n,
    sum_n 2^−n (||rho_n||_1+c_n||L_n* rho_n||_1)<infinity.

The direct sum of finite generator graph spaces with these weights is Banach;
the fixed-envelope positive normalized state slice, with any prescribed
closed conditional-marginal equalities, is closed. Operator monotonicity gives

    log m_n I <= log rho_n−log sigma_n <= log M_n I.

Consequently the actual production is bounded in absolute value by
c_n||L_n* rho_n||_1, a summable scalar dominant. It is not enough that rho<=2sigma.
Finite-dimensional logarithms converge under fixed-envelope block convergence.
If a sequence converges in the weighted graph norm, split the production
difference into the generator difference paired with the bounded logarithm,
and L_n*rho_n paired with the logarithm difference. The first term tends to0
by the weighted norm. The second tends to0 blockwise and is dominated by
2c_n||L_n*rho_n||_1. Dominated convergence proves continuity on this closed
slice. In particular fixed-reference regularizations
rho_delta=(1−delta)rho+delta sigma converge in production. They preserve the
same conditional marginal. Along the actual semigroup the order envelope
persists and ||L_n*P_t rho_n||_1<=||L_n*rho_n||_1, so the same dominant
justifies the initial right entropy derivative and its finite value.

This domain is substantial beyond one coherence family. On the literal
cylinders the positive Gamma-Haar generator is a sum of differences from
conditional expectations, with L1 norm at most2psi(16^n). The matrix-unit head
has norm at most2 max G_ii, and the bounded DX double commutator has norm at
most8. Hence ||L_n*||_1->1<=2psi(16^n)+2max G_ii+8=O(n).
With m_n=exp(−n²), M_n=2, every arbitrary noncentral cylinder density satisfying
these envelopes lies in the domain, since sum2^−n O(n³)<infinity. This includes
multiple coherences and varying eigenspaces. The old double-exponential near-
kernel family has no such dominant; its infinite production remains valid.
This is a sufficient weighted graph-log domain, not the maximal logarithmic
form domain, not a claimed Orlicz identification, and not a nontracial/typeIII
extension. Source2610.16499 supplied the dominated-convergence investigation;
the actual dominant is constructed here. Source2610.08032 additionally requires
a trace-preserving group action and regular transferred operator. The actual
dissipative semigroup is not a group of automorphisms; no group dilation or
Orlicz-transferred operator has been supplied.

## Original PF weights reached by an explicit stochastic observer

For selected shape1 the actual selected Gamma-Thorin density is proportional
to(1−exp(−x))f_alpha(x). Put L(s)=exp(−alpha psi(s)),
N=1−L(1), and h=(L(1)−L(2))/N. These are the actual normalizer and selected
Laplace moment E exp(−X), not a substituted exponential law. Let
v_i=1 on the first40 indices and−M/(1−M) on the remaining41; sum pi_i v_i=0.
For g(x)=exp(−max(x,0)) and sufficiently small positive epsilon define

    K_i(x)=pi_i[1+epsilon v_i(g(x)−h)].

The script certifies a strictly positive lower bound for every factor and
checks row sum1 exactly. Thus K is an actual81-outcome stochastic state map.
At location theta0=0 it sends the selected law to exactly the original pi.
For the translated source X+theta, dominated differentiation (X>0 a.s.) gives
p_i'(0)=−epsilon pi_i v_i h, and

    I_out=epsilon² h² sum_i pi_i v_i²>0.

Two changed actual alpha/epsilon choices have ball-certified constants.
The source full Fisher is finite because alpha+selection_shape>2. The
conditional-score identity gives I_out=E[E(score|Y)²]. Strict positivity of
every K_i on the full continuous support and the nonconstant analytic source
score imply positive conditional variance in each outcome, so I_out<I_source.
This is an explicit information-losing state observer with a nonzero tangent.
For its commuting outputs source2610.11021 metrics d_t all reduce to Hellinger;
locally d_t²=I_out dtheta²/8. The noncommutative order-three theorem is not
needed for that abelian reduction. No original geometric coordinate identities,
full80-dimensional tangent, PF dynamics intertwiner, RKHS matrix or physical
clock are supplied. Other selection shapes and full Fox-H continuation remain.

## NPT bound with unequal diagonals and many bipartite coherences

Retain the actual M27 direct-sum M27 dephasing/reset generator, dephasing17/10,
reset1 and q=2/5. Choose any faithful common diagonal matrix D, and any
Hermitian B0,B1 for which A_i=D+B_i>0 and there is a diagonal involution J
commuting with D and satisfying J B_i J=−B_i (one common bipartition suffices;
the proof also works with a separately chosen bipartition in each corner).
Tr A_i=Tr D=1. Corners need not commute, share their coherence graph, have
one pair, or have equal active diagonal entries. Let rho=(w A0,(1−w)A1).
The exact conditional reference remains(qD,(1−q)D).

For a fixed B define H(t)=Tr[(D+tB)log(D+tB)]−Tr[Dlog D]. The trace-zero
B condition and the resolvent integral for xlog x give

    H(t)=integral_0^infinity s Tr[(D+tB+s)^−1−(D+s)^−1] ds.

Put Y=(D+s)^−1 and X=Y^(1/2) B Y^(1/2). The grading anticommutes with X,
commutes with Y, and annihilates traces of odd powers. Moreover D±B>0,
so ||X||<1 uniformly for s>=0. Expanding the inverse gives

    H(t)=sum_[k>=1] t^(2k) integral_0^infinity s Tr[Y X^(2k)] ds.

Every coefficient is nonnegative since Y>0 and X^(2k)>=0. The expansion and
its derivative converge at t=1 because the finite-dimensional faithful state
has a strict spectral gap from zero. Thus H'(1)>=2H(1). This is precisely
EP_dephase>=2D_quantum, including arbitrary unequal D and many coherences.
The reset production is D(rho||Rrho)+D(Rrho||rho). It equals this symmetric
relative entropy because Rrho and the conditional reference have the same
corner-independent quantum part: the extra pairing of rho−Rrho with
log(Rrho)−log(reference) vanishes on summing the corners. Data processing by
corner trace gives EP_reset>=P_classical(w). Entropy decomposes into
D_classical+D_quantum. The inherited exact classical minimum R_min<2 then
implies

    EP >= R_min D_classical+(17/5)D_quantum >= R_min D_total.

The inherited strict-NPT approaching family lies inside this enlarged family,
so its strict-NPT infimum remains R_min. New changed probes use active indices
{1,2,9,18}, unequal diagonal entries and the complete bipartite four-edge graph.
Partial transpose in the first tensor factor moves coherence(1,9) to(10,0);
the displayed exact2x2 minor is negative, certifying strictNPT. Full entropy
and production probes use70-digit eigenvalue arithmetic and are labelled
numerical; the all-family proof above supplies mathematical authority.
A triangle of coherences has no such grading; cubic coefficients can survive,
so this proof does not cover nonbipartite graphs, differing corner diagonals,
fullM54 cross-corner coherences or the unrestricted conditional optimum.

## Quantitative actual cable Galerkin resolvent estimate

Retain all324 actual edge lengths and the actual signed-incidence Robin form

    a(u)=sum_edges integral(|u'|²+W|u|²)+||B gamma(u)||²,
    V=directsum H1, W=1/4−1/[4(1+x)²].

This is not the standard positive Kirchhoff heat form. The inherited ordinary-
cone obstruction is not replayed as new work. Let R_s=(Hplus+s)^−1, s>0,
and use continuous edgewiseP1 spaces with independent endpoint values and exact
potential integrals. For u=R_s f, coercivity gives ||u||<=||f||/s.
The interior differential equation gives u''=(W+s)u−f and therefore
||u''||<=C2||f||, C2=2+1/(4s). Nodal interpolation preserves every endpoint
trace, so the entire nonlocal boundary energy of u−Iu vanishes. One-dimensional
Poincare inequalities on each mesh cell give

    ||u'−(Iu)'||<=hmax/pi ||u''||,
    ||u−Iu||<=hmax²/pi² ||u''||.

Hence ||u−Iu||_(a+s)<=A_h C2||f||, where
A_h²=hmax²/pi²+(s+1/4)hmax4/pi4. Galerkin orthogonality and Cea give the
same energy bound for e=u−u_h. For z=R_s e the same interpolation bound gives

    ||e||²=(a+s)(e,z−Iz)<=||e||_(a+s) A_h C2||e||,

so ||R_s−iR_sh P_h||<=A_h² C2². Finite retained projections have norm1 and
inherit this operator bound. This advances430 strong resolvent convergence to
an explicitO(h²) actual full-space rate. The displayed bound uses exactW.
Cellwise constant upper/lowerW approximations add an inheritedO(h) error and
cannot preserve the totalO(h²) claim. Source2610.02983 transfer still needs a
continuous cable observation inequality, weighted space-time errors and
full-load discrete compatibility. Unweighted resolvent approximation supplies
only one prerequisite. No Carleman h^−4/5 scaling, endpoint asymptotic,
time-domain derivative/memory rate, positive cone or PF/Work2 clock map follows.

## Actual DGR multiplication tensor and Kummer subsystem

Use the completed433 CM3 type(1,6) six-section basis F_k, its exact marked
lattice, K=Omega D^−1 and beta=(1/2,0). Define24 sections of2L by

    G_l(w)=sum_[s in 2D Z²+l]
      exp(pi*i/2 s^T K s+2pi*i s^T(w+D^−1 beta)),
    l1=0,1, l2=0,...,11.

Splitting an ordered pair of F frequencies into sum s and difference r−s/2
proves the exact multiplication formula

    F_i F_j=sum_l c_ij,l G_l,
    c_ij,l=sum_[n,m in Z]exp(2pi*i u^T K u),
    u=(n+1/2−l1/2,6m+i−l2/2),

with coefficient zero unless l2=i+j mod6. Absolute convergence justifies
regrouping. The24x21 coefficient tensor is computed by outward balls, adding
an explicit shifted Gaussian product-tail bound beyond cutoff10. Each of its
six residue blocks has a square minor whose determinant excludeszero. Their
column counts4,3,4,3,4,3 total21, proving all21 quadratic products independent.
There is therefore no homogeneous quadratic relation among the actual six
projective sections. This is actual degree-two algebra data for conversion,
not rational algebraic coordinate expressions or the printed DGR comparison.

Complex evaluation has an explicit extension of the old real-point tail.
For eta_j=Im K_jj>0 and |Im w_j|<=B_j, completion of squares gives

    |summand|<=exp(2pi sum B_j²/eta_j)
                exp(−pi/2 sum eta_j r_j²).

Use the old Gaussian-tail formula with halved coefficients and this prefactor.
This is a proved compact-complex-domain bound, not a numerical-only claim.

Reindexing r by−r gives F_k(−w)=−F_[-k mod6](w), since beta contributes
exp(−2pi*i*r1)=−1. The plus eigenbasis has dimension2:
F1−F5,F2−F4; the minus basis has dimension4:
F0,F3,F1+F5,F2+F4. Thus13 independent even quadratic products descend to
the actual inversion quotient, and8 products are odd. Their independence
follows from the certified full product rank. This supplies an analytic
Kummer quotient subsystem relevant to source2610.11077, but no chosen smooth
resolution, base-point-free model, Kähler background, residual, Green inverse
or Banach quadratic bound. Its global Calabi–Yau gluing theorem cannot be
executed without those receivers. The distinct centralQ(i) type(1,9), its nine
trace sections, CM11/CM19 period questions and all original divisor-boundary,
Abel-inversion/dynamics and algebraic-descent obligations remain separate.

## Mellin moments of the actual selected scalar periods

For k=1,2 the actual scalar period is
J_k(t)={}_2F_1(a,b;c;−t), a=1/8,b=k/8,c=(k+5)/8.
Set W_k(z)=J_k(−z)−1. It is analytic on the disk, continuous at1 because
c−a−b=1/2, and has positive nonzero rational coefficients
A_n=(a)_n(b)_n/[(c)_n n!]. Thus all hypotheses of source2610.10578
Lemma Mellin hold on this literal scalar receiver. Its normalized moments

    N_k(s)=Gamma(2s)^−1 integral_0^infinity t^(2s−1)W_k(exp(−t)) dt

exist for Re s>0. The generating function sum_[m>=1]N_k(m)z^m extends
meromorphically with exactly simple poles n² and residues−n²A_n; in
particular it is not D-finite. These are scalar period moments of the analytic
continuation at−exp(−t), not imported Rogers–Ramanujan moments and not a new
marked Euler-to-octic identification. Coefficient ratios are strictly below1,
so for real s>1/2 the omitted series tail is at most
A_K K^(1−2s)/(2s−1). Exact rational residues and three moment balls in each
sector are reproducible.

The same actual scalar period satisfies

    t(1+t)J''+[c+(a+b+1)t]J'+abJ=0.

The points0,−1,infinity are regular singular. In sector1 the infinity
exponents coincide, allowing logarithmic monodromy but no irregular Stokes
data. Therefore source2610.13331 Gamma-framed irregular Fano connection is
a different receiver; no Stokes matrix is supplied for this scalar Gauss
system. Nonequivariant degree2/3 curve maps, common covers/correspondences,
selected differential transport, full Gauss–Manin and original24/Pham markings
remain pending, together with the separately retained CM11/CM19 period facets.

## Actual detector loss under two coefficient changes

Let A=Z3[[T]], phi(T)=T³ and I=(T−3). This is a bounded prism:
delta(T−3)=3T²−9T+8 is a unit; phi(I) moduloI is24, so3 belongs to
(I,phi(I)); A is(3,I)-complete and A/I=Z3 is3-torsion-free.
For the actual C_n two-term matrices, det modulo3 isT^(4*3^n), independently
of u=0,1,3,9. InvertingI modulo3 invertsT. Every such complex is therefore
acyclic after mod3 Laurentization. Derived3-completion of this localized
perfect complex is zero. Consequently this literal attempt to use
source2610.20466 unit Laurent crystals loses all nonzero extension and Fitting
data, rather than realizing it. It does not exclude other geometric models.
SpecializingT=0 before this localization is a different receiver: afterward
I(0)=−3 has been inverted and the derived3-completed detector is gone.

Separately, over the ordinary Robba ring each fixed n is killed. For N=3^n,

    (T^N−c)^−1=T^−N sum_[k>=0](c T^−N)^k, c=3 or6,

converges on |T|>3^(−1/N), so both diagonal entries of C_n and hence its
triangular matrix are units on a sufficiently outer annulus. These required
inner radii approach1 withn; no common annulus exists for the whole family.
Thus a finite-stage Robba vanishing receipt cannot be transported as a
uniform infinite-tower result. Source2610.21065 additionally needs its
liftable semistable geometric receiver, small representations and specific
period-sheaf decompletion/coefficient maps; ordinary Robba vanishing is a
coefficient guard, not an implementation of that theorem. The actual
Nygaard categorical/crystalline model, F/R/V maps and original95/solid
comparison stay pending.

## Arithmetic peer and unchanged larger obligations

The integral-history peer's new `arithmetic-schedule-output-v1.json` composes
literal unary addition and multiplication on three actual Gamma exp-step
states, including unreduced series fractions. It preserves law/source
registers and prefix identity. This is a changed arithmetic component, not the
full one-head rational interpreter, noninteger Gamma/Thorin implementation,
efficient bit bound, a source independence proof or a physical iid clock.
Peer execution has zero additional independent analytic implementation credit.
All broader original predicates remain open; the per-test handoff names the
new bounded inputs and the precise remaining producer rather than erasing
these obligations.
