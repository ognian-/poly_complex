# Bounded skeptical paper review after Theory435

This is an advisory architecture and novelty pass, not an atlas adjudication or
another exhaustive computation audit. It reads all three new packages and the
independent finite-algebra receipt. The reviewer developed the K3 lane earlier;
this is therefore not an independent review of that lane's own geometric proof.

**Recommendation: make the actual degree128 octic surface the primary theorem
of the first focused paper.** Its present advantage is completeness of the
object-to-class argument and the geometric comparison with prior constructions.
The K3 package may ultimately support a broader paper, but requires a material
comparison that the verified Kumar–Kuwata donor transformation does not supply.
The moving-octic package should become a principal result only after the new
cycle is compared to the two intended marked classes. Do not force all three
into one paper merely because each concerns Hodge classes.

## A coherent theorem already supported by the octic packet

Suggested focus: **The class of an explicit degree128 surface on the Fermat
octic fourfold.** A precise statement defines the signed smooth Fermat fourfold
`X`, the literal saturated ideal of `S`, and the four `(2,2,4)` complete
intersections `Z_c`, `c^4=-2`, then proves

\[
 [S]=24h^2-\sum_{c^4=-2}[Z_c]\quad\text{in }CH^2(X),
\]

with the declared coefficient field or after base change to `C`. Its
cohomological corollaries are the normalized residue polynomial `Q_S`, the eight
nonzero characters, the exclusion of the span of all15 coordinate-plane
pairing families, and

\[
 S^2=3072,\qquad(S-16h^2)^2=1024.
\]

The theorem should include the explicit degree-four Shioda map from the product
of two phase-translated Aoki standard curves to each residual `Z_c`. This makes
the relation to prior work part of the mathematical statement, rather than a
footnote that appears only after a novelty objection.

The proof has a clear sequence: identify the saturated surface; prove global
linkage and boundary multiplicities; derive the Chow relation; apply the
complete-intersection period formula; check the Gram by regular embeddings and
proper local intersections; compare the residual maps with Aoki's construction.
The two boundary surfaces with multiplicity4 are essential. The singular
surface `S` is never assigned a smooth normal bundle. The geometric Gram is a
substantive independent check of the self-intersection calculation, even though
it consumes the same Chow relation.

This is presently a plausible **short explicit-geometry/computation paper**.
The record does not yet justify advertising a new general construction theorem
or a major new source of Hodge classes. A theorem about a natural explicitly
defined object can still be useful; the introduction must explain why this
surface was singled out and what the class calculation enables.

## What is established, inherited, or still missing

| Direction | Exact mathematical output in the supplied proof package | Prior result or limitation that controls the claim |
|---|---|---|
| Degree128 octic | Actual saturated ideal; global residual cycle decomposition including multiplicities; all eight normalized coefficients; nonplane class; geometric Gram and square3072 | Aoki already supplied the relevant standard curves and nonzero character classes. The new residual pieces are now explicitly compared to those curves. Algebraicity of these characters is not new. |
| K3 family | Uniform graph and trace; written actual-coordinate-boundary proof of `CC^t=12Pi`; all-smooth-fibre rank-four Chow summand; Picard18/20 dichotomy; explicit CM correction | The fixed correspondence and scalar12 were inherited. Product-of-curves and Kummer/Inose constructions have substantial prior literature. The executed `F^(6)` map is on the elliptic donor, not an identification of `S_a`. |
| Moving octic | Written primitive cylinder pairing `-d`; explicit signed integral cycle `Xi`; actual square24576 on the retained smooth family | Relative algebraic-cycle existence was already known. `Xi` has not been identified with the two specified original24 columns, nor with the primitive part of the effective degree896 surface. The cones cannot be silently replaced by ambient classes. |

The independent finite-algebra packet corroborates the numerical identities.
Those checks do not by themselves prove Chow equality, the support argument
for the K3 norm, or the blowup argument for the cylinder. Each requires its
supplied written geometric proof and root's independent adjudication. There is
no detected numerical inconsistency in this bounded pass.

