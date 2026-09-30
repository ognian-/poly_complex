# Theory337 — actual rectangular covering transfer and integral AW correction

Baseline: `9e06002200d13e8e014ff57dd8d13ed7409696e6` (Theory336
closure). The prospective questions Q1/Q2 were frozen in
`theory337-questions.json`, SHA-256
`56fd77f05af205a8344f0a6709f80bf205299cb75309e8de914597f03d1ee772`,
and the prospective source contacts in `theory337-source-probes.json`,
SHA-256 `3ae2b72ccd2a082a4e5a509cd2ede08236b805d6d08ec2c676843ceaf46302d6`,
before constructor code. Native discovery and proof precede corpus reading.
This attacker packet is advisory to root adjudication; `automatic_promotions=0`.
The post-blind intake is frozen separately in `theory337-corpus-overlap.*`;
the blind packet's SHA-256 is
`7f6e41f7bd5e7ef8d23684f9c5193c9cadc367f602bf9a4d14db5918add5af93`.

The construction is a genuine covering with a different source mesh, not
Theory335's same-grid PL representative renamed as a cover. It supplies
addressed native cell lifts, their ordering signs, actual chain transfer,
full native deck identities, and an integral edge-local correction for the
ordinary ordered AW projection formula. Rational normalized trace exists;
for a nontrivial cover it has a denominator obstruction even on integral
closed one-cohomology classes.

## 1. Actual carriers, map and coefficient guards

Let N>=3 and let p,q be positive integers. Use the actual positively
diagonally triangulated rectangular lattice quotient

    S = R^2/(pN Z cross qN Z),   X = R^2/(N Z cross N Z).

Every unit square has positive geometric triangles
`[(i,j),(i+1,j),(i+1,j+1)]` and
`[(i,j),(i+1,j+1),(i,j+1)]`. Retain their integer lifts, quotient vertex
coordinates, global row-major ordered simplex bases and signed face
incidences. The chain orientations are the permutation signs taking the
geometric orders to the global vertex orders. Both carriers are oriented
by dx wedge dy. The chain/cochain coefficient ring is Z.

The actual map is

    pi:S -> X,   [x,y] -> [x,y].                              (1)

Its source lattice is a sublattice of its target lattice, so it is a
covering of degree d=pq. Its deck group is Z/p cross Z/q, acting by
translations `(iN,jN)`. Equivalently, normalizing both rectangular tori to
R^2/Z^2 makes the map `(u,v) -> (pu,qv)`. The positive degree is pq; it
is not a determinant of an unrelated same-grid chain representative.

The condition N>=3 ensures that a native simplex never has two quotient
vertices identified by pi and that its projected vertices determine its
retained target simplex. Thus pi is an actual simplicial covering on
the underlying unoriented complexes. It need not preserve the two global
vertex orders. No map is declared simplicial as an ordered AW map merely
because it is simplicial as an unoriented complex.

The independent `rectangular_mesh` constructs S and X. It does not change
Theory334's public `triangulation` bounds. The native boundary, differential,
cup, periods and fundamental evaluation functions from Theory334 are
necessary reusable algebraic inputs, not replayed receipts. The preceding
Theory336 native-gauge construction is preserved unchanged: its SHA-256 is
`40e310a27b59818d55d8403b918552dae614fab107298c3ec6b22ddfc906bc89`,
and its proof's SHA-256 is
`cef87ffd6a9c83274db69ed56b4f70dace30a6e54f7eab85a4ff5e1693429344`.
No new claim here depends on rerunning that gauge construction.

## 2. Signed native sheet transfer and its chain equations

For a source ordered simplex s=[v0,...,vk], k=0,1,2, let t be the ordered
target simplex with these projected vertices and let eps(s) be the
permutation sign of `[pi(v0),...,pi(vk)]`. Define

    pi_*(s) = eps(s) t,
    T(t) = sum_{s over t} eps(s) s.                          (2)

There are exactly pq lifts of every actual target simplex. For each lift
retain its source cell index, actual source vertices, sign, and sheet
address. An address is obtained from the source preimage of the least
target vertex: if its source coordinate is (x,y), the address is
`(floor(x/N),floor(y/N))`. For each target simplex these addresses enumerate
every element of `{0,...,p-1} cross {0,...,q-1}` exactly once. Across a
periodic face the same sheet label need not persist; actual incident
face occurrences, not an assumed constant label, determine the boundary.

Proof that pi_* and T are chain maps. Projection respects the actual
simplex face maps; the permutation signs convert their ordered boundary
orientations. For transfer, every lifted incidence of a target face is
the corresponding face of exactly one lifted incident target simplex.
The covering identifies those oriented face incidences locally. Summing
all signed lifts therefore gives

    partial pi_* = pi_* partial,
    partial T = T partial.                                 (3)

