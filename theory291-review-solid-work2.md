# Theory291 — independent skeptical review of native solid and Work2 packets

Reviewer: `t291_period_cycles`, not the author of either reviewed packet.
Baseline `ea4475e799e78a4e906df8e032092e1474295438`.
Advisory only; `automatic_promotions=0`; main agent adjudicates.

Read in full: `theory291-solid.md`, `theory291-work2.md`, their two
companion modules, test files and JSON receipts. No new corpus was used.
I find no material mathematical gap in their stated, guarded scopes.
The independent companion `apoly/theory291_review_solid_work2.py` and
receipt `theory291-review-solid-work2.json` reconstruct additional finite
checks; these are not substitutes for the all-order/geometric arguments.

## Native all-order receiver

The field-automorphism step is valid in characteristic zero. For x
algebraic over K but not in K, separability supplies a distinct conjugate;
adjoin a transcendence basis of Omega/K and extend the resulting base
isomorphism to the algebraic closure. For x transcendental, include it
in such a basis and translate it. The extension is an automorphism, not
merely an endomorphism into a proper subfield: an algebraically closed
subfield containing the base and algebraic over it contains all roots of
every base polynomial. Neither construction promises continuity or an
algorithm in the actual Laurent-field presentation.

The alternating compositions have precisely the needed restrictions:
even-to-odd pairs agree on T and odd-to-even pairs on L. I independently
expanded the one-sided multiplication formulas. In the T-left formula,
the even increments telescope to the last odd index even when the initial
row index is odd. Thus S(u)D(m)=S(um), together with the ACTUAL split
um=b+a, proves the normal-product representation of actual A. This is
not an assignment of formal symbols or rational numbers advertised as
native fields. Source L is diagonal with different conjugates and is
not central. Omega remains infinite-dimensional over Q.

The whole-ideal argument deserves explicit verification beyond the single
commutator power. Let Bsup be all diagonal entries and all strict upper
entries with even target column. Let Jsup have even target columns and
row<=column-2. The image of every generator of I lies in Jsup. Moreover
the coordinate-unit product rule Eij Ekl=delta_jk Eil shows Jsup is a
two-sided ideal in Bsup: left multiplication preserves its even target
and minimum gap, and right multiplication either uses a diagonal or ends
in another even target with a larger gap. Thus taking arbitrary two-sided
ideal combinations cannot introduce an adjacent step or an odd target.
This closes the implicit support-invariance step in the prose. Products
of n+1 images vanish in dimension2n+1, while the unique n-step path
0,2,...,2n has the stated product of nonzero automorphism differences.
The independent companion checks both-side support closure and the power
bound at orders1--6; the support proof itself is for all n.

For the order-two receiver I separately multiplied the p,q,r units.
Only pq=r is nonzero. The defects in positions02,14=24,04 are exactly
f1,f2,g in the packet. In particular S(h)q has the additional
(h2-h1)r term and pS(h) has the additional (h4-h3)r term. These cannot be
absorbed by changing the scalar H-H defect g alone. The author's four
symbolic associativity checks agree with this direct reconstruction.

Recommended admissible conclusion: for every specified s in L\F,
h in T\F and n>=1, c^n belongs to I^n but not I^(n+1), in ordinary
algebra with the retained native normal product. It does not prove
intersection I^n=0, separation of arbitrary elements, an effective ideal
membership procedure, central-L linearity, or continuous/solid realization.

## Actual integral Work2 obstruction

I reconstructed all64 arrow supports by an independent enumeration of
all proper subrepresentations, without calling the author's stability
routine. Exactly13 supports are stable, and none is a basepoint of
[A0 B1 B2:B0 A1 B2:B0 B1 A2]. The argument for arbitrary scalars is also
sound: each source has at least two nonzero arrows, each sink is reached,
and at most one B vanishes. Common gauge weight makes the basepoint-free
projective map descend to the geometric quotient. No toric blowup
identification is required.

Using the actual Theory158 cell incidence but reconstructing the arrow
families directly, I obtain the same three noncontracted edge maps:
05 maps to[1:0:t] with sign-1, 13 to[1:t:0] with sign+1, and24 to[0:1:t]
with sign+1. The other three graphs map to point times square and are
degenerate; alternatively their intersection with the generic line is
empty. The degree-one maps retain endpoint multiplicities. Thus the
generic-line value is indeed (-b/c)(-a/b)/(-a/c)=-1.

The boundary-invariance argument works for an arbitrary hypothetical
finite two-chain, not just a rational graph ansatz. Its double faces are
zero-dimensional or empty; a line with algebraically independent
coefficients misses their images and every other zero-dimensional image,
while intersecting positive-dimensional images properly. Pullback Cartier
intersection and proper pushforward therefore commute with the cubical
boundary. The resulting curve over K in square squared has no corner
points. In Weil reciprocity the possible sign exponents ord(f)ord(g)
then vanish at all points remaining in the cube; at deleted f=1 or g=1
points the corresponding factor is1. Residue-field norms provide the
same assertion without an algebraic-closure assumption on the base.
The independent companion also checks a distinct four-point rational
reciprocity rectangle as an exact hostile normalization control.

Thus -1!=1 really obstructs an admissible integral filler in characteristic
zero and also obstructs odd multiples. This is not a mere detection of
nonzero cubical boundary: the edge chain is closed and its higher-Chow
class has a nontrivial boundary-invariant image. Conversely the target
value's order2 proves neither exact order2 of the original class nor a
filler for twice it. Rational vanishing and rational fillers are not
established. The packet correctly leaves them open, as well as higher-q
cells and coherent replacement edge lifts.

## Reconstruction command and recommendation

    PYTHONDONTWRITEBYTECODE=1 /home/ogi-agent/.local/bin/glibc-local-run \
      /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python \
      /home/ogi-agent/github/poly_complex/apoly/theory291_review_solid_work2.py

The independent run succeeded. No edits to either author's mathematical
packet were required. Recommend main-agent admission of the two stated
scoped theorems, preserving ordinary/noncontinuous and integral/rational
authority boundaries. No source-derived theorem was silently broadened,
and no automatic promotion is performed by this review.
