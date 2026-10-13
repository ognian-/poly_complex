# Theory399 advisory: a normalized boundary receiver and separated block heat

This is bounded receiver-local work for root tests71 and74, awaiting root
adjudication. Automatic promotions are zero. The original geometric H/E81,
physical forcing/clock, whole graph C-star, simple-AF source identification,
and original native blocker-coin constructions remain pending. Neither an
executable finite check nor this written reconstruction closes those parents.

The campaign baseline is Theory398 commit
`84a1dc9a1c972f8bf0ffc7933d5b828a90f49bcd`. The actual working HEAD and full
input/source digests are frozen in `source-windows-v1.json`; the frozen atlas
search remains `../root/search-af-v1.json`. The preparation question, changed
receiver proposal and hostile controls are in `question-proposal-v1.json`.
The fresh sources were read directly, with the corpus mirror left read-only.
The inherited block spectrum is a necessary input to the new all-tail and
exact-envelope proofs, not replayed work claimed as discovery.

## 1. The actual receiver and an explicit unital extension

Let A be the inherited actual nine-component PF AF algebra, phi its faithful
normalized PF state, and alpha the inherited faithful F2 action. It acts by
the explicitly chosen regular congruence permutations on successive padded
six-copy blocks. It preserves phi and commutes with each block-end conditional
expectation. We consume these proved inputs; no new generic tensor model is
substituted for the actual ordered AF filtration.

Use letters a,A,b,B with inverse pairs a/A and b/B. Let X be the compact
space of infinite reduced words. For a nonempty reduced word w, [w] denotes
its clopen prefix cylinder. The left F2 action concatenates and reduces.
The changed receiver is

    B = C(X) tensor_min A,
    beta_g(F)(x) = alpha_g(F(g^-1 x)).

The finite cylinder algebras C_k, together with the actual finite AF stages
A_n, give dense finite-dimensional subalgebras C_k tensor A_n. Hence B is
unital, separable and AF. It is not simple: any proper nonempty open subset
O of X gives a proper nonzero ideal C_0(O) tensor A. The map

    i:A -> B, i(a)(x)=a

is an injective unital star homomorphism and beta_g i = i alpha_g. This repairs
the nonunitality and multiplier-only inclusion of the preceding c0(F2) model.
It does not repair simplicity or action-invariance of a normalized state.

For n>=1 define the continuous finitely supported probability field

    b_n(x) = (1/n) sum_(j=0)^(n-1) delta_(x|_j).

For a generator s, comparing the two geodesic-prefix lists before and after
one cancellation or one concatenation gives

    ||b_n(sx) - s_*b_n(x)||_1 = 2/n.

There are n-1 common vertices and two different endpoints, including n=1.
The triangle inequality along a reduced word gives the uniform bound
min(2,2|g|/n). Thus the central copy C(X) in B carries an explicit amenability
witness. Taking square roots of the probabilities supplies unit vectors in
ell2(F2,C(X)) and the estimate

    sum_h |sqrt(p_h)-sqrt(q_h)|^2 <= sum_h |p_h-q_h|.

They commute with B, have inner product1, and are asymptotically invariant.
Equivalently their finite-support central positive-type coefficients satisfy
the amenability criterion in Gardella et al., Theorem2.4. This proves amenability
of this particular changed C-star action; no invariant state is assumed.

The source2610.01460 itself recalls exactly this boundary witness at lines377–402.
Its simple-AF theorem, lines208–223, adds a free H-minimal action of a countable
locally finite H and forms C(Y) crossed H on its specially constructed Cantor
system. Those extra data are absent here. Boundary action beta and its tensor
factor A are not identified with that source crossed product. In particular
the boundary action is not free: a fixes the infinite word aaaa..., another
guard against silently borrowing the source's freeness hypotheses.

## 2. A faithful normalized state with exact change-of-state density

Define the uniform nonbacktracking Markov measure by

    nu([w]) = 1/(4*3^(|w|-1)) for |w|>=1.

