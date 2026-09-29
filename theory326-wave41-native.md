# Theory326 — marked sheets, stack isotropy and positive-current representatives

Conditioned Wave41 mechanism/orthogonal lane, not a fresh blind trial.
Baseline `784353b46` (Theory325). Root alone adjudicates and publishes.
`automatic_promotions=0`. The sibling mirror was read without modification.
This packet constructs three small receivers rather than importing the papers'
global conclusions. The executable companion uses Python's exact `Fraction`
arithmetic, including a separately written sparse polynomial ring.

## 1. Exact sources and the actual authority boundary

The SHA256 pins, source anchors, full exact outputs and actual test invocation
are in `theory326-wave41-evidence.json`. The selected primary passages are:

- `2609.33491/source/sections/marked-root.tex`: compiler equation
  `eq:compiler`, coefficient identities `eq:low-coefficients`, marked chart
  `eq:marked-chart`, and Proposition `prop:harish`. Its
  `sections/normalization.tex`, equations `eq:gluing`, `eq:uv-reconstruction`,
  `eq:boundary`, separates the finite completion from the source open.
  The introduction's global descent, monodromy, topology and Jacobian-
  conjecture narrative is retained as source scope, not adopted wholesale.
- `2609.33488/source/main.tex`: theorem
  `thm: equivalence with piecewise linear maps`, lines1554–1584, and example
  `ex: equivariant bundle on stacky projective line`, lines1875 onward.
  The source requires a connected reductive group over C, a framing and
  torus equivariance; lattice integrality is on the **stacky** ray vectors.
- `2609.33632/source/rigidity_gh_k3_draft.tex`: theorem `thm:equivalence`,
  lines171–184, and the explicit Kummer construction, lines1775–1841.
  The metric/current equivalence concerns nonzero nef isotropic classes on a
  fixed complex K3 and actual Ricci-flat metrics. No such metric is computed
  or supplied by our current-representative checker.

The field label `K3` in the first pilot means the **three-variable map K_3**
associated to a cubic auxiliary polynomial in T, not a cubic-degree map or
a K3 surface. Its coordinate total degrees are7,6,4. Only the third pilot
concerns Kummer K3 surfaces.

## 2. Marked-root coefficients and a literal collision

For p=1+xy, expand the source compiler at n=3:

    Phi(T)=(1-yT)^2(pT-x)
             +(pT-x)^2[3y(yT+1/2)+z(pT+x/2)].

Its coefficient of T is1. The other three coefficients, in the retained
output order `(C3,A2,A0)` with constant term `-A0`, are

    C3=p(p²z+3xy³+4y²),
    A2=−(3xp²z+9x²y³+12xy²+y)/2,
    A0=x−3x²y/2−x³z/2.

The companion expands the compiler, independently constructs these displayed
formulas, differentiates their complete coefficient tables and expands the
six signed determinant products. Their difference from the constant1/2 is
the zero polynomial. Thus the checked determinant is exactly1/2; changing
the first two output coordinates changes its sign.

Three distinct rational source points are

    (7/4,3/7,−964/2401),
    (−14/5,6/7,3005/2401),
    (21/20,−9/7,9620/2401).

All three evaluate to `(-1/7,0,6/7)`. Their marked roots x/p are respectively
1,2,−3, exactly the roots of `(-T³+7T−6)/7`. This is an exact
noninjectivity witness for the displayed polynomial map, not an inference
from generic degree or numerical continuation. An independent SymPy expansion
using the host's Sage Python agreed before the stdlib implementation was
written. The durable complete coefficient/determinant/collision certificate
is the stdlib receipt. We neither import the source's general-n statements
nor make a literature-consensus claim about its broad narrative.

**Consequential source audit.** Under the standard complex Jacobian-conjecture
definition, a polynomial map in characteristic zero with constant nonzero
Jacobian and distinct points in one fibre is precisely a dimension-three
counterexample configuration. The two identities above therefore have that
logical implication; they are not a harmless finite curiosity disconnected
from the source's consequential claim. The scope boundary withholds the
source's all-n descent, global normalization/monodromy/classification and
literature narratives, **not** this implication of the actual formulas.
It requires extraordinary scrutiny: preserve the exact source version,
compiler/output conventions, characteristic, complete determinant calculation
and all rational substitutions, seek independent reconstructions, and track
source corrections or errata before any broader announcement. The root has
separately reported a direct Sage derivative/evaluation confirmation; that
is an additional independent check, not agreement counted as proof. This
bounded lane identified no source correction to these displayed identities
and does not claim to have completed the broader source audit.

### 2.1 Eight completion points, seven source points, no ramification excuse

