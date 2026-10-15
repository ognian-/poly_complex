# Theory416 analytic receiver-local derivations

This is an advisory mathematical packet. The completed Theory415 results are
inputs. Every authority class below is a written derivation with exact or
outward-interval checks; none is a formal proof or native grammar admission.
The original states, coefficient fields, measures and clocks remain explicit.

## Actual quantum Gamma–Haar channel

Use the actual 81 head labels, faithful pi, G=(5/2)I-E_A-(3/2)E_B, and
q_ij=-G_ij for i!=j, q_ii=0. The matrix-unit Heisenberg generator is
-Q(A)=sum q_ij E_ij A E_ji-{diag(G_ii),A}/2. The specified infinite coupling
has jumps 2^(-n/2) D tensor X_n, D=diag(2^40,1^41). This is the actual declared
UHF receiver; its restriction to the binary diagonal is the old classical
receiver. It is still different from the original killed L81 physical clock.

The source2610.01132, lines594–615, exposes the actual matrix-unit/Choi
positivity test. We implement it on this head and on the UHF expectations,
not its noncommutative-torus approximation theorem. Exact number-field
arithmetic proves m=min_ij (q²)_ij/pi_j>0. Crucially q has zero diagonal;
this is a new genuine two-jump computation, not the old classical B² floor.

Let R_t be the head plus coupling evolution and S_t the Gamma tail. Each
Ad(X_n) commutes with all trace expectations E_k; head operators commute
with them as well. Thus R_t and S_t commute, although the head and D² do not.
In the positive Kraus/Dyson expansion for R_t retain exactly two head jumps
and no D tensor X_n jumps. The no-jump propagator is diagonal on the head,
with loss diag(G_ii)+D². Every resulting path i->k->j is a scalar multiple
of E_ij tensor I. Its squared scalar is at least exp(-(dmax+4)t), where
dmax=max G_ii, and the ordered two-jump simplex has volume t²/2. Therefore

 R_t >=cp exp(-(dmax+4)t) t²/2 [A -> diag_i sum_j(q²)_ij A_jj].

The bracket map minus m Pi_head is CP: its Kraus coefficients are exactly
(q²)_ij-m pi_j>=0. The survival comparison is made only after the rank-one
head paths are formed. There is no invalid implication e^-D A e^-D>=cA.
The bounded infinite coupling has norm-summable jump terms; finite truncation
and cb convergence preserve this CP comparison.

For beta_n=n log4+c0+r_n, c0=log(3/4)/2+EulerGamma, 0<=r_n<=1/12, Abel
summation gives S_t=(1-a1)E0+sum_(n>=1)(a_n-a_(n+1))E_n,
a_n=exp(-t beta_n). Thus S_t>=cp c_t E0, where
c_t=1-exp(-t(log4+c0))>0. Composition yields the actual complete floor

 T_t >=cp epsilon_t Pi, epsilon_t=c_t exp(-(dmax+4)t) t² m/2, t>0.

Here Pi(A)=nu(A)I for the exact invariant nu=pi tensor tracial UHF state.
The residual (T_t-epsilon Pi)/(1-epsilon) is normal UCP and nu preserving.
For every finite ancilla and state rho, with rho_R its untouched marginal,
joint convexity and data processing give

 D((T_t* tensor id)rho || nu tensor rho_R)
 <=(1-epsilon_t)D(rho||nu tensor rho_R).

Finite cylinder expectations and lower semicontinuity extend the inequality
to normal finite-relative-entropy states of the specified hyperfinite
receiver. This is an integrated complete relative-entropy contraction. It
does not assert a positive MLSI constant by differentiating this bound:
epsilon_t is of order t³ near zero. Infinite ancillary production and physical
clock comparison remain separate questions.

The complete upper threshold differs from the classical one. On M_(2^n),
E_n<=cp4^n E0; sharpness is the Bell/Choi eigenvector. For t>1,
S_t<=cp K_t E0 with K_t=1+exp(-t c0) r/(1-r), r=4*4^(-t).
On the head, id<=cp I_pi Pi_head, I_pi=sum_j pi_j^-1, by the weighted
rank-one Choi criterion. Therefore T_t<=cp I_pi K_t Pi. This includes
all finite ancillary dimensions with one constant. The old classical
threshold t>1/2 concerns positive scalar densities and remains unchanged.

