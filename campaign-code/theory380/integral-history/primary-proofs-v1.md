# Theory380: operations, integral phases and retained real history

Advisory receiver mathematics, pending independent reconstruction and root
adjudication. Five results below leave their broader registered parents open.
No automatic promotions or native composition ports are claimed. Six questions
and actual current-atlas searches were frozen before constructor choice.

## 1. Entire positive half-square of the original Work2 receiver

Retain exactly the original addressed cubical three-skeleton X3, 324 three
cells,486 two cells and85 period equations. Put the four compact periods at
(1/9,-1/10,1/11,-1/12), and the puncture periods at(a,b,-a,-b) on the actual
labels0,1,40,41; every other puncture period is zero. Arbitrary added integral
cochains and exact real cochains leave the correction radius invariant. For
0<=a,b<=1/2, set M=max(a,b) and h=1/243. Then the full original optimum is

    R=max(h,M/8,min((a+b)/14,(1-M)/8)).

This includes adjacent integer sectors, not just an improvement of one LP.
For every integral correction J its puncture periods n_i are integers. Every
single-star boundary has l1 norm8, hence R>=M/8 independently of n_i; the first
compact coordinate torus has norm27 and distance(1/9,Z)=1/9, hence R>=h. If
n_0=n_1=0, the sum of the two adjacent star boundaries has norm14, giving
R>=(a+b)/14. Otherwise a nonzero n_0 or n_1 gives R>=(1-M)/8. This proves the
minimum of the two alternatives as a lower bound for *every* integer sector,
without restricting the remaining puncture/compact integer choices.

For the upper bound order a>=b, then use five polygons: b<=3a/4 separated by
a=8/243; b>=3a/4 and11a+4b<=7 separated by a+b=14/243; and11a+4b>=7. Their
laws are h,a/8,h,(a+b)/14,(1-a)/8. The first four use fixed integral J=0. The
last uses J=s_boundary0-s_boundary40. Reflection exchanges a,b and the relevant
J. `work2-half-square-v1.json.gz` contains all34 exact rational vertex pilots
of these10 polygons, each with J, all486 primitive coefficients, all324 residual
coefficients and the85-entry exact dual. These vertices are checked on the
original native complex by the existing exact sector solver and contraction.
Convex interpolation inside each polygon preserves every original equation,
keeps J integral because J is constant on that polygon, and gives the linear
stated norm bound. Combined with the lower argument this proves the formula
on the continuum, not just the34 vertices.

The old boundary11a+4b=7 is an actual integer-sector transition. In particular
R(1/2,1/2)=1/16, whereas the zero integer sector costs1/14. The exploratory
bounded DFS did not always find the best sector before128 solves; its retained
`PARTIAL_BUDGET_OR_EXACT_ORACLE_STOP` rows are not global-optimum certificates.
The fixed-sector proof above repairs that bounded-search blind spot. The
unrestricted84-phase problem, all minimizer orbits and general metric-weight
variants remain open. Integer translates are available by the actual integral
sections; arbitrary sign/quadrant chambers are not all classified here.

## 2. Actual integral multiplicative homotopy for cubical powers

On the infinite cubical cover, subdivision F_m sends vertex v_t to v_(mt) and
edge e_t to sum_(i=0..m-1)e_(mt+i). The integral AW diagonal is
Delta(e_i)=v_i tensor e_i+e_i tensor v_(i+1). Let A=Delta F_m and
B=(F_m tensor F_m)Delta. On a single edge define

    H(e_t)=sum_(0<=j<i<m) e_(mt+j) tensor e_(mt+i), H(v_t)=0.

A direct telescoping boundary calculation gives dH+Hd=A-B: the first terms
sum(v_i-v_0) tensor e_i and the second terms sum e_j tensor(v_(j+1)-v_m)
are exactly the two differences. On n tensor factors use

    H_total=sum_k B_1 tensor ... tensor B_(k-1) tensor H_k
                   tensor A_(k+1) tensor ... tensor A_n.

