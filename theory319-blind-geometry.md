# Theory319 — strict blind geometry/transfer/Hodge packet

Status: frozen advisory sentinel/attacker packet; no authoritative atlas or
grammar edits. `automatic_promotions = 0`.

## Visibility and baseline

Repository baseline: `1d72a693f0d4f70f5b0ef6819bb10860c16190ac`.
Read `AGENTS.md` and `benchmark-halo-protocol.md`, then only the completed
Theory318 native geometry, transfer and Hodge proofs/receipts/transfer code
and Theory318 four-client halo status. No Theory319 plan, new source, current
user mathematical suggestion, `/tmp/hyper-kahler-hodge.md`, predecessor
successor seed, or mirrored literature was read. The final paragraph of the
completed Theory318 geometry proof contains its historical next-step
suggestion; that paragraph is part of the explicitly permitted completed
proof, not an independently generated blind discovery.

The cheap check below imports the completed Theory318 transfer implementation,
which imports its inherited dependencies; no predecessor narrative or new
campaign implementation was inspected. This is a new shuffle check, not a
replay of the old all-arity verification.

The baseline commit pins atlas/grammar versions transitively. The main
campaign manifest is responsible for naming their direct digests. Direct
read-evidence pins (raw SHA-256) are:

```text
848ec16db7214bd046fd42d6cfc7975637d23dcf1e7678db0b6b194dc52e6e3d  theory318-geometry.md
c568624ecd29a285c18d7dd5e04f493dfd1ae38da1a9102053dbda99f30b0c69  theory318-transfer.md
bf99e2363e1486cf26720281561b2fa28c5648e2bd158b9027b8428316594104  theory318-hodge.md
b3e4d52cd4b51bd4aea495c03158d23faaea9d2dd566a64d778b100a628f9b07  theory318-conditioned-halo.md
4ead8940b332533dfeebfd445f9e6191b2d29862a44229b01e2e0b198c1d7f47  theory318-conditioned-halo.json
1ae77e89b91758e02c91e4b09cce27f1f0364f6622626154a985d3a8e3d7b314  apoly/theory318_transfer.py
```

## 1. Independently motivated commutative coefficient upgrade

Typed source: the exact rational commutative DGA
`A = Q[x]/(x^3) tensor Lambda(y)`, `|x|=2`, `|y|=1`, `dy=x`.
Typed target: `H=Lambda(v)`, `|v|=5`, `dv=0`.
Keep precisely the Theory318 maps: `p1(1)=1`, `p1(x^2 y)=v`,
`p2(x,x^2)=p2(x^2,x)=v`, all other basis values of `p2` zero,
and `pn=0` for `n>=3`.

Candidate conclusion: this **particular** all-arity A-infinity morphism is
already a C-infinity morphism, under the usual signed-shuffle definition.
This is a coefficient-receiver result, not a geometric comparison.

Here is a receiver-local reconstruction of the missing condition. Take
desuspension `s` of degree -1 and use the tensor Koszul convention, so
`P2(sa,sb)=(-1)^(|a|-1) s p2(a,b)`. The binary shuffle condition is

```text
P2(sa,sb) + (-1)^((|a|-1)(|b|-1)) P2(sb,sa) = 0.
```

Equivalently, `p2(a,b)=(-1)^(|a||b|)p2(b,a)`. Every nonzero pair is
`(x,x^2)` or `(x^2,x)`, both inputs have even degree, and the two values
are equal. Every other pair is zero in both orders. Thus the condition
holds on all homogeneous inputs by bilinearity. All higher corestrictions
vanish identically, hence annihilate every higher shuffle. The existing
all-arity A-infinity identities and strict units from Theory318 now supply
the other required conditions. Its split W/F preservation is unchanged.

A fresh exact check using `apoly/theory318_transfer.py` checked all 36 basis
pairs with the displayed suspended signs: zero failures; the only nonzero
ordered pairs were `[x,x^2]` and `[x^2,x]`. This is a computational companion
to the all-input argument, not 36 independent mathematical discoveries.