For necessity, apply the finite-level tail channel to a maximally entangled
state of levelN and an equally sized ancilla. Relative to the product trace,
the expectation along its Bell vector is
(1-a1)+sum_(k=1)^(N-1)(a_k-a_(k+1))4^k+a_N4^N.
Since a_k-a_(k+1)>=exp(-tc0)4^(-kt)(exp(-t/12)-4^(-t)), these values diverge
as N->infinity when0<t<=1. Retaining the no-head-jump/no-coupling-jump term
in the actual coupled channel multiplies a fixed head basis input by a
strictly positive scalar exp(-(G_ii+D_i²)t); it does not remove the divergence.
Thus no finite complete upper constant exists uniformly over ancillary
sizes for these times. This is a precise complete-order obstruction, not an
assertion that every particular state or fixed ancilla is unbounded.

## The graph-star cable action has no original-L2 extension

Use exactly the actual324 edges and corrected representation rho=J pi on
D(Hplus). For n>=3 define F_n(x)=(1-x)^n(1+n x) and
f_n,j(s)=F_n(s/ell_j)+F_n(1-s/ell_j). Its endpoint values are1 and derivatives0.
The actual four-in/four-out graph has zero endpoint flux for these values,
so every f_n belongs to the full original operator domain. Dominated
convergence (or the displayed rational beta-integral bound) gives
||f_n||L2->0.

Apply pi(E00): it keeps exactly the four outgoing edges of label0. Its
endpoint flux vector v is independent of n and nonzero. The derivative
endpoints are still zero, so
rho(E00)f_n=pi(E00)f_n-v_start h0-v_end h1. The first term tends to zero
in L2, but the second is a fixed nonzero cubic. Its exact squared L2 norm
on the actual lengths is1453903301/1600967592. Thus rho(E00) is unbounded
in the original L2 norm, and has no bounded original-L2 extension. In
particular this same rho cannot become an original-L2 UCP action or be made
bounded by a metric equivalent to L2.

This obstruction does not prohibit every possible domain-preserving L2
action. The completed equivalent graph-star metric and H0^81 decomposition
remain valid. In those coordinates any faithful head density pi and faithful
trace-class multiplicity density define a normal graph-Hilbert state; this
is a changed state realization. The missing bounded original-L2 intertwiner
cannot be supplied by simply regarding U as an L2 unitary. A graph energy
choice, physical generator commutation and prescribed geometric PF tail
remain distinct producer obligations.

## Actual original bidomain sampled clocks

The exact same rational81x81 B is used. The completed variational identity
implies0<=B<=Le<=12I. Put C=12I-B. For t<62/12 the degree60 matrix polynomial
exp(-12t)sum_(k=0)^60(tC)^k/k! has spectral-norm remainder at most
exp(-12t)(12t)^61/61! /(1-12t/62). Outward Arb multiplication and this
scalar remainder enclose every actual heat entry. They certify a negative
entry at t=1/20 and strict positivity of every entry at1/10,1/5,1 and3.
Hence tau=1/10 is an available original-coordinate sampled Markov clock,
with exact uniform minorization81 times the certified minimum entry and
relative-entropy contraction at every integer iterate. This improves the
previous sufficient sampled lag3. It does not prove positivity at every
real time above1/10, nor a sharp eventual-positivity time.

The positive symmetric sample has unique invariant uniform probability.
The actual requested40/41 PF pi is unequal. Identity on the retained labels
cannot be a state-preserving intertwiner between this sample and that PF
receiver. Any nontrivial state map, source-action comparison and original
physical common clock must still be constructed. The independently changed
Hermitian-axis Work2 family has its own recomputed optimum and is never
identified with this noncommuting B.

## Real-shape selected negative Mellin