Three admissible next letters split each cylinder into three equal pieces,
so these cylinder masses are consistent and determine a probability measure.
Every nonempty cylinder has positive mass; nu has full support. The state

    psi(F) = integral_X phi(F(x)) dnu(x)

is normalized and faithful. Faithfulness follows first for continuous positive
F: if F(x0)>0 then phi(F(x)) is positive in a neighborhood of x0, which has
positive measure. Its GNS von Neumann algebra is the product
L-infinity(X,nu) tensor M_phi with its faithful normal product state.

Our Radon–Nikodym convention is r_g(x)=d(g_*nu)/dnu(x), evaluated at the TARGET.
For a generator s,

    r_s(x)=3 on [s], and r_s(x)=1/3 on X\[s].

For example s^-1[s]=X\[s^-1], so the pushforward mass of [s] is3/4. On a
longer cylinder not starting with s, its preimage gains one letter and its
mass is divided by3. Refinement proves the formula on every cylinder,
including the first-level exceptional cylinder. More generally, if c(g,x)
is the common prefix length of a reduced finite g and infinite x, then

    r_g(x)=3^(2c(g,x)-|g|).

Indeed a target cylinder of depth greater than |g| transforms under g^-1
to a single cylinder whose depth changes by |g|-2c(g,x). Cylinder refinement
extends the identity to all measurable sets. The chain rule gives

    r_(gh)(x)=r_g(x) r_h(g^-1 x),
    3^(-|g|)<=r_g<=3^|g|,  integral r_g dnu=1.

The integration map E_nu:B->A is a faithful UCP A-bimodule conditional
expectation and E_nu i=id. It preserves the declared states, phi E_nu=psi.
Its action defect is explicit:

    E_nu beta_g(F)=alpha_g(integral F(y) r_(g^-1)(y) dnu(y)).

For F=1_[a] and g=a, E_nu(F)=1/4 but E_nu beta_a(F)=1/12; the difference
is -1/6. The g_*nu pushforward mass of [a] is instead3/4. Both numbers are
checked separately to prevent an inverse-orientation error.

There is no F2-invariant probability measure on X. If lambda were invariant,
the identity s(X\[s^-1])=[s] would imply

    lambda([a])+lambda([A])=1,
    lambda([b])+lambda([B])=1,

while the four cylinders partition a probability space. This is a finite
paradoxical obstruction, not an assumption of uniqueness of nu. Every
beta-invariant state on B restricts to such a measure on the central C(X).
Hence B has no invariant state. If R:B->A were equivariant, positive and unital,
then phi R would be such an invariant state. Therefore no such R exists,
even before requiring Ri=id. This strengthens the explicit failure of E_nu
to a no-equivariant-positive-retraction result for the changed unital receiver.
It is consistent with the invariant-state observation preceding Lemma2.9 of
Gardella et al.; its tracial statement must not be applied to the nontracial PF
state. No simplicity or purely infinite crossed-product conclusion is used.

## 3. Stationarity is a useful positive adapter, with memory and symmetry costs

At every x one generator equals its first letter. Thus

    (1/4) sum_(s=a,A,b,B) r_s(x) = (3+3*(1/3))/4 = 1.

The same holds after replacing all s by s^-1. Consequently

    T=(1/4) sum_s beta_s

is UCP, psi-preserving and unital. Its GNS implementation is an L2 contraction:
Schwarz gives psi(T(F)^*T(F))<=psi(T(F^*F))=psi(F^*F). This stationary state
is a genuine normalized changed-state adapter even though each beta_s changes
psi. It commutes with the fiberwise block generator and modular localizations
discussed below. It is not an average of the state-preserving GNS unitaries,
because individual beta_s do not preserve psi.

Symmetry of the list s,a^-1,b,b^-1 does not make T self-adjoint in L2(nu).
With the real cylinder indicators f=1_[a] and h=1_[aa], exact cylinder sums give

    <f,Th>=5/72,  <Tf,h>=1/24, difference=1/36.

