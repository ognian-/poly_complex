# Theory425 independent skeptical review of root mathematics

This is an advisory review of the immutable input manifest
`../root/mathematics-review-input-v3.json` and proposed records v2. All 31
manifest entries matched their lengths and SHA256 digests at opening.
`input-freeze-v1.json` pins the repository commit and the exact review input.
No authoritative atlas, grammar, ledger, global record, or Git operation was
performed by this reviewer. `automatic_promotions = 0`.

The review independently reconstructs the critical changed calculations and
checks the receiver-local arguments. It treats the reviewed Theory424
integral cellular basis, original Theory422 holomorphic basis, and original
Theory294 projector/Hodge classification as pinned mathematical inputs. It
does not replay their whole historical campaigns or promote a source theorem
by similarity. There is no Lean or other formal-proof claim.

## 1. Literal six loops: direct geometric reconstruction

The independent implementation is `reconstruct_oldloops_v1.py`. It does not
import the author's continuation or coordinate routines. It uses 224-bit
complex interval arithmetic and a different branch-selection construction:
choose one rotated right-half-plane logarithm chart for the entire radicand
path box, match its initial root to the current branch, and use that same
analytic chart at the endpoint. Subdivision supplies such a chart for every
accepted step. This gives rigorous enclosures of continuation; it does not
select a root merely by a floating-point nearest-neighbour distance.

The base lifts are reconstructed from exact algebraic roots at `4+5i`.
Branch points are ordered by an exact real algebraic slope, which agrees with
the retained angular order because every displacement is in the same open
quadrant. Circle/star meeting points solve exact real-algebraic quadratics.
Endpoint meetings and repeated roots are excluded. At every meeting the
sign is the exact sign of

    det(i*(meeting-center), branch-base).

This is the oriented intersection of the counterclockwise circle with the
outward star edge in the complex orientation. The inherited positive
intersection matrix is used without reversing its documented clockwise face
convention. A simultaneous sign reversal could preserve a Gram matrix; that
is why the actual oriented crossing functionals are checked here.

There are nine meetings on A and seven on B. Unlike the author's use of the
one-turn deck action, this reconstruction follows the lift continuously
through all six turns, meeting the crossings in circular order. Each meeting
has exactly one isolated matching star sheet. The other two components are
the exact p-root translates. Final continuation returns to the initial sheet.
All 288 signed sheet meetings agree with the author's data. Consequently all
six complete 324-edge intersection cochains agree. Each annihilates all 36
capped face boundaries.

For the pinned integral basis H and intersection matrix J, the pairing vector
is `b=q H^t`. Since J is unimodular, `c=b J^-1` is the unique homology
coordinate vector with `cJ=b`. The independent reconstruction obtains every
one of the same six integral98 coordinate rows. These are actual homology
comparisons, rather than an inference from the small old Gram matrix.

The independent lattice computation gives rank6, no integral relations, and
Smith factors `1,1,1,1,1,2`. Thus the six-lattice L has index2 in its ambient
saturation S. The only nonzero relation among its six rows modulo2 is the
sum of all six. The missing integral class is therefore

    (A0+A1+A2+B0+B1+B2)/2.

It is outside L. This and the index calculation completely characterize
integrality in the rational six-span: in its unique six-loop coordinates,
an integral class has either all integer coefficients or all coefficients
congruent to1/2 modulo Z. In particular half of A0, or half of the three A
components alone, is not integral.

The restricted form has rank2. Its radical in S has rank4. Independent exact
index calculation shows that

    A1-A0, A2-A0, B1-B0, B2-B0

generate that entire radical with index1. Each difference pushes to zero on
E0 because every A component covers the same base A loop six times, and
likewise for B. They are four independent integral classes in the kernel of
the actual homological pushforward to E0. Within S this kernel equals the
pairing radical: the two pushforward directions are independent, so its
rational rank is4, and the displayed radical is saturated. No full Prym
marking is claimed. The form on S has nonzero Smith factors1,1 and hence its
quotient by the radical is a unimodular rank2 lattice. This is a lattice
statement; it does not construct an elliptic algebraic factor.