This uses a lift of each cell and its actual incidence, not just a
quotient vertex count or a homological rank comparison. On a target
simplex, (2) yields pq copies with eps(s)^2=1, hence

    pi_* T = pq Id.                                        (4)

On a source simplex, the composite T pi_* sums all its deck translates.
The signed deck map taking s to another lift s' has sign
eps(s)eps(s'), because its projection is the same oriented target
simplex. Consequently, with the actual signed deck chain actions g_*,

    T pi_* = sum_g g_*.                                    (5)

Both (4) and (5) hold in every native chain degree 0,1,2, not only after
passing to homology. The positively oriented fundamental chains satisfy
`pi_*(z_S)=pq z_X` and `T(z_X)=z_S` by the same local orientation argument.

The computational companion stores sparse signed cell columns rather
than large fitted matrices. It checks (3)-(5) exactly in the actual
cell bases and retains the addressed sheets and deck maps. Its public
`cover` function reconstructs all of those arrays; certificate output
stores their canonical digests and compact diagnostics.

## 3. Cochain transfer, periods and a strict induced-order formula

Dualize (2): let P=pi_*^*:C^k(X;Z)->C^k(S;Z) and
t=T^*:C^k(S;Z)->C^k(X;Z). Equations (3)-(5) give

    delta P=P delta,   delta t=t delta,
    t P=pq Id,         P t=sum_g g^*.                       (6)

The loops used for periods are the literal horizontal/vertical native
chains, with source lengths pN,qN and target lengths N,N. Lifting all
horizontal target edge occurrences traverses q copies of a complete
source horizontal loop; the p horizontal sheets concatenate. Similarly,
the vertical lifts traverse p copies of a complete source vertical loop.
For closed source b and closed target a this proves

    periods(Pa)=(p*r,q*s),  periods(a)=(r,s),
    periods(tb)=(q*u,p*v),  periods(b)=(u,v).                (7)

These are consequences of the actual loop lifts. They are not definitions
of the transfer. The companion evaluates the actual arrays independently
of the predicted period multipliers.

On each lifted source triangle, order its vertices by their projected
target vertex order instead of by the source order. Define cup_pi by AW
in that order, converting back to the source oriented simplex by its
permutation sign. Since target a is constant across the addressed lifts
of any target edge, the sheet sum has the strict formula

    t(Pa cup_pi b) = a cup tb.                              (8)

This is equality of native target two-cochain arrays. It is not a claim
that ordinary source AW has the same formula.

## 4. Explicit edge-local integral correction for ordinary AW

Let a be a closed integral target one-cochain and b a closed integral
source one-cochain, and write x=Pa. For an actual source ordered edge
e=[u,v], u<v, define

    H_pi(x,b)(e) = -x(e)b(e) if pi(u)>pi(v),
                   0        if pi(u)<pi(v).                (9)

This is a literal integer on every retained source edge. It is bilinear
and uses precisely the edge-order reversal indicator of the actual cover.
Then

    x cup b - x cup_pi b = delta H_pi(x,b).                 (10)

Full local proof. On a source ordered triangle [0,1,2], closedness gives
`x02=x01+x12` and `b02=b01+b12`. Put A=x01, B=x12, C=b01, D=b12.
The ordinary value is AD. The following table lists the actual target
order, the signed induced-order value and the boundary of (9).

| Target-induced order | Signed cup_pi | delta H_pi = AD-cup_pi |
| --- | --- | --- |
| 012 | AD | 0 |
| 102 | A(C+D) | -AC |
| 021 | (A+B)D | -BD |
| 120 | -B(C+D) | AD+BC+BD |
| 201 | -(A+B)C | AD+AC+BC |
| 210 | -BC | AD+BC |

For example, order 120 reverses source edges 01 and 02, so its boundary
is `-AC+(A+B)(C+D)=AD+BC+BD`. Order 210 reverses all three edges, giving
`-BD+(A+B)(C+D)-AC=AD+BC`. This exhausts the six cases and establishes
(10) on every actual lifted triangle, including quotient seams.

Transfer (10), use (6) and (8), and retain the resulting target filler:

    K_pi(a,b)=t H_pi(Pa,b),
    t(Pa cup b)-a cup tb = delta K_pi(a,b).                 (11)

Thus the integral ordinary AW projection formula holds after a specified
native coboundary, and hence in cohomology. No division, fitted incidence
solution or unspecified primitive is used. All closed cohomological
projection products in native degrees 0,1,2 follow: the only nontrivial
ordering correction is the 1,1 case above; any closed degree-zero input
is constant on the connected carrier, making the other permitted products
strict. An all-degree/nonclosed cochain projection homotopy is not claimed
or implemented. Nonclosed input is explicitly rejected by (11)'s receiver.

For the default N=3,p=q=2, target
`a=2 alpha_X-beta_X+delta(i-j)` and source
`b=alpha_S+2 beta_S+delta(i+2j)`, the native target defect has twelve
initial zero entries followed by `(8,8,8,8,3,3)` in the retained ordered
triangle basis. Its fundamental evaluation is zero. The actual target
edge filler is

    (0,0,0,0,4,1,0,0,0,12,4,0,0,12,4,0,0,0,0,0,0,0,0,0,0,0,0).

Its native differential is exactly the emitted defect. Strict ordinary
AW projection therefore fails on this supplied default; the repaired
integral statement (11) holds. On the source, 12 of 72 triangle entries
of the ordering defect are nonzero, with l1 norm 42.

## 5. Rational normalized trace and exact integral obstruction

After extending scalars to Q, define tau=t/(pq). The full native cochain
identities in (6) give

    tau P=Id,      P tau=(1/(pq)) sum_g g^*.                (12)

The right side is the actual signed deck average, not a positive
unoriented average in an arbitrary simplex basis. Dividing (11) also gives

    tau(Pa cup b)-a cup tau(b)=delta(K_pi(a,b)/(pq)).        (13)

The normalized trace is not Z-valued on all integral cochains if pq>1:
the delta function at source vertex zero transfers to the delta function
at target vertex zero, so its normalized value is exactly 1/(pq).
The obstruction persists on closed integral cohomology classes. The
actual source winding cocycles have periods `(1,0)` and `(0,1)`, so (7)
gives normalized trace periods `(1/p,0)` and `(0,1/q)`, respectively.
If p>1 use alpha_S; otherwise q>1 and use beta_S. A nonintegral native
period cannot be changed by an exact one-cochain, so no integral
representative exists even after an exact gauge change. For the default
four-sheet cover this gives period 1/2, in addition to the vertex value
1/4. When p=q=1 the cover is the identity and normalized trace is integral.

## 6. Runtime scope, independent reconstruction and hostile controls

The strict literal interface is
`NativeRectangularTorusTransferInput-v1 -> NativeRectangularTorusTransfer`.
Stable public entry points are `fixture`, `analyze`, `receive_packet`,
`execute`, `certificate`, `_certificate`; reconstructible helpers include
`rectangular_mesh`, `cover`, `pullback_cochain`, `transfer_cochain`,
`projection_comparison`, `normalized_trace` and sparse cell-column operations.
Modes are `chain-transfer`, `projection-formula`, `normalized-trace`.

The written theorem uses arbitrary N>=3 and positive p,q. The bounded
literal receiver instead requires N in {3,4,5}, p,q in {1,2,3}, and
closed integral a,b with entered edge values in [-64,64]. Derived native
cochain values and rational denominators are not reparsed under those
input bounds. Both actual supplied carriers and every fixed map, sheet,
coefficient, ordering, orientation, normalization and authority field
must equal the reconstructed literal fixture. Boolean/float lookalikes,
unknown fields, altered winding/lifts/incidences, missing sheets,
nonclosed cochains, unsigned transfer and integral divided-degree claims
are not accepted. Input and returned structures do not alias callers.

The independent test suite reconstructs every target cell lift by adding
the actual integer sheet shifts to target cell coordinates. This differs
from the implementation's source-cell inversion construction. It checks
native boundaries and both transfer identities on every basis cell for
an actual six-sheet rectangular cover; reconstructs the signed deck sum
directly from translated source vertices; checks the local formula for
all six vertex permutations; reconstructs full native projection arrays
for arbitrary exact components; and checks bilinearity and rational
trace identities. Deliberately unsigned transfer fails an explicit
degree-one chain equation, while a deleted sheet breaks pi_*T=pq Id.

Ten tests pass. The certificate includes eight grid/sheet controls,
including identity, one-axis covers, unequal rectangular sources and
degrees up to six. The derived result for a mode is less than 10KB:
source-cell arrays are reconstructible and hashed rather than repeated
inside every derived receipt. Source and target literal inputs remain
fully supplied.

## 7. Authority, unchanged clients and successor debt

This packet provides written unrestricted native combinatorial proofs
with bounded exact computational companions and independent algorithmic
reconstruction. Root/peer adjudication is separate; it is not itself a
Lean-kernel proof or an automatic atlas promotion.

No algebraic variety, Chow cycle, proper-map cycle producer, general
Gysin package, arbitrary-subdivision functor, all-arity operation,
nonclosed projection homotopy, solid/perfectoid comparison or standing
hard gate is supplied. The existing Theory334--336 claims and evidence
are unchanged. Corpus receipts are a separate post-blind intake packet.

The strongest successor is compatible transfer across a tower of
different rectangular base meshes, retaining signed sheet-composition
and the composition law for K_pi. A second precise debt is the full
nonclosed AW change-of-order homotopy: degree-(2,1) and degree-(1,2)
terms must be retained rather than extrapolating the closed 1,1 filler.
The present finite covering is an actual native producer on which those
questions can now be tested.