Reproduction of the new check:

```python
from itertools import product
from theory318_transfer import B, _p2, plus
for a, b in product(B, repeat=2):
    da, db = 2*a[0]+a[1], 2*b[0]+b[1]
    left = {v: (-1)**(da-1)*c for v, c in _p2(a,b).items()}
    right = {v: (-1)**((da-1)*(db-1)+db-1)*c
             for v, c in _p2(b,a).items()}
    assert not plus(left, right)
```

Guards and falsifiers:

- Keep Q coefficients, the literal graded-commutative source/target, the
  specified suspension convention and actual all-arity maps. A different
  receiver or p2 formula requires new checks.
- Equality of the two p2 values is essential to the shuffle condition.
  An antisymmetric replacement fails on `(x,x^2)` in characteristic zero.
- Shuffle compatibility alone is insufficient: uniformly scaling p2 preserves
  its shuffle relation, but the inherited A-infinity equation on `(y,x^2)`
  still forces scale one. The zero-p2 hostile remains mandatory.
- This does not construct an all-arity C-infinity homotopy `ip ~ id` or
  a rational/complex W/F comparison of actual geometric forms, and does not
  repair the inherited strict-real endpoint obstruction.
- DB/relative-cyclic endpoints, native noncommutative S,T response and the
  four categorical-Kahler hard gates remain separate obligations.

Proposed authority: independently reconstructed coefficient argument with
one exact finite companion; main-agent adjudication required. Proposed
residual shrink: remove *commutative morphism shuffle debt on this exact
six-basis coefficient example only*, not geometric commutative coherence.

## 2. Independently motivated sign-twisted native algebraic correspondence

Theory318 proves an ordinary descent obstruction for the marked native
two-class plane below `K=B(c)`, where `B=Q(zeta8)`. A natural receiver change
is to retain the nontrivial quadratic character, rather than ask the same
classes to become untwisted B-cycles.

Let X/B be the actual native smooth projective receiver in the completed
Theory318 construction and let r be the codimension of its displayed native
cycles. Retain all inherited B-defined resolution/correspondence and complete
source-image hypotheses. For either marked class v, Theory318 supplies an
actual rational cycle `D_K` on `X_K` with class v. Let iota generate
`Gal(K/B)`. The equality of classes of actual conjugate cycles is
`[iota^* D_K]=-v`; this is not an abstract unspecified Galois action on all
Betti cohomology.

Define a new cycle, not an asserted identity for the old generator:

```text
E_v = (D_K - iota^* D_K)/2 in CH^r(X_K)_Q.
```

Then `[E_v]=v` and `iota^* E_v=-E_v` as exact rational Chow classes
(indeed as formal rational cycles for chosen representatives). The second
identity is tautological from `iota^2=id`, so it does not require the
unproved claim that an original Chow generator obeys its cohomological
branch relations.

Now regard `E_v` as a B-defined correspondence on
`Spec(K) x_B X = X_K`. On the source set
`e_-=(id-iota)/2`, `e_+=(id+iota)/2`. The actual correspondence factors
through the sign projector: `E_v e_-=E_v`, `E_v e_+=0`, with composition
understood in the convention induced by pullback on the source. Thus there
are two actual sign-twisted algebraic correspondences over B whose marked
cohomological images are independent: the inherited native Gram is
`4096 I_2`. In Chow-motive language the source is two copies of the quadratic
Artin sign summand, with the codimension-r Tate convention made explicit
before typing the arrow; the correspondence formulation avoids choosing a
covariant/contravariant motivic convention prematurely.

This is a positive twisted producer and an unchanged negative untwisted
producer. It does not contradict minimal ordinary class field K. Forgetting
the sign summand applies the invariant projector, which kills this plane.

Guards and falsifiers:

- Rational coefficients are required by both halves. No integral saturation,
  integral anti-invariant lattice basis or effective representative follows.
- The involution and the native receiver must be B-defined, and all inherited
  B-defined pointed-projector/source-image hypotheses remain mandatory.