**Necessary qualification:** no explicit cellular chain-homotopy certificate
between literal loops and selected cellular cycles has been produced. Equality
of homology coordinates does not close a completion test that separately
demands those homotopies. Preserve that part of the old comparison question.

## 2. Separately callable integral conversion

`check_oldloop_service_v1.py` imports only the candidate's public `evaluate`
function and independently checks its outputs against exact Fraction
arithmetic. Five changed valid cases include the all-six halfsum, its integer
translate, nonzero Prym differences, and zero. The all-six halfsum has
intersection3 with A0 and -3 with B0 and pushforward coordinates `(9,9)`.
It is correctly marked as outside the original six-lattice.

All 64 zero/half coefficient patterns were tested. Exactly the all-zero and
all-half patterns are accepted, agreeing with the complete lattice argument
above. Thirteen further hostile cases are rejected, including thirds,
wrong receiver/schema, extra keys, Boolean/float coefficients, noncanonical
fractions, illegal denominator and numerator bounds, wrong length, and a
deliberately changed in-memory dependency digest. No author file was changed
for the dependency test.

The arithmetic and guards support **separately callable checked-instance**
authority. The response's fixed mathematical metadata is justified by the
independent lattice review, not by its being printed by a function. No full
public runtime, registry integration, native composition, period evaluation,
or original18/84/134/Work2 conversion was tested or inferred.

## 3. Actual order-four field map and all holomorphic forms

Write `t=((v²+1)w-8v)/(16v)`. Direct substitution proves that
`(v,w)->(-v,-w)` preserves t. The equation `h²=(t+1)/v` then requires the
factor i on h. The s and p radicands are unchanged. Thus phi is an actual
function-field automorphism; its square is the nontrivial h-deck involution.
It has order4, commutes with the two independent cube-root decks, and realizes
`C4 x C3 x C3`. A change of v without the change of w sends t to `-t-1`
and fails the fixed-s equation, an exact hostile check on the formula.

For every one of the 49 retained basis forms, `reconstruct_exact_v1.py`
checks the supplied action matrix by a literal identity of rational functions
over Q(i)(v), separately on the coefficients of1 and w. It does not rerun the
author's matrix-solving routine. The sign on the w coefficient and the
cancellation in `dv/w` are retained. The full eigenvalue multiplicities are
13,12,12,12 for1,-1,i,-i. The h-invariant subspace has dimension25.

The invariant-differential description of a finite quotient in characteristic
zero identifies the h-quotient genus as25, consistently with the inherited
quotient input. Riemann--Hurwitz gives
`96 = 2*(2*25-2)+ramification`, so h has no fixed points. A fixed point of
either odd power of phi would also be fixed by phi². Therefore the entire
C4 action is free, and its quotient genus is `1+(49-1)/4=13`.

The functions `u=v²,z=vw,s,p` are fixed and satisfy the displayed elliptic
and cube-root equations. If K is their field, adjoining h recovers
`v=(t+1)/h²` and `w=z/v`, with `h⁴=(t+1)²/u`. Hence the original function
field has degree at most4 over K; its four distinct fixing automorphisms give
degree at least4. K is exactly the quotient field. These are statements about
the compact normalization, not smoothness of every displayed affine chart.

The involution on the elliptic base has no fixed point: at v=0 it swaps
w=3 and w=-3, and at infinity it swaps the two values of w/v². The resulting
degree2 map to `z²=u(u+1)(u+9)` is an isogeny after compatible choices of
origins. It stays in the original elliptic isogeny class and cannot remove
the retained nonisogeny obstruction to a different K3 target. The integral98
matrix of phi and the rest of the geometric order144 action are still absent.

## 4. Integral octic monodromy after inverting2

Put R=Z[1/2]. Keep the actual parameter normalization, eight thickness-one
nodes, puncture sections, and distinction between parameter monodromy T and
the finite homogeneous scalar action. The operator under discussion is
`N=T^8-I`, not native `T-I` and not the scalar action minus identity.

The primitive compact vanishing lattice D can be justified without an
abstract rank shortcut. Cut the smooth surface along all node circles.
Relations among their classes are the oriented boundaries of components;
choose a spanning tree of the connected dual graph. Its three non-tree edges
give independent node classes. Lifts of the corresponding graph cycles are
transverse curves with unit intersection against these three classes. They
give integral duals and prove that D is primitive. The independent program
builds the actual K2,4 incidence matrix and its integral cycle kernel. Its
edge-length pairing has Smith factors2,2,8 and determinant32. The local
Picard--Lefschetz map consequently has image D after extension to R.