At n=4 put `P0(T)=T⁴+T=T(T³+1)`. There are four simple roots. At0,
P0'=1 and the marking equation is a²=1. At each of the other three roots,
P0'=−3, so there are two markings. The finite marked-root cover therefore
has eight distinct points over P0, independently of any global normalization
theorem. In the finite chart the equations are `P(t)=0,a²=P'(t)`; the
**fibre** Jacobian in variables(t,a), with the target fixed, is
`diag(1,−2)` at `(t,a)=(0,−1)` and has determinant−2. This proves that the
omitted point is **unramified** in the finite marked-root map. Separately,
the Jacobian in variables(b,a) has determinant+2 and certifies smoothness
of the total chart; that latter determinant alone is not an etaleness test
over the fixed target. The companion retains both calculations separately.

The six nonzero-root source points can all be constructed in the finite
etale algebra `Q[t,a]/(t³+1,a²+3)`:

    x=−ta/3, y=−t²(1−a), z3=t(18+4a), z4=8a−3.

The checker reduces the whole compiler modulo those two relations and
obtains `T⁴+T`, with `a(1+xy)=1`. This is a coefficientwise construction,
not simply a count. The six parameter pairs are distinct over C, and x/p,a
recover them from the constructed source. The zero root retains only a=1,
giving `(x,y,z3,z4)=(0,0,0,1)`. At x=0 the coefficients force this unique
point. At p=0 the quartic leading coefficient vanishes, so no point of that
stratum lies above P0. The remaining stratum xp!=0 is exhausted by the
marked reconstruction. Hence there are precisely seven source points.

The missing a=−1 sheet is visible through a literal rational Laurent path:

    x=−t, y=2/t, z3=12/t²−2t, z4=1−8/t³,
    Phi_t(T)=T⁴−2t²T²+T−(t−t⁴),       t!=0.

Here p=−1, the marked root is t, the marking is−1, and Phi_t'(t)=1.
The full Laurent polynomial identity is checked. The targets tend to P0,
while y=2/t diverges. This proves nonproperness on this actual path; no
ramification detector or coarse target fold can recover the omitted sheet.
The reusable packet must retain `(completion, source open, omitted divisor,
marking, inverse-coordinate poles)` together. Counting only ramification
would miss precisely this defect. The number of unramified boundary divisors
in the source statement is m−1=n−3, not n−2; at n=4 it is one.

## 3. An actual stacky GL2 bundle, not only piecewise-linear labels

Take `X=P(1,2)=[(A²−{0})/Gm]`, with
`lambda(u,v)=(lambda*u,lambda²*v)`. For k in Z form the vector bundle
`E_k=L_k direct_sum O` by the actual equivariant action

    (u,v,q1,q0) -> (lambda*u,lambda²*v,lambda^k*q1,q0).

Its frame bundle is a principal GL2 bundle. The `(C*)²` action scaling
`(u,v)` and q1 by the kth power of its first factor commutes with the gauge
action. The standard basis at `(u,v)=(1,1)` supplies a framing. This is an
explicit split object and diagonal-torus reduction, not a classification
algorithm for arbitrary principal bundles.

On u!=0 use z=v/u² and q_u=q/u^k. On v!=0 choose the cover v=1 with
s=u/sqrt(v), q_v=q/v^(k/2). Its residual mu2 acts by

    (s,q1_v,q0_v) -> (−s,(−1)^k q1_v,q0_v).

On the overlap `z=s^-2` and the transition on fibre coordinates is
`diag(s^k,1)`, with inverse `diag(s^-k,1)`. It intertwines the residual
mu2 actions because `(-s)^k=(-1)^k s^k`. On the Cox action groupoid the
transition character obeys `rho(lambda*mu)=rho(lambda)rho(mu)` as a
two-variable Laurent identity. This supplies the actual triple-composition
cocycle, not just repeated numerical evaluations of an alleged cocycle.

The stacky fan map is beta=(2,−1). With the chosen frame and character
convention, the building values are `(k,0)` at2 and `(0,0)` at−1. At the
primitive positive ray1 the value is `(k/2,0)`: a nonintegral value for odd k
is compatible with stacky integrality. Erasing the stacky lattice would
reject an actual bundle or erase its mu2 character.

The coarse map is `[u:v] -> [u²:v]`. For odd k, the stabilizer acts
nontrivially on the fibre over u=0. A pullback of a vector bundle from the
coarse P1 has trivial stabilizer action there, so E_k cannot descend as
that pullback. For even k=2l its transition is `diag(z^-l,1)` and the
stabilizer is trivial, giving an explicit coarse descent. Thus the test
detects exactly parity, while rank2 and the coarse base alone do not.
No full Tits-building classification or discrete-Lie extension is inferred.

## 4. Same irrational class, two positive-current representatives

