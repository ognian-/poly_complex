# Theory327 — boundary reconstruction, nonsplit stack modules and smooth currents

Orthogonal geometric/corpus advisory lane. Baseline repository commit
`178580730367ed6e159134840d6da87153a1aced` (Theory326 closure); inherited
atlas/grammar: Theory326. The root alone performs authoritative integration.
`automatic_promotions=0`. The source mirror is read-only.

## Frozen local questions and authority

The following questions are frozen before the new executable implementation.
They are manual successor questions, not autonomous search discoveries, and
the candidate mathematical mechanisms were already visible during planning.

1. Can a finite-chart quartic marked root be reconstructed coefficientwise,
   retaining critical and omitted unramified branches rather than collapsing
   them to one discriminant predicate?
2. Can an actual nonsplit stacky tangent bundle be supplied with all overlap
   transitions, an inertia check, and a non-splitting obstruction?
3. Can the Kummer representative pilot be made genuinely smooth, with explicit
   derivative bounds and a circle Green potential, without invoking a
   Ricci-flat metric or GH-collapse theorem?

Success means receiver-local written constructions and exact symbolic
companions. The roots, coefficients, support, markings, regularity, variance,
isotropy and source version remain part of each receiver. A branch excluded
from one receiver is a bounded residual, not a universal no-path statement.
All companion outputs for one mechanism constitute one mathematical family.

The source contacts are inherited Wave41 pins: the marked-root compiler and
finite/affine boundary mechanism of `2609.33491`; the Cox quotient, framing,
stacky integrality and rank-bounded splitting mechanisms of `2609.33488`;
and the smooth Kummer current construction of `2609.33632`. The proof below
will distinguish these contacts from independently derived local mathematics.
No general source classification or exceptional global polynomial claim is
re-audited or promoted by this lane.

## 1. A branch-aware inverse, not another missing-sheet count

Fix the literal quartic compiler

    p=1+xy,
    Phi(T)=(1-yT)^3(pT-x)
           +(pT-x)^2[4y(yT+1/2)+z3(pT+x/2)+z4 T²],
    P(T)=qT⁴+rT³+cT²+T-b,             q!=0.

The target output order here is `(q,r,c,b)`, not the earlier source's
`(C3,C4,A2,A0)` order. All signs refer to this displayed P. Work over Q
for the executable rational companion, and over C for the written chart.
A supplied finite marking obeys `P(t)=0`, `a²=P'(t)`. We do not infer it
from a bare root or an unmarked discriminant.

When `ta!=0`, define

    x=t/a, y=(1-a)/t, p=1/a,
    z3=2(x-2x²y-b)/x³,
    z4=[c+y+10xy²+6x²y³+(3/2)xp²z3]/x².

Expanding the compiler gives

    A0=x-2x²y-x³z3/2,
    A2=-y-10xy²-6x²y³-(3/2)xp²z3+x²z4.

Hence the constant and quadratic coefficients agree, as does the fixed
linear coefficient1. The marked source identity gives `Phi(t)=0` and
`Phi'(t)=a²`. The remaining difference is `dq T⁴+dr T³`. Its value and
derivative at t form the matrix

    [[t⁴,t³],[4t³,3t²]],       determinant=-t⁶!=0.

Thus both remaining coefficients agree. This is an explicit coefficientwise
inverse on the supplied marked finite chart, not merely a cardinality claim.
The companion expands all five coefficients again after reconstructing the
point. For the Laurent escape targets

    (q,r,c,b)=(1,0,-2t²,t-t⁴), a=-1,

it returns the entire inverse family
`(-t,2/t,12/t²-2t,1-8/t³)` for each admitted rational nonzero t.

There are two different omitted cases and one removable branch:

* At a=0 the root is critical. A finite source marking would be `1/p`,
  which cannot vanish. The receiver returns a critical boundary residual.
* At t=0, P forces b=0 and `a=±1`. The `a=-1` inverse has
  `y=(1-a)/t=2/t`: a genuinely omitted branch. Its fibre Jacobian is
  `2aP'(t)=-2`, so this omission is not ramification.
* At t=0,a=1 the unique retained point is
  `(x,y,z3,z4)=(0,-c,r-7c²,q-c³)`. Substitution gives P exactly. The
  identity `(a-1)(a+1)=P'(t)-1` gives the removable expression
  `y=-(2c+3rt+4qt²)/(a+1)` and limit `-c`.