For the affine curve, let P fill the eight punctures; its kernel is free of
rank7. The node twists can be supported away from the fixed puncture sections.
Every node intersection functional factors through compact H1. Their joint
rank is3, so the affine Picard--Lefschetz map has rank at most3. It surjects
onto the compact image by P, hence has rank exactly3. The restriction of P
to that image is an isomorphism: its kernel is a rank-zero subgroup of a free
abelian group. After localization its projection is D. Consequently

    0 -> R^7 -> H1(affine,R)/im N -> H1(compact,R)/D -> 0

is exact with free end terms. Over the PID R it splits as modules, so the
middle term is free. This proves affine primitivity while retaining possible
peripheral differences between individual affine and compact node classes.

The source Massey statement permits Z coefficients (a regular Noetherian
ring of finite Krull dimension) and a derived tensor product. The actual
homogeneous factors have isolated singularities and free reduced Milnor
groups concentrated in the indicated middle degrees. Thus every Tor term
vanishes. The integral, rather than merely rational, tensor comparison is
applicable. The source's Milnor monodromy compatibility alone is insufficient
for parameter transport. The inherited homogeneous family join has endpoint
identifications independent of s, maps into `f_s+g=1`, and commutes with the
scalar action. The standard homogeneous join realization of the integral
Sebastiani--Thom map therefore gives one fibrewise comparison over the
punctured parameter disk. Naturality, not an arbitrary choice of fibrewise
linear isomorphisms, supplies the needed local-system comparison. A varying
target near14 is harmless only on the retained simply connected smooth disk;
its equivariant local system is trivial there.

The plumbing argument begins on homology. Universal coefficients gives the
integral dual cohomology because the groups are finite free. With parallel
transport conventions, the dual monodromy is inverse transpose. Since the
eightfold curve monodromy is `I+N` with N²=0, its difference from identity on
the dual is `-N^t`. Transpose and sign preserve the nonzero Smith factors.
Thus the primitive rank3 image and its minus-one scalar character transfer
to cohomology. This is the explicit variance bridge required before the
cohomological tensor, transfer, and Gysin arguments. It is not an unmarked
identification of homology and cohomology lattices.

Tensoring the primitive image with the free fixed factor preserves a free
cokernel. Averaging over the scalar group is available because8 is a unit in
R. Apply the averaging idempotent to the exact image and cokernel sequences:

    im(N on M^h) = (im N)^h,
    M^h/(im N)^h = (M/im N)^h.

The last module is a direct summand of a free module and hence free over R.
Thus taking the actual finite invariants preserves primitivity. Exact
transfer for the degree8 cover identifies this invariant cohomology with
H^5(P5 minus X,R). The smooth-divisor Gysin sequence injects it into H^4(X,R),
with image the kernel of pushforward to H^6(P5,R). This is the primitive
middle cohomology. The ambient h² class pushes forward to8 times the target
generator, so it splits off over R and adds no monodromy image.

Independently, the target calculation reconstructs all four augmentation
contractions of a minus-eigenfunction in Z[(Z/8)^4], deduplicates their rows,
and obtains256 constraints on512 orbit coefficients. Its Smith form has211
units and one2. The supplied rank300 kernel is exactly the integral kernel
of these independently constructed constraints. Fourier enumeration gives
target multiplicities301,300,...,300. The minus source image therefore gives
rank `3*300=900` after the exact invariant operation. Mod2 the constraint
rank is211; this is a target-constraint control, not fourfold mod2 monodromy.

Smooth hypersurface H^4(X,Z) is finite free by integral Lefschetz and universal
coefficients. Accordingly the localized primitive-image result says exactly
that every nonzero integral Smith factor of the fourfold operator is a power
of2. The matrix has rank900 modulo every odd prime. Also H^5(X,Z)=0 by
Poincare duality and H3(X,Z)=0, so no coefficient-change torsion adds a hidden
middle-cohomology term. The graph factors2,2,8 are **not** asserted as the
fourfold factors. Nothing here determines the remaining powers of2, native
T coordinates, or the original24/Pham marking.