Fix theta=sqrt(2) and the complex torus A=C²/BZ⁴, with real coordinates
ordered `(x1,x2,y1,y2)` and B equal to the identity except B12=theta.
For `alpha_A=dx1 wedge dy1=(i/2)dz1 wedge dbar(z1)`, the periods in order
`(12,13,14,23,24,34)` are

    (0,1,0,sqrt(2),0,0).

These are computed by the six exterior 2x2 determinants, retaining the
coefficient basis `(1,sqrt(2))`, not rationalizing the lattice. If a scalar
c times this vector is rational, its13 coordinate makes c rational; its23
coordinate then forces c=0. The ray is irrational. Also alpha_A²=0, directly
from the repeated exterior factors. This torus is not asserted projective.

### 4.1 Explicit exact finite-regularity representatives

For a width w=1/8 or1/16 put a=1/4−w,b=1/4+w. For an integer j>=2 define
on the circle a function supported in `[a,b] union [1−b,1−a]` by

    h_w(y)=c_w ((y−a)(b−y))^j       on [a,b],
    h_w(y)=h_w(1−y)                on [1−b,1−a],
    h_w(y)=0                      elsewhere,
    c_w=[2 integral_a^b ((y−a)(b−y))^j dy]^-1.

All coefficients, breakpoints and normalization integrals are rational.
Each h is nonnegative, even, has total mass1 and is C^(j−1). It vanishes
on the open neighborhood `distance(y,(1/2)Z)<1/8`. Positivity follows
because both factors inside the supported interval are nonnegative;
endpoint multiplicity j supplies the stated regularity. Our executable
checks j=2,3,4. This is **not** the source's smooth C-infinity bump family.
Finite regularity suffices for closed positive currents and the exactness
argument below; the source's smooth metric estimates are not invoked.

The forms `h_w(y1)alpha_A` are closed because their exterior derivative has
two dy1 factors, semipositive because h_w>=0, and invariant under z->−z.
They vanish in neighborhoods of all fixed points, whose y1 coordinates
lie in `(1/2)Z`. Thus they descend on the smooth quotient and extend by
zero near the exceptional divisors of the Kummer resolution. This gives
actual finite-regularity positive currents, not only cohomology vectors.

For k=h_(1/8)−h_(1/16), let H(y)=integral_0^y k(s)ds. The exact piecewise
primitive checker retains continuity constants. Equal total masses give
periodicity; evenness gives oddness; each half-circle has equal mass1/2,
so H vanishes near both0 and1/2. Consequently `-H(y1)dx1` also descends
and extends by zero, and

    d(−H(y1)dx1)=k(y1)dx1 wedge dy1=T_(1/8)−T_(1/16).

The sign follows from `−dy1 wedge dx1=dx1 wedge dy1`. At y=5/32 the wider
bump is strictly positive and the narrower one is zero. The currents are
therefore distinct but cohomologous. Their common class pulls back to the
class with the displayed irrational periods. Class equality does not imply
equality or rigidity of representatives. Conversely this observer has not
constructed an algebraic cycle, a Ricci-flat metric or a GH limit.

## 5. Native interfaces, hostile controls and reopening

`apoly/theory326_wave41.py` exports `fixture(mode)`, `receive_packet(packet)`
and `audit()`. Modes are `marked-root`, `stacky-line`, `kummer-current`.
The last two accept integer characters−4..4 and bump powers2..4 respectively;
these are resource caps, not mathematical impossibility bounds. The first
mode supplies only the frozen cubic/quartic receiver. Floats, booleans in
integer slots, changed coefficient/receiver labels, unknown fields and
requests to certify a global conjecture are rejected. Inputs/results are
copied. The complete13-test suite checks symbolic identities, all supported
character/power values, source-point perturbation, orientation, support,
normalization, periods and strict guards.

Reopen the marked-root result after changing compiler/output order, n,
coefficient characteristic or source open. Reopen the stacky packet after
changing weights, group, representation or framing. Reopen the current
packet after changing lattice, theta, regularity, quotient or support near
fixed points. Rationalizing theta or dropping overlap/pole/isotropy data is
not an innocuous fold.

The Wave41 summary's earlier `screened, no dock` dispositions for33488 and
33632 were bounded intake judgments, not no-path theorems. The present
objects reopen them with actual transition and current data. The same
summary's33491 contact remains wrong geometry for the old octic map; we
reuse its sheet-boundary discipline, not its target geometry. Other Wave41
contacts remain advisory:33537 needs an actual nonabelian local-system
receiver;32599's modified singular0-cycle RR group is not the native
higher-Chow regulator;32065 requires explicit Prym maps/degree data;33808
does not automatically supply the condensed client's nonsplit realization.
These four observations are packet-level triage only, not new primary-source
theorem adjudications. Hodge papers35157/34437 and the KE/Artin lanes were
left to the independently assigned readers.

All three families retain `automatic_promotions=0`. No atlas, grammar,
roadmap, standing benchmark or global theorem is changed by this packet.