- If the claimed class action of iota is not -I for a changed branch or new
  raw isogeny, this construction need not recover the input class.
- Test the invariant projector: any proposed nonzero ordinary B-cycle in
  this plane still fails the Theory318 intersection-degree argument.
- Retain `[sigma C]=-C` as a class statement for the *old* C; exact Chow
  anti-invariance is proved only for the *new* averaged E.
- New field families, arbitrary Hodge classes, filtered periods and
  effectivity remain untouched.

Proposed authority: receiver-local written construction from completed native
cycle premises, not an executed general Chow engine. The new target type is
`ArtinSignTwistedNativeCycleCorrespondence`, not `BDefinedNativeCycle`.

## 3. Geometric obstruction and next-check discipline

The completed supported receiver has real dimension four. Three degree-two
Thom caps therefore have output degree -2 and cannot furnish nonzero triple
intersection data. Its particular graph additionally makes every z0/z1
intersection empty. This is an exact dimension/type obstruction to claiming
that the existing four-chain already tests a nonzero third-order face
correction. A nonempty triple-cap test needs a real chain of dimension at
least six and actual simultaneous intersections, not new labels on the old
surface.

The absolute-versus-relative distinction has a concise receiver-local form.
For the punctured graph P use the cochain cone for restriction to its
boundary, with differential

```text
D(a,b) = (da, a|boundary - db).
```

Theory318's `d eta_P=T` implies
`(T,0)-D(eta_P,0)=(0,-eta_P|boundary)`. The period-one Thom class is moved
to boundary data, not annihilated. An adapter to an exact decoration must
therefore retain this degree-one boundary coordinate. This identifies a
specific required comparison component; it is not merely an obstruction
label. Erasing it is falsified by the existing flux-one receipt.

A possible dimension-six stress fixture is the oriented fundamental chain of
`(P1)^3` punctured by a small six-ball disjoint from all coordinate faces;
the boundary avoids faces and the eight triple-coordinate intersections
remain. Its chain support is nonproduct but its algebraic carrier is still
product. It is therefore only a topology/support control, not the requested
nonproduct algebraic-carrier theorem. Also this puncture does not kill its
degree-two Thom classes: one can keep coordinate P1 test spheres away from
the small ball with period one. Hence Theory318's two-dimensional absolute
primitive trick must not be transported blindly to this six-dimensional
puncture. Constructing a genuine nonproduct algebraic threefold, a compatible
triangulation and its higher overlap corrections remains new work.

## 4. Four-client sentinel and bounds

Classical Hodge: deep-trigger candidate is the exact new sign-twisted output
type above; `HODGE-CYCLE-CLASS-PASSAGE`, `HODGE-GLOBAL-CYCLE-SPAN`, and
`HODGE-FILTERED-PERIOD` remain open. No new ordinary lower-field cycle is
claimed.

Categorical Kahler: deep-trigger candidate is the signed-shuffle upgrade on
the exact coefficient receiver and the required relative-cone boundary
coordinate. `KAHLER-OFF-DIAGONAL-RESPONSE`, `KAHLER-NATIVE-GEOMETRIC-ARROW`,
`KAHLER-SAME-OBJECT-COMPARISON`, and `KAHLER-NONLINEAR-MOMENT` remain open.

Discrete-Lie: no new native boundary-map or ambient-extension producer;
digest-level no-change receipt relative to Theory318 conditioned halo.
Condensed-perfectoid: no new unbounded realization-compatible comparison;
digest-level no-change receipt relative to the same halo. Neither no-change
statement is a global impossibility statement.

All fifteen inherited broad gates remain open. Scope is manual mathematics
on the three permitted completed native receivers plus one 36-pair shuffle
check; no atlas-wide search was run. Reopening conditions are a genuinely
new typed native cycle/filtered comparison, a checked geometric higher
comparison, or a changed coefficient/field/receiver supplying a missing
guard. No finite failure here closes an ontology or promotes a theorem.