For clarity, T1_[aa](x)=(1_[aaa](x)+1_[baa](x)+1_[Baa](x)+1_[a](x))/4, while
T1_[a](x)=(1_(x_1!=A)+1_(x_2=a))/4. These formulas yield the two displayed
integrals directly. Thus no reversible Dirichlet form for this particular T
is inferred from stationarity.

Nor does T have the finite erasure property of the OAI coordinate-sweep source.
Set h=1_[a]-1/4. For any k>=1 choose rays x=a^k aaaa... and y=a^k bbbb....
Expand T^k as the average of the4^k length-k generator strings. The one string
g=a^k cancels all k common prefix letters and sees different next letters.
Every other reduced word obtained from k letters cancels at most k-1 common
letters or inserts a letter, so the first letter of its inverse action agrees
on x,y. Therefore

    (T^k h)(x)-(T^k h)(y)=4^(-k),

and T^k h is nonzero for every finite k. These evaluations concern clopen
cylinders, so the nonzero difference also witnesses nonzero L2 classes.
This excludes finite-step erasure for this T. It does not exclude asymptotic
forgetting or finite Markov order; nu itself is a first-order Markov measure.

The OAI source's exact equality uses conditionally centered fair pair signs,
independent pair noises and a deterministic full coordinate sweep whose
averaging product kills the initial centered vector. None follows from beta,
stationarity or prefix amenability. This new boundary counterexample is an
actual changed-receiver test of that import boundary; it neither repeats nor
invalidates the separately adjudicated off-diagonal PF martingale noise.

## 4. Operator, common domain, modular and gauge comparisons

Let H_phi be the actual PF GNS Hilbert space, V_g the state-preserving
implementation of alpha, and S the inherited congruence-block generator.
The new Hilbert space is L2(X,nu) tensor H_phi. The canonical quasi-invariant
unitaries are

    (U_g xi)(x)=sqrt(r_g(x)) V_g xi(g^-1 x).

Change of variables proves their unitarity; the density cocycle proves the
representation law. They implement beta. On the product state vector Omega,
U_g Omega=sqrt(r_g) Omega, which differs from Omega for g!=e. In contrast,
the GNS isometry induced by the algebra inclusion is

    J:H_phi->L2(X) tensor H_phi, Jh=1 tensor h.

J is state-compatible and isometric, but U_g J=sqrt(r_g) tensor V_g differs
from J V_g. Thus equivariance of the algebra inclusion and equivariance of
its state-based GNS implementation are distinct predicates here. One cannot
use the original invariant-state GNS square without its missing density.

In particular, the actual GNS implementation of the stationary T is

    T_tilde=(1/4) sum_s M_(r_s^(-1/2)) U_s.

The different operator (1/4)sum_s U_s is self-adjoint by symmetry of the
generating set. The density multipliers distinguish it from T_tilde, whose
nonselfadjoint cylinder defect was computed above.

Define S_B=I tensor S. Its operator domain is the Bochner direct-integral
domain of measurable xi(x) in D(S) almost everywhere with

    integral (||xi(x)||²+||S xi(x)||²) dnu(x)<infinity.

Its form domain replaces S by S^(1/2). Finite sums f_i tensor v_i with locally
constant f_i and v_i in the actual finite AF spectral union form an operator
and form core by tensor spectral truncation. No identification of D(S) with
the original fine generator's domain is made: the inherited strict inclusion
remains in force. The source section on scalar/smooth original-H embeddings
is not duplicated by this product-core statement.

Because S commutes with V_g, S_B commutes with U_g in the spectral-projection
sense and on its full domain. J intertwines S and S_B and is form-isometric.
The state-preserving expectation E_nu induces the orthogonal projection
Q=|1><1| tensor I; Q commutes with S_B and the product modular operator, but
does not commute with U_g. The contractions implementing T also commute with
the spectral projections of S_B, so preserve its operator and form domains.