## 5. Original complete intersection and its residual

The inherited family correspondence e is flat, Hodge-preserving, kills the
ambient class, and sends the original individual Z to A. The exact persistent
plane on the k=1 branch is generated by `(1,0,1,-1)` and `(0,1,1,1)` in
the A,B,C,D coordinates. Solving its first two coordinate equations for A
forces coefficients1,0; the last two then disagree. Thus A lies outside this
plane. If flat [Z] stayed Hodge along the branch then so would e[Z], a
contradiction. Pullback by a nonconstant finite cover cannot change whether
an analytic period function vanishes identically. The obstruction therefore
survives such covers; it does not assert absence of isolated Hodge points,
other branches, or compatible combinations.

The literal Z is a (2,2,4) complete intersection in P5, contained in smooth X
by `F=q1*g1+q2*g2+Wplus*Wminus`. If all three complementary coefficients
vanished at a point of Z, the differential of F would vanish there, contrary
to smoothness of X. Thus the normal map onto O_Z(8) is surjective. Locally a
unit coefficient eliminates one of the three regular equations, proving a
regular codimension-two immersion into X even if Z itself is singular. The
normal sequence and self-intersection formula therefore apply.

Independent power-series arithmetic gives

    c(N_Z/X) = (1+2h)^2*(1+4h)/(1+8h) = 1+20h² mod h³.

Since deg Z=16, Z²=320. With h⁴=8 and Z.h²=16, the primitive class
`Z-2h²` has square288. The averaging projector is self-adjoint: group
inversion permutes its summands, the additional diagonal action commutes with
it, and that action becomes its own inverse on the averaged image. Hence the
selected and unselected primitive parts are orthogonal. Since A²=32, the
unselected primitive square is256.

The independent coordinate calculation gives V1 Gram96 I2, pairings `(32,0)`
with the primitive Z, projection `(1/3)*v0`, and residual square832/3. A useful
decomposition is `832/3 = 256 + 64/3`: the first term is the unselected
primitive part, and the second is the selected part orthogonal to V1. These
numbers do not supply the missing residual's individual marked coordinates.
Compatible original combinations and their unselected Hodge transport remain
the correct successor question. Quartic ambiguity, equation reconstruction,
strict/total corrections, and unrestricted Chow comparison stay open.

## 6. Source and authority adjudication

All five bodies in `../root/source-read-v1.json` were locally digest-checked
and their relevant arguments read. Frauendiener--Klein section7 and Neurohr
section4.6 support the geometric-sheet/intersection/integral-basis mechanism;
their relations among a full generating family cannot turn the restricted
rank2 six-loop Gram matrix into homology relations. Massey supports integral
ST with tensor/Tor terms; the actual receiver supplies its isolated-free
hypotheses and parameter compatibility. Source2609.23093 has node thickness2;
the retained octic plumbing has thickness1. Source2609.35467 supplies the
unit-denominator/exact-invariant mechanism, without importing its Kummer,
hyperkahler, positive-characteristic, or motivic conclusions. The poly-assist
mirror was read only.

Recommend root admission of the scoped mathematical assertions in77,79,83,89
at **independently reconstructed receiver-local proof plus certified/exact
computation** authority, conditional on the named reviewed historical inputs.
For88, the new genus13 and six-loop operands have the same support; the
inherited compiler/conic inventory is unchanged and was not independently
reproved in this review. There is no fatal gap in these scoped assertions.
Required qualifications are the chain-homotopy debt, homology/cohomology
variance, localization at2, the distinction between a lattice quotient and
an algebraic factor, and the separately callable service boundary.

The original18/84/134, original24 integral/Pham, full49x98 periods, full144
geometric action, Work2/cochain/de Rham comparisons, K3 supports and principal
conic phases, and unrestricted Chow/strict-total questions remain explicit.
No broader parent is closed. The six runtime questions were frozen before
registry rankings or producer selection were inspected; they are informed by
current research, not a blind benchmark. Other recurrent campaign lanes and
the full public runtime remain root-owned and receive no execution credit
from this review.