The new source2609.22952v1, Proposition stablePower proof lines292–345, uses
a positive Gamma integral and Tonelli to pass from a density to its Laplace
transform. Its stable-law formula is not imported into the original Thorin
clock. On the actual law L_u(s)=exp(-u Psi(s)), the Gamma selection has
P(a,z)=z^a/Gamma(a) integral_0^1 s^(a-1)e^-sz ds. Therefore for every real a>0,

 E[Z^-a P(a,Z)]=Gamma(a)^-1 integral_0^1 s^(a-1)L_u(s)ds.

This positive compact integral gives a previously unexecuted noninteger
shape/q=a receiver. The service uses the existing genuine contour normalizer
as an operand, divides only after its positive interval is certified, and
bounds the omitted endpoint by eps^a/a. Changed a=3/2,5/2,3/4 inputs are
executed with outward quadrature. The higher-u, tighter-error initial
batch was investigated operand by operand: u=5,a=3/2 and u=6,a=5/2 pass,
whereas u=4,a=3/4 with normalizer error 10^-6 is refused with
"quadrature/positivity certificate not obtained". The exact request and
refusal are retained in selected-tight-domain-diagnostics-v1.json. This is
a bounded certificate failure, not a wrong value or a theorem failure.

For q>a the same source mechanism gives the positive double integral
[Gamma(a)Gamma(q-a)]^-1 integral_0^1 integral_0^infinity
s^(a-1)t^(q-a-1)L_u(s+t)dt ds. Its tail has convergence exactly q<a+u/2,
using the existing positive Laplace asymptotic; the near-zero integral has
q>0. This general-q construction is a written successor recipe, not part
of the compact executed service. Complex Mellin, arbitrary precision and
native log/power/random primitives remain. A mixture selection uses posterior
weights lambda_i A_i/sum lambda_j A_j; raw lambda_i generally fail, and
components from different u must not be silently made a same-Z selection.

## Observation-side inverse and actual NPT descent

On the original four log-Laplace observers use the completed actual J0,
||J0^-1||infty<16623 and Hessian entry boundH=200000 on the stated parameter
neighborhood. Set r=1e-11 and q=16*16623*H*r<1. If an observation y satisfies
||J0^-1(y-F0)||infty<(1-q)r, the map
x -> J0^-1(y-F0)-J0^-1(F(x)-F0-J0 x)
maps the closed parameter ball into itself and contracts by q. This gives
an observation-only existence/uniqueness test. At any iterand x the error
is bounded above by ||J0^-1(F(x)-y)||infty/(1-q). The implementation integrates
the actual Gamma density in logarithmic y coordinates, retaining the
Euler-sheared b parameter and exact k2 score convention. Two changed
observation vectors are inverted without passing their parameter labels
to the inverse algorithm; those labels only validate the resulting balls.
An observation outside the certified image condition is rejected without
claiming it has no inverse. This solves a local image-ball subclause, not
the entire81-chart image selection or a useful global inverse/Fisher metric.

The source2609.15902 relative entropy and BKM mechanism is applied to the
actual M27 directsum M27 receiver. The completed full gradient is a necessary
operand. Five new larger steps along its exact rational trace-zero direction
are tested with exact positivity and outward entropy/production evaluation.
Step1e-7 gives quotient2.62005564458500249... and is strictly below the
completed415 state; the negative actual partial-transpose determinant
persists. Larger steps that fail positivity remain hostile results. No
stationarity or global optimum follows from this finite segment search.

## Actual AF grade entropy

For each of the nine actual AF phases, and after its retained six-prefix
corner, let p_g be the five nonzero grade projections and U=sum_g
zeta5^(g+2)p_g. The original expectation satisfies
E=(1/5)sum_(j=0)^4 Ad(U^j). All36 matrix units in each six-prefix corner
are checked with the actual grades(-2,-1,0,1,2,0), including the double
zero-grade block. This formula survives arbitrary finite ancillas. Pinching
gives rho<=5(E_* tensor id)rho, so operator monotonicity of log gives
D(rho||(E_* tensor id)rho)<=log5. An actual pure vector equally supported
on one prefix in each grade attains equality in every phase. The source
2609.15902 lines580–600 supplies the conditional-relative-entropy mechanism;
its premises are verified here by the actual five-unitary formula and
PF reference being grade diagonal. Consequently, when finite,
D(rho||sigma)-D(E_*rho||sigma)=D(rho||E_*rho).