The fibre Jacobian for equations `(P(t),a²-P'(t))` is triangular,
`[[P'(t),0],[-P''(t),2a]]`, with determinant `2a³` on the marked chart.
This classifies the tested branch independently of chart smoothness.

Exact falsifiers: a wrong root/marking fails the two defining identities;
perturbing reconstructed coefficients fails the complete compiler residual;
dropping the omitted marking erases the explicitly nonzero pole numerator.
The executable rejects q=0: the infinity chart and a general fibre enumeration
remain a named reopening task. No generic source normalization or monodromy
theorem, nor a new Jacobian-conjecture claim, is needed for this inverse.

## 2. Actual nonsplit tangent modules on a stacky plane

For k=2 or3 set

    X_k=P(1,1,k)=[(A³-{0})/Gm],
    lambda(u,v,w)=(lambda u,lambda v,lambda^k w).

The rank-two bundle is the actual tangent bundle of this smooth stack.
Its frame bundle is a principal GL2 bundle. The coordinate torus action
differentiates to its tangent action and commutes with frame changes;
choose the tangent coordinate basis over `(u,v,w)=(1,1,1)` as framing.
We do not execute a Tits-building classification.

The first two charts have coordinates `(a,b)=(v/u,w/u^k)` and
`(c,d)=(u/v,w/v^k)`. The third is the atlas `(s,t)=(u/w^(1/k),v/w^(1/k))`
with residual `mu_k(s,t)=(zeta s,zeta t)`, `zeta^k=1`. Chart overlaps obey

    c=a^-1, d=b a^-k,
    a=t/s, b=s^-k,
    c=s/t, d=t^-k.

Tangent vectors transform by their genuine Jacobians:

    J_uv=[[-a^-2,0],[-k b a^(-k-1),a^-k]],
    J_wu=[[-t/s²,1/s],[-k s^(-k-1),0]],
    J_wv=[[1/t,-s/t²],[0,-k t^(-k-1)]].

Their determinants are `-a^(-k-2)`, `k s^(-k-2)` and `-k t^(-k-2)`.
They are invertible on their stated overlaps. Direct Laurent multiplication
gives `J_uv(t/s,s^-k) J_wu=J_wv`, and swapping u,v gives the actual inverse.
These identities give the triple cocycle, not three coincident numerical
evaluations. The third atlas's tangent action is `xi -> zeta xi`.
The identity `J_wu(zeta s,zeta t)zeta=J_wu(s,t)` holds modulo `zeta^k=1`.
The code checks every Laurent coefficient of all these equations.

The infinitesimal gauge vector `(u,v,kw)` is everywhere nonzero. Quotienting
the tangent space of the Cox open by this vector gives the exact Euler sequence

    0 -> O -> O(1) plus O(1) plus O(k) -> T_Xk -> 0.

In the u chart the quotient differential is
`[[-a,1,0],[-kb,0,1]]`: it kills `(1,a,kb)` and has a unit rank-two minor.
The other charts follow similarly. Therefore for `h=c1(O(1))`,

    c(T_Xk)=(1+h)²(1+kh),
    c1=(k+2)h, c2=(2k+1)h².

Here h² is not zero: the honest morphism
`P² -> X_k`, `[U:V:W] -> [U:V:W^k]`, pulls O(1) back to O_P²(1), whose
square evaluates to1 on P². No stack integration normalization is hidden.
Every algebraic line bundle on X_k is O(j), j integer. Indeed the Cox open
has trivial Picard group (divisors extend to the factorial A³ across a
codimension-three complement), its invertible regular functions are constants,
and equivariant structures on a trivial line are precisely Gm characters.

If T_Xk were a direct sum of two line bundles, integers A,B would satisfy
`A+B=k+2`, `AB=2k+1`. Their discriminant is `k(k-4)`, equal to -4 or -3.
This is impossible even over real A,B. Thus the bundle is nonsplit, not only
non-diagonal in a chosen frame. This proof is not a bounded integer search.
The source's splitting example requires `rank < base dimension`; here2=2,
so that theorem's hypothesis fails, with an explicit mathematical obstruction.