Its evaluation carries the tensor-map sign (-1)^(sum of input degrees before k).
Regrouping the interleaved target factors into all left then all right factors
adds (-1)^(sum_(i<j) right_degree_i left_degree_j). The resulting telescoping
identity is integral and holds on every cube; no averaging or coefficient
inversion occurs.

Evaluate lifted cochains using their sign characters chi,psi in(Z/2)^4. The
m-power target characters are m*chi and m*psi, so even m kills them and odd m
retains them. Translation of the whole identity gives the same seam signs on
both sides. Dualizing H_total produces K(f,g), degree p+q-1, with exact identity

    F*(f cup g)-F*f cup F*g
      = dK(f,g)+K(df,g)+(-1)^p K(f,dg).

The public `cubical_power_homotopy_v1.py` works on the actual original X3, for
integer cochains, all16 characters, powers1..4 and p+q<=3. It returns the full
cochain K, actual defect and equal checked right side. The proof covers every
basis coefficient;128 sparse changed-cochain tests exercise all characters,
odd/even powers and all admitted degree patterns. Positive and changed inputs
have nonzero defects. Hostiles reject Boolean powers, floats, repeated addresses,
unknown characters and a product requiring degree4. Integer coefficient
naturality permits separately declared base change, but distinct sign systems
coalesce in characteristic2. This provides the first multiplicative homotopy
component, not the associativity coherence/further A-infinity components and
not all multiplicative cone operations or Whitehead/Postnikov comparisons.

Source relation: the continuous comparison/cylinder source2609.21513 retains
actual face labels and endpoints;2609.29967 retains chain-comparison hypotheses.
This explicit diagonal homotopy is independently reconstructed on our actual
cubical receiver. We do not import the sources' entire resolution theorems or
claim their general hypotheses have been discharged.

## 3. All six first Heisenberg normalized2-cycles filled

Consume the already proved rational completed free Lie object in simplicial
degrees0..2 and its weighted generators x,y(weight1),A,B,C,D(weight3),T(weight4).
The prior degree3 generator U has face0 W=[A,T+[A-B,y]-[C-D,x]], all other faces0.

`heisenberg_all_weight7_v1.py` constructs the Lyndon basis of each weighted
piece, embeds it in the free associative algebra over Q, and applies all three
actual degree2 face substitutions. The dimensions for weights1..7 are
2,1,6,12,24,51,126, and the simultaneous-face kernel dimensions are
0,0,0,0,0,0,6. Exact rational matrices and nullspaces produce all six kernels.
Retain U0=old U/W exactly, and choose five complementary vectors from that
kernel; the associative-coordinate rank of the six selected cycles is6.
Adjoin U1..U5 freely in degree3 with faces(cycle,0,0,0), retaining all old
necessary degeneracies. Every face-face identity holds since each cycle has
all faces0;102 generator/face identities are checked. The prior face-degeneracy
identities are unchanged and are used as proved inputs, not re-promoted.

In the Moore complex N_n=intersection_(i>=1)ker d_i, differential d0, degree2
cycles are precisely the joint three-face kernel. Each of its weight7 basis
vectors is now the boundary of a normalized U_i. Thus rational H2 vanishes
through weight7; there are no lower positive-weight cycles. This is stronger
than a single example, but only a bounded weighted portion of H2. Positive
weighted completion makes the substitutions continuous. Each cylinder copy
retains both constant endpoints and the degree3 labels0000,0001,0011,0111,1111.
Higher weights/degrees, all matching maps, a completed acyclic resolution,
integral saturation and the original native/geometric attachments remain.

## 4. An actual EML real recorder, full metric and Hamiltonian suspension

Use the proved global-real shifted cubic EML clone f(t)=t^3+t+1,c=1. The
previous6t^2 macro is an input, so P_k(t)=12k t^2 is available using only integer
multiples, for every nonzero integer k. Define

    H_k(x,y)=(y,P_k(y)-x), H_k^-1(u,v)=(P_k(u)-v,u).