The original24 comparison is **not** logically required for the focused theorem
above, which is stated on the actual geometric `S`. It remains essential if
the paper claims to realize or continue those particular marked classes.
Likewise the individual Segre terms from the former self-intersection route
need not be completed to justify the new global linkage proof; they remain a
separate retained question.

## Essential comparison and presentation work

For the **octic-first paper**, the Aoki map comparison has closed the most
important immediate literature gap. The remaining necessary work is narrow:

1. Give a concise geometric explanation of the origin of `S`, with its actual
   prior construction map and degree, so the theorem is about a motivated
   object rather than an arbitrarily engineered residual cycle.
2. Add a primary-source comparison table distinguishing Aoki's known
   algebraicity, Shioda's join mechanism, Villaflor's general period formula,
   and the present computation of this particular non-CI surface. Recheck
   that the exact degree128 surface or its residual relation is not already
   written in those constructions. This is bounded object-level comparison;
   no claim of exhaustive priority checking is warranted.
3. Turn the ideal equalities into inspectable certificates or a compact
   elimination/linkage proof. State the field, monomial order, radical and
   saturation tests, and generic lengths. Reproduction should not depend on
   mining a campaign history or regenerating protected receipts in place.
4. Separate the Chow identity from the residue-normalization convention and
   distinguish geometric degree, cohomological square, and integral lattice
   primitivity. The explicit map comparison must retain its degree4.

If a stronger paper is desired after this, the best bounded mathematical
extension is an integral orbit/intersection computation for the eight-character
part: choose a small spanning set of diagonal-phase translates, compute its
exact Gram and Smith data, and compare its lattice with the known Aoki-generated
lattice. A new saturation statement or a useful explicit basis would add value.
Merely obtaining more translates with the same already-known rational span
would not establish a stronger contribution. This extension is not a logical
prerequisite for the focused theorem.

For a **K3-first paper**, the essential missing work is an actual comparison of
`S_a`, not another calculation on `A_a`. Construct a birational or finite map
to a known product-quotient/Kummer/Inose model, or compute enough integral
transcendental-lattice data to distinguish it. Track the factor12 under that
map and say precisely what explicit-cycle information is added. The CM
correction is useful, but subtracting algebraic projectors from a known Chow
summand is standard once the two divisors and their Gram are available. It
should not be sold as a new general projector principle.

A material additional primary comparison is Garbagnati–Penegini,
*K3 surfaces with a non-symplectic automorphism and product-quotient surfaces
with cyclic groups*, Rev.Math.Iberoam.31(2015),1277–1310,
[published paper](https://ems.press/content/serial-article-files/38571),
especially §§3,6–8. The publication's Theorem1.1 includes a trivial action on
the Picard group and fixed-locus conditions; these must be checked before
transport. Its §7.1 works with an elliptic second factor and equations
`y^2=x^3+f12(t)`, so its displayed models do not identify our genus-two second
factor automatically. The published PDF is pinned locally. This check expands
the comparison obligation; it does not assert either coincidence or a
contradiction with that paper. The arXiv HTML exposes v1, whose theorem wording
is weaker, so use the publication for the guard audit.

For a **moving-octic paper**, first compute the central-fibre marked image of
`Xi`, including both cone classes, then transport the full graph columns on
the stated branch. An actual equality with the two prescribed rational classes,
or an explicitly stated independent new class with a useful deformation-locus
consequence, is the needed mathematical step. Positive square alone is not that
identification. The cylinder pairing is a reusable lemma with a reasonable
direct proof, but should be compared with the general Shioda–Katsura/cylinder
literature before novelty is attached to the lemma itself.

## Immediate successor sequence and stop conditions

Freeze the octic theorem and its independent proof review first; prepare its
short self-contained manuscript with Aoki included from the outset. In parallel,
perform exactly one comparison task in each remaining direction: a marked
integral/model comparison for the K3, and one full central-fibre graph-and-cone
class comparison for `Xi`. If the octic object and residual relation are already
in the primary literature, reclassify that paper as exposition unless the
integral extension yields a new statement. If the K3 comparison shows the whole
construction is a standard transported projector, retain the exact formulas as
useful evidence without claiming a new family. No result here implies user
acceptance of the paper, submission authorization, or completion of all three
directions.