At the stack point `[0:0:1]`, inertia acts on the tangent fibre by
`diag(zeta,zeta)`, not trivially. A pullback bundle from the coarse space has
trivial inertia; hence this tangent bundle cannot be that pullback. At k=2
its determinant has trivial inertia although the full fibre does not. This
is an exact hostile to using determinant or coarse rank as a descent checker.

Reopen for other weights, characteristic dividing k, different quotient,
representations, framing or coefficient theory. The executable weight cap2,3
does not say all other tangent bundles split or that no other client exists.

## 3. Smooth Kummer representatives with an explicit Green potential

Use precisely the marked irrational torus of Theory326:
`A=C²/BZ⁴`, real coordinates `(x1,x2,y1,y2)`, with B the identity except
`B12=sqrt(2)`. Let `alpha_A=dx1 wedge dy1`. Its integral-lattice periods,
in order `(12,13,14,23,24,34)`, are `(0,1,0,sqrt(2),0,0)`. Their ray is
irrational: the13 entry forces a rational scaling, and the23 entry then
forces that scaling to zero if all periods are rational. The form is
semipositive of type(1,1), nonzero and square zero. No projectivity is assumed.

Define the actual smooth seed and normalization

    rho(t)=exp[-1/(1-t²)] for |t|<1, and0 otherwise,
    I0=integral_-1^1 rho(t)dt,
    h_w(y)=[rho((y-1/4)/w)+rho((y-3/4)/w)]/(2w I0),

first on `[0,1]` and then periodically. Take w in `{1/8,1/16,1/32}`.
The two supports are disjoint, h_w is even, nonnegative and has mass1.
It vanishes on `distance(y,(1/2)Z)<1/8`. Its normalization is an exact
defining positive integral, **not** a claimed exact rational value or an
unperformed numerical quadrature.

Here is an all-order regularity and quantitative bound. For
`r=(1-t²)^-1`, write `rho^(j)=P_j(t,r)exp(-r)`. Starting with P_0=1,

    P_(j+1)=partial_t P_j +2t r² partial_r P_j -2t r² P_j.

All P_j are finite integer polynomials. Each boundary derivative is zero
because a polynomial in r times exp(-r) tends to zero as r tends to infinity.
Hence the zero extension is C-infinity. If `P_j=sum c_ab t^a r^b`, then
`r^b exp(-r)<=b!` and `|t|<=1` give the explicit integer bound
`D_j=sum |c_ab| b!`. In particular `D_0=1,D_1=4,D_2=148`.
On `|t|<=1/2`, rho is at least exp(-4/3)>1/4; the latter inequality is
certified by the rational degree-six exponential sum plus its geometric
tail after degree seven. Thus `1/4<I0<2` and

    ||h_w^(j)||_infinity <= 2 D_j w^(-j-1).

The checker emits the complete P_j and bounds for j<=6, a resource cap;
the written recurrence and regularity proof are all-order statements.

For distinct widths w1,w2, put `k(y)=h_w1(y)-h_w2(y)` and
`H(y)=integral_0^y k(s)ds`. Equal masses make H periodic. Evenness and
equal half-circle masses make H odd and zero near both0 and1/2. The smooth
forms `h_w(y1)alpha_A` descend through the free ±1 quotient and extend by
zero near the Kummer exceptional divisors. The primitive also descends, and

    T_w1-T_w2=d[-H(y1)dx1].

The forms are distinct: between the smaller and larger support endpoints
only the larger bump is positive. They lie in the same irrational class;
the exact primitive retains the exceptional-neighborhood guard.

Now use the explicit mean-zero periodic circle kernel

    G(y)=(y²-y+1/6)/2,  0<=y<=1,
    -G''=delta_0-1, integral G=0,
    Phi=-G*k, so Phi''=k and integral Phi=0.

The endpoint derivative jump is -1, which fixes the distributional sign.
G is even periodically, so Phi is even. Its derivative is H: both have
derivative k and vanish at0 by parity. Therefore Phi is locally constant
near the fixed-point levels. It descends and extends *by the corresponding
local constants* over exceptional neighborhoods; it need not be zero there.
With `d^c f=-df composed with J`, our real-coordinate convention gives
`d^c Phi=-H dx1` and `dd^c Phi=k dx1 wedge dy1`. Thus the representative
difference has an explicit smooth global potential on the Kummer resolution.