These are globally defined polynomial inverses. Both maps use admitted clone
operations and retain both ordered real inputs; no division by12 or assumed
square-root branch is inserted. This is a genuine real history recorder and
reversible lift of a quadratic folding operation. It is a new declared real
receiver, not a conjugacy to the initialized tag formula or the original376
floor/rho physical state. Erasing the first coordinate identifies(0,1),(1,1)
but gives different next second coordinates12 and11 for k1.

DH=[[0,1],[-1,24k y]], det DH=1, while the full Euclidean pullback metric is
[[1,-24k y],[-24k y,1+576k^2 y^2]], also determinant1 but generally not identity.
At(0,1),k1 it is[[1,-24],[-24,577]]. A scalar Jacobian therefore misses the
actual tensor and heat change: for the target second coordinate v, Delta v=0
but Delta(v composed with H_k)=24k. The map remains nonsingular at the scalar
fold critical point y0 because it keeps the history coordinate. In
characteristics2/3 its nonlinear part collapses to the linear quarter-turn;
real nonlinear folding claims do not transport there.

There is an actual continuous Hamiltonian realization of this *new* recorder.
With the convention X_H=(H_y,-H_x), first rotate by pi/2 using
H_rot=(x^2+y^2)/2, obtaining(y,-x); then flow for time1 under
H_shear=-4k x^3, giving(x,y+12k x^2). Their composition is H_k. Replace these
stages with smooth disjointly supported periodic time bumps of integrals pi/2
and1. Each stage is globally complete, so the resulting smooth time-periodic
Hamiltonian has global return map H_k. The autonomous extended Hamiltonian
p_t+H(t,x,y) on T*(S1) times R2 supplies a suspension with retained time and
conjugate coordinate. This is not a proof of an autonomous planar realization,
or the original prescribed physical forcing, or a finite normal invariant state.

The public exact-rational CLI returns finite iterates, their exact inverse,
iterate derivative and full pullback metric with bit-budget stops. Positive and
changed coefficient/initial-state runs complete; a true budget stop returns a
partial orbit.196 integer inverses and rational pilots were checked. Hostile
float, Boolean coefficient, erased history and zero nonlinear coefficient
inputs reject. A common-event probability test is sharper than determinant:
uniform[0,1]^2 gives probability0 to v<0, but its H_1 pushforward gives
integral_(0..1/sqrt12)(1-12y^2)dy=1/(3sqrt3). Thus volume preservation alone
fails the original normal-state comparison. The Hénon construction is a genuine
new EML/Fold/metric adapter; no original tag, entropy, RDIC or Hodge breakthrough
is inferred.

## 5. Integral Heisenberg lifts and a marked-contact parity obstruction

For the integral group(a,b,c)(u,v,w)=(a+u,b+v,c+w+a v), let
M=[[A,B],[C,D]] have nonzero determinant d. Then

    F_M(a,b,c)=(Aa+Bb,Ca+Db,d c+q(a,b)),
    q=AC binom(a,2)+BD binom(b,2)+BC ab+alpha a+beta b,

with arbitrary integral alpha,beta, is an integral group monomorphism. The
identity delta q=AC au+BD bv+BC(av+bu) is exactly the difference between the
transformed cocycle and d times the original cocycle. Its group index is d^2:
the quotient lattice image has index|d| and the central image has index|d|.
Any other lift with this quotient and center action differs by a homomorphism
Z2 toZ, hence by integral alpha a+beta b.

On the corresponding real Lie group with theta=dc-a db, differentiation gives

    F_M*theta=d theta+(alpha-AC/2) da+(beta-BD/2) db.

Consequently an integral lift preserving the marked standard contact plane
exists exactly when AC and BD are even. The ordinary shear[[1,1],[0,1]] is an
integral group automorphism but has unavoidable half-integral contact defect;
[[1,2],[0,1]] admits beta1 and preserves it. The five changed matrices have
78125 exact bounded group-law checks; the polynomial proof, not that count,
establishes the general statement. The integer-valued binomials are not
polynomials with integral coefficients, and their integrality does not license
division2 in the real EML operation language. This exposes an actual retained
integral-choice/contact bridge, not just an abstract nilpotent group example.
It remains separate from the original Work2 graph presentation, arbitrary
integral BCH completion, and a property-T/reductive building correspondence.