In the product standard form the modular operator is I tensor Delta_phi.
The commutative probability algebra has trivial modular action. Thus the
actual base modular spectral localization extends fiberwise, with the same
bounded Fourier-localization estimate and the same compact-spectral-domain
right-multiplier qualification from OAI section03. The later scalar ergodic
limit from that source still fails its hypothesis: the product centralizer
contains L-infinity(X) tensor1 and is far from scalar. No scalar modular-mean
conclusion is admitted.

Likewise the inherited relative circle gauge can be extended by id on C(X).
Its Haar average commutes with E_nu and the fiberwise block expectations, as
is checked on elementary tensors and extended by continuity. This uses the
compact-group expectation mechanism of Chambers2010, not an identification
of the original whole graph C-star algebra with the proposed fixed algebra.
Chambers' own example at lines309–346 distinguishes a106-dimensional product-
graph algebra from a118-dimensional fixed algebra when graph-source guards
fail. Those graph-realization and index predicates stay open here.

Every positive eigenspace of S_B has infinite Hilbert multiplicity, since
L2(X,nu) is infinite-dimensional. Thus its positive heat operator has infinite
Hilbert trace for every t>0. Restricting the boundary to depth l multiplies
the old heat trace by4*3^(l-1), but those finite prefix algebras are not invariant
under the full action. The state psi is normalized and finite; it is not this
Hilbert trace. The next section's finite heat traces concern S on the actual
AF fiber, not S_B.

## 5. Exact actual block constants and convergent tails

Keep D=419004, base kernel104436 and positive base multiplicity314568 at4.
For consecutive odd primes p_j, let

    m_j=min{m:6^m>=p_j(p_j²-1)}, N_j=sum_(i<=j)m_i, N_0=0,
    mu_j=(46*6^(N_j-1)-6)/5=(23/15)6^N_j-6/5,
    d_j=D(36^N_j-36^N_(j-1)).

The first ends2,5,9 are inherited actual block ends. Since p_j diverges,
m_j diverges. Writing A=23/15 and delta=6/5 gives

    mu_(j+1)/mu_j >6^m_(j+1) -> infinity,
    d_j/mu_j² = C (1-36^(-m_j))/(1-(18/23)6^(-N_j))² -> C,
    C=D*(30/46)²=94275900/529.

Since N_j>=2, mu_j>= (3/2)6^N_j, so d_j<=K mu_j² with
K=4D/9=186224. Every consecutive ratio is at least6; this deliberately loose
uniform ratio is sufficient for the checked service. Neither d_j/mu_j²
monotonicity nor exact geometric spacing is assumed.

Let H(t)=314568 exp(-4t)+sum_j d_j exp(-t mu_j). After J blocks put
L=mu_(J+1) and y=tL. For y>=2,

    sum_(k>J) d_k exp(-t mu_k)
      <= (K/t²) y² exp(-y)/(1-36 exp(-5y)).                  (H)

Proof: f(x)=x² exp(-x) is decreasing after2. For q>=6 and x>=2,
f(qx)/f(x)=q²exp(-(q-1)x)<=36exp(-5x)<=36exp(-5y)<1;
the first inequality follows by differentiating 2log q-(q-1)x in q.
Summing the resulting geometric bound proves(H). A useful alternative valid
for every y>0 is

    t² sum_(k>J) d_k exp(-t mu_k)
      <=(16K/e²) exp(-y/2)/(1-exp(-5y/2)),                  (H0)

because x²exp(-x/2)<=16/e² and6^r>=1+5r. The service uses(H) only.

For real s>2, or absolute values with sigma=Re(s)>2,

    sum_(k>J) d_k mu_k^(-sigma)
      <= K L^(2-sigma)/(1-6^(2-sigma)).                    (Z)

These estimates prove finite positive heat for all t>0 and convergent zeta in
Re(s)>2. At s=2 the summands approach C>0. They provide no meromorphic
continuation for this nongeometric block spectrum. The fine-spectrum pole
lattice remains an inherited different-operator result.

## 6. Complete small-time phase envelope, not just a lower peak witness

The inherited lower witness at t=1/mu_j does not maximize the phase profile.
For any fixed a>0,

    lim_(j->infinity) (a/mu_j)² H(a/mu_j)=C a² exp(-a).     (P)