The exact extrema `G(0)=1/12`, `G(1/2)=-1/24` and `|G'|<=1/2`, together
with `||k||_L1<=2`, give

    ||Phi||_infinity<=1/6, ||Phi'||_infinity<=1.

These are scalar circle/torus-coordinate estimates, not norms in an unknown
Ricci-flat metric. Since Phi''=k, higher derivative estimates follow from
the displayed bump bounds. The Fourier modes of the mean-zero circle have
eigenvalues `(2 pi n)²`; hence

    ||Phi||_L2 <= ||k||_L2/(4pi²),
    ||k||_L2² <= 2(||h_w1||_L2²+||h_w2||_L2²)
                <=4/w1+4/w2.

This proves the Green bound without a sampled spectrum. It supplies smooth
representative and potential data invisible in cohomology alone. It does
not produce a Ricci-flat metric, prove a GH limit, invoke the source's
metric/rigidity equivalence, rationalize the class or construct an algebraic
Hodge cycle. A Green inverse on another geometric metric remains a separate
producer, not a substitute for this explicitly normalized circle operator.

## 4. Source intake, guards, validation and residuals

The root confirmed the fresh blind packets frozen before the new conditioned
source intake. The frozen `theory327-blind-halo.json` hash at this intake was
`780ebb783110a5df568cc1bcb7f3a787716c2e5ce0e04a59754816599cde09c5`.
No blind agent was contacted and no mirror file was changed.

Primary source/version pins, all inherited mirrored v1:

| Source and selected anchors | SHA256 |
|---|---|
|33491 `sections/marked-root.tex`, `eq:compiler`, `eq:low-coefficients`, `eq:marked-chart`, `eq:root-derivative`, lines9–117 and finite/zero-root arguments179–196|`f1a9dcc45e2bf6650a9240a6a6b5f727e9d363e149f1203b31c30cab2bcc8b58`|
|33491 `sections/normalization.tex`, `eq:uv-reconstruction`, `eq:boundary`, lines98–170|`f15243d458b0ae0f19637304eb6b11bb1b68a0ebb7f4293cbeed4bba4ab8b3e6`|
|33488 `main.tex`, framed stacky theorem1554–1580, weighted quotient and strict low-rank condition1850–1870|`646a63409463aec1247a1702a0ef83acb72ac56144e3b1ed072a16ecbac2d8d3`|
|33632 `rigidity_gh_k3_draft.tex`, smooth Kummer construction1775–1841|`98cce251be87af03b3107f7a1fb0db6948d2f1d0f6b09e141abdd3fabc98e334`|

The quartic inverse derives different, low-coefficient reconstruction formulas
and a complete remaining-coefficient determinant. The tangent bundle is a new
explicit receiver at the source splitting threshold, not a claimed theorem
from a piecewise-linear label. The smooth family realizes the source's
regularity requirement with new explicit derivative and Green bounds; the
source's global metric theorem is not used. These are three mathematical
families, not the number of generated examples or receipt leaves.

`apoly/theory327_geometric.py` supplies strict literal `fixture(mode)`,
`receive_packet(packet)` and `audit()` entry points for the three modes.
Unknown fields, coefficient/receiver changes, boolean or float integer slots,
erased marking/isotropy/neighborhood data, rationalized theta, changed widths
and unsupported weights/orders are rejected. Outputs and inputs are copied.

Hostile controls distinguish a critical root from an unramified omission,
a retained zero branch from its omitted opposite marking, determinant inertia
from full-fibre inertia, same class from same representative, and explicit
circle Green data from a missing geometric metric. The strongest successor
tasks are infinity-chart reconstruction and exact fibre enumeration, building
data for this actual nonsplit object, and metric-dependent Green comparison.
The all-order smooth formula needs no new formal kernel for its current scope;
kernel-checking a reusable Laurent cocycle or distributional-circle identity
would be a selective future formalization, not a prerequisite disguised as
already completed. No atlas, grammar, runtime, benchmark or roadmap writes are
performed by this lane.

Validation: all16 focused tests passed with
`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python apoly/test_theory327_geometric.py -v`.
A separate Sage rational-function reconstruction, without importing the new
module, gave zero for the generic quartic compiler residual, and independently
differentiated tangent chart maps gave the zero triple-overlap residual.
These computations certify their exact algebraic targets; they do not replace
the written quotient, Chern, smoothness or distributional Green arguments.