The sharp complete constant survives compression because all five grades
are retained. It does not identify a whole unital inclusion with its full
corner or manufacture the original graph expectation/source F2 action.
The state/corner weights and invariant-probability obstruction remain.

## Recorder continuation and predictable bits

The OAI376 source seven-rule table is re-read at its exact pinned body.
It supplies checkpoint controlsS_q, history frontier2+n, zero return marks,
and exact next-macro cost2(2+n-h')+4. A resumable checkpoint in this service
contains full source history and the actual work configuration. Before
continuation, an independent source-level pass reconstructs from the
original encoded operands every recorded state/read pair, write, head move,
frontier and cumulative cost. It rejects inconsistent history or work tape.
The validated configuration uniquely determines the complete checkpoint
tracks. Continuation then executes the literal seven rules, checking every
inverse row. Three changed operand pairs, multiple resource cuts and an
uninterrupted comparison yield identical final complete checkpoints. A
tampered tape is rejected. Validation work is reported separately from new
recorder transitions; no uncharged replay is represented as new mathematics.
This extends the old nonresumable partial service for its precise checkpoint
format. Native grammar loop control, a lowered adaptive controller and a
single physical time realization remain absent.

Under an actual iid fair bit law, if tau is a stopping time for the already
read bits, any fixed-length fresh block after tau has its product law
conditionally on the stopped past. The proof splits into disjoint stopping
cylinders and sums, extending to a.s.finite tau by monotone convergence.
The executed five-bit cylinder tree stops at first1 or cap3 and sends the
next two fresh bits to separate consumers. Every conditional joint law is
exactly uniform. A hostile peeking allocator chooses an inspected1 when
available and gives probability7/8, showing that disjoint addresses alone
are insufficient under adaptive peeking. The law premise is not inferred
from saved deterministic bits. Any a.s.finite finite-alphabet halting output
is countable-valued and hence cannot itself be an exact atomless real law;
an infinite refining real-name stream is a distinct unresolved native type.

## Same-W genus-two period, trace and residue transfer

The geometry lane supplies the actual normalization quotient
C:v²=(u³+1)(u³+9), c³=3, involution beta(u,v)=(c²/u,3v/u³).
With the exact complex embedding retained, the fixed Eplus map is
U=cu/(u+c)², V=v/(u+c)³. Direct function-field arithmetic gives
V²=(4/3)U³+9U²-6U+1. Its degree is2. For omega=dU/V, eta=U dU/V,

 p*omega=c² du/v-c u du/v,
 p*eta=c²u(c-u)/(u+c)² du/v.

Beta sends du/v to-(u/c)du/v and udu/v to-c du/v. Hence
p_*(du/v)=omega/c², p_*(u du/v)=-omega/c, and p_*p*=2.
Integration on actual pushed cycles gives the period identity; compact
cup normalization transfers from3 to6. Dividing the trace by2 is only a
rational splitting, not an integral marked inverse.

At U=0, preimages u=0 and infinity are unramified; U=1 has the two
unramified roots u²+cu+c². At U=1/4,
U-1/4=-(u-c)²/[4(u+c)²], so the two points u=c,v=±4sqrt3 are ramified
with index2. Pullback of a simple-pole differential therefore doubles its
residue there. The actual omega/[U(U-1/4)(U-1)] example has base residue
square1024/3 and pullback4096/3 at this pair. Ignoring this ramification
would corrupt conductor residue reconstruction. The two points over u=-c
map to elliptic infinity and exchange; they are not ramification points.

The source2609.16444 distinguishes genuine meromorphic exact primitives
from quasiperiodic ones and realizes de Rham by second-kind forms. Three
actual conductor-pole primitive identities d(VF(U)) commute exactly with
this pullback. The period/residue construction is consequently tied to
sameW's named conductor and fixed Eplus, with branch/coefficient guards.
It supplies no original Work2 marking, Ciani-H1 identification, ambient
cross-Ext transitions, d2 or reduced semiregularity map.