The j-th block has that limit. For earlier blocks use the lower ratio6 and
d_k<=K mu_k² to bound their contribution by

    (36K/35) a² (mu_(j-1)/mu_j)² ->0.

The next scaled eigenvalue a mu_(j+1)/mu_j diverges, so(H) bounds all later
blocks by a quantity tending to0. The base term is negligible. The profile
a²exp(-a) attains its maximum4/e² at a=2. Hence

    limsup_(t->0) t²H(t) >=4C/e².

For the upper bound fix0<eta<B, B>=2, and epsilon>0. Eventually adjacent
ratios exceed B/eta and d_j/mu_j²<=C+epsilon. For all sufficiently small t,
there is at most one scaled eigenvalue t mu_j in[eta,B]. Its contribution
is at most(C+epsilon)4/e². The terms with t mu_j<eta have total at most
36K eta²/35. For the terms above B, apply(H) to their first actual scaled
eigenvalue y>=B. The majorant decreases with y there, so their total is at most

    K B²exp(-B)/(1-36exp(-5B)).

The finite base term tends to0. Sending eta to0, B to infinity and epsilon
to0 proves the opposite bound. At gap times
t_j=(mu_j mu_(j+1))^(-1/2), writing R_j=mu_(j+1)/mu_j, the earlier blocks
contribute at most36K/(35R_j), and the later blocks have first argument
sqrt(R_j), controlled by(H). Consequently

    liminf t²H(t)=0,
    limsup t²H(t)=4C/e² = approximately96475.2788573654.

Every value in(0,4C/e²] is realized in(P) for some0<a<=2, and the gap times
realize0. The full cluster set is therefore[0,4C/e²]. This is a genuine
separated-block phase hierarchy, not the inherited fine operator's positive
periodic coefficient. Finite early peaks can exceed the asymptotic upper
limit; the claimed upper limit is not an all-t inequality.

## 7. Changed valid operands, strict callable services and authority

The spectral service permits grouping h consecutive whole inherited blocks,
h in1..4, and scaling the full positive generator by rational q in[1/100,100].
These remain actual block-end conditional-expectation generators. Their grouped
endpoint gaps diverge, and the same proof gives C/q² as the dimension/eigenvalue²
limit. The first grouped endpoint N supplies the valid global bound

    K_(h,q)=D/[q*(23/15-(6/5)6^(-N))]².

Their spectral ratio still exceeds6. The service reconstructs the consecutive
prime padding lengths exactly, checks the inherited spectrum digest, evaluates
finite terms in Arb real balls, appends the proved positive tail interval and
returns only if its final absolute width is less than2^(-requested_bits).
It accepts heat times in[10^-300,100], real zeta arguments in[9/4,8], at most96
terms and24..80 requested bits. Budget failure is a bounded rejection.

The boundary service accepts reduced words, prefix lengths and cylinder
queries under explicit finite-refinement budgets. It checks the uniform
prefix defect, computes cylinder pushforwards by independent source-cylinder
enumeration, and compares the exact density integral using target cylinders.
It explicitly separates E beta_g from g_*nu. Its finite checks support the
general written formulas; they do not prove all-word results independently.

The current invocations and script/output pins are in `current-execution-v1.json`.
`research_probe_v1.py` tests changed grouping/scaling, independent fine-detail
sums, an exact rational s=3 reconstruction, certified early/late heat phases,
RN cocycles, stationarity, nonselfadjointness, finite-memory hostile rays and
strict parser/domain/trace rejection. These are separately callable checked
services plus written receiver-local results. They are not public grammar or
native-composition admissions; root alone may adjudicate that next boundary.

The source contributions are five fresh, source-qualified applications of
one receiver family. They are not five statistically independent discoveries.
No Lean kernel proof is claimed. The all-scale heat proof received a fresh
independent reconstruction. The original Hilbert/PF, state, simplicity,
whole graph and physical-core obligations remain explicit successor questions.
