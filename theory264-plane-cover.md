# Resolving the plane-cover map: multiplicity restores finite-flat transport

Scope: the named Theory248 degree-eight quotient, near t=±2 over C,
rational cycle coefficients. This is a new geometric comparison of the
existing curve models, not a resolution of the octic fourfold.

## The indeterminacy is real

Write h=1−t²/4=R⁸, c⁴=2, and on x=1 set U=y⁴+t/2. The plane curve
has U²=w⁸−R⁸. Near each of the four tacnodes, Theory249's regular
semistable plane model has

    R=w a,  U=w⁴ V,  V²=1−a⁸,  y⁴=w⁴ V−t/2.

There are two nodes w=a=0, V=epsilon=±1 on each of the four tail charts.
Both y and d=c y are units there. The quotient X=c y/w²,
Y=(1−y⁸)/w⁸ maps to Theory262's node coordinates by

    z=w²/d,  s=d a²,  W=[t V+w⁴(2a⁸−1)]/d²,  zs=R².

The equation W²=z⁴−t−s⁴ follows after clearing d⁴=2w⁴V−t and
reducing by V²=1−a⁸, t²=4−4w⁸a⁸. These are exact identities, not
asymptotics. At a node W=t epsilon/(c² beta²), beta⁴=−t/2, hence W²=−t.

Theory263 resolves the target by z,A with s=z A² and R=z A, or s,B
with z=s B² and R=s B. The putative lift A=d a/w is undefined at the
source node: the pullback of the target blowup ideal is (w²,wa,a²),
which is not invertible in the two-dimensional regular local ring.
One cannot simply glue the previously known componentwise quotient maps.

## Eight source blowups give a genuine morphism

Blow up these eight source nodes, obtaining C_t^#. On the two charts:

| Source chart | Map to the resolved quotient | Base parameter |
|---|---|---|
| a=w k | z=w²/d, A=d k | R=w² k |
| w=a l | s=d a², B=l/d | R=a² l |

On the overlap kl=1, AB=1. The displayed W is regular since d is a
unit. Away from the eight nodes the old formula already lifts: on a tail
away from its endpoints s is a unit and B=w/(d a) is regular; on a strict
component away from its endpoints z is a unit. The tail interiors and the
finite affine chart complete this cover. Algebraic identities agreeing on
the dense generic fibre glue these maps to a proper morphism

    phi^#: C_t^# → D_t-tilde.

For clarity, the tail interior includes a chart not covered by finite a.
Write w=R q, U=R⁴v, v²=q⁸−1, y⁴=R⁴v−t/2. On the target tail chart
z=R² xi and v_D=R⁴ nu (where v_D=Y/X⁴), the quotient is

    xi=q²/d,  nu=[t v+R⁴(2−q⁸)]/d⁴.

Here d is a unit near the central tail, so this covers q=0 as well as
every finite q. Substitution verifies nu²=R⁸xi⁸−t xi⁴−1; q=infinity
is covered by the node/blowup charts. This completes the previously implicit
tail-chart part of the gluing argument; no pole is ignored.

The total source is regular (a blowup of a regular surface at smooth
points). Its central fibre has the six old components with multiplicity
one and eight new rational curves with multiplicity TWO. It is normal
crossings but not reduced strict semistable. This cost of making the map
finite is essential, not a harmless change of terminology.

Each new exceptional curve maps isomorphically to one quotient bridge:
A=c beta k is a degree-one projective coordinate. For each fixed target
node label W=lambda there are four source pairs (beta,epsilon). Therefore
each bridge receives four degree-one curves of multiplicity two. The old
two quartic components still map to the finite elliptic component with
degree four each; the four genus-three tails map to the tail elliptic
component with degree two each. All central components have nonconstant
images. Away from the central fibre the quotient is finite of degree eight.
Thus no fibre of this proper map contains a curve; it is quasi-finite and
therefore finite. Both total spaces are regular surfaces, so miracle
flatness makes the finite map locally free, necessarily of degree eight.
The standard commutative-algebra input is [Stacks, Tag 00R4](https://stacks.math.columbia.edu/tag/00R4).

There are three independent degree checks: 2·1·4=8 over the finite elliptic
component, 4·1·2=8 over the tail, and 4·2·1=8 over either bridge. Erasing
the exceptional multiplicity gives 4 instead of 8 on a bridge and destroys
the claimed flat comparison. The reduced source dual graph merely
subdivides the eight old edges: 14 vertices,16 edges,b1=3; the arithmetic
genus of this reduced support remains21, but the actual scheme fibre keeps
the indicated multiplicities.

The construction works with U=y⁴+t/2 at BOTH collisions. The source
involution x→−x acts in this x=1 chart by (y,w,U)→(−y,−w,U), hence
(a,V)→(−a,V), and k=a/w is fixed. Consequently (z,A,W)→(−z,−A,W),
exactly the lifted quotient involution. Reciprocal j is defined on the
quotient, not asserted to lift to an automorphism between plane covers;
pulling back its graph is the correct correspondence.

## A nonzero higher-Chow boundary on the actual plane product

Repeat the construction for C_-t. Their product over B' gives a finite
locally free map Pi:C_t^#×C_-t^#→D_t-tilde×D_-t-tilde of degree64.
This statement includes the SCHEME central fibres, although these products
may be singular. Let Xi_R and beta-tilde be Theory263's graph-unit class
and its nonzero localization boundary. On the punctured family define

    Xi_C = Pi_U^* Xi_R.

Flat pullback commutes with the cycle-level cubical boundary and its
localization construction. Therefore partial Xi_C = Pi_0^* beta-tilde.
Proper push followed by finite-flat pull gives multiplication by64, so

    Pi_0* partial Xi_C = 64 beta-tilde != 0.

In particular the plane-product boundary is nonzero over Q. The push/pull
degree law is the usual finite locally free cycle formula, retained after
rational equivalence; see [Stacks, Push and pull](https://stacks.math.columbia.edu/tag/0EPC).
Nilpotent thickenings do not supply extra integral subvarieties in Chow
groups, but they DO determine flat-pullback multiplicities. Identifying
underlying Chow groups with reduced supports cannot justify replacing
Pi_0 by an ordinary flat map of their reductions.

This advances the previously missing plane-cover node comparison and
supplies its concrete proper localization square. It does not prove that
the next join pushforward is injective at the singular octic, construct
its semistable resolution, produce the global E11 cycle, or evaluate a
singular filtered-period regulator. Those are the next named receivers.
