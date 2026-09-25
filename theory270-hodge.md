# Theory270 — the named octic boundary cancels before the join

Main mathematical construction for independent review; rational Chow
coefficients over C, the fixed eighth-root base near t=2, and exactly the
odd reciprocal graph of Theories248/262–266. No change of cycle or receiver
is hidden. Automatic promotions remain zero.

## 1. Work on the finite-flat model, then contract

Write C^sharp and C'^sharp for Theory264's source-node blowups and Dtilde,
D'tilde for Theory263's refined quotient curves. Their product map Pi is
finite locally free of degree64, including the SCHEME central fibres.
The generic correspondence is Z=Pi^*[Gamma_j] and its odd part is
D=(Z-tau_1^*Z)/2. Here tau(x,y,w)=(-x,y,w) is the actual first-plane
involution. The named higher cycle is D times the base unit R.

The unsigned localization boundary before the odd projector is

    b^sharp = Pi_0^*[Gamma_(M->T') + Gamma_(T->M')
                  + Gamma_(B+->B'_{i+}) + Gamma_(B-->B'_{i-})].

Each target graph has coefficient one. This is flat pullback on the actual
scheme fibres, NOT pullback between their reductions. Source bridge curves
have multiplicity two, as already retained in Theory264. Let

    h:C^sharp_0 x C'^sharp_0 -> C_0 x C'_0

be contraction to the original plane central curves. On C_0 there are two
smooth quartics M_+,M_- and four points p_beta with beta^4=-1. The four
genus-three tails and all source-node exceptional curves contract to these
points. On C'_0 use M'_+,M'_- and p'_gamma with gamma^4=1.

## 2. Compute the actual pushed cycle, including degrees

The main quartics map to quotient M with degree four each; every tail maps
to T with degree two. On the inverse image of Gamma_(M->T'), its restriction
to M_epsilon x T'_gamma is the fibre product of a degree-four and a
degree-two finite map over an elliptic curve. It need not be irreducible.
Its full cycle pushes under projection to M_epsilon with degree TWO,
because this projection is the base change of the tail's degree-two map.
After contracting that tail its image is M_epsilon x {p'_gamma}.
No generic multiplicity is omitted: these main and tail components have
multiplicity one in the source fibre. Moreover Pi^{-1}(Gamma_j) is finite
flat over the regular graph, hence flat over the base. It is the closure
of its generic pulled graph, with no hidden vertical components.

There are 2*4 such pairs. Their total degree over the quotient graph is
8*(4*2)=64, independently agreeing with finite-flat pull/push.
For Gamma_(T->M'), reversing the factors gives degree TWO onto every
{p_beta} x M'_epsilon, again with eight pairs and total degree64.

Every curve above either bridge graph contracts to a point pair: both
source factors over a quotient bridge are node exceptional curves. There
are sixteen supports above each bridge graph, each of generic length four
from the two multiplicity-two source factors; their degrees again sum64.
Such
dimension-one pushforwards are zero, regardless of their scheme
multiplicities. Thus, as an equality of actual one-cycles, not just of
numerical classes,

    h_* b^sharp =
      2 sum_(epsilon,gamma) [M_epsilon x {p'_gamma}]
      +2 sum_(beta,epsilon) [{p_beta} x M'_epsilon].       (1)

Finite locally free degree and proper dimension-drop rules justify this
calculation even on reducible scheme fibres. Relevant foundations are
[Stacks push/pull](https://stacks.math.columbia.edu/tag/0EPC) and
[proper cycle pushforward](https://stacks.math.columbia.edu/tag/02R3).

The first-plane involution fixes each quartic AS A CYCLE and permutes the
four points by beta -> -beta. Therefore (1) is invariant under tau_1.
All contractions commute with tau. We conclude

    h_* ((1-tau_1^*) b^sharp / 2) = 0                    (2)

in the rational cycle group itself. This is stronger than a cohomological
or rational-equivalence cancellation. The supplied full four-tail sum is
invariant. More generally equal weights on antipodal pairs suffice. A
single FIRST-PLANE tail term is not invariant; a main x target-point term
is already fixed by the first-plane involution.

## 3. Pass through the actual join, without claiming injectivity

Over the source product use the projective-line bundle of the two pulled
back tautological lines, exactly as in Theory266. Its map to the octic is
proper. It factors through the analogous P1-bundle over C_0 x C'_0 on
central fibres. Flat P1-bundle pullback and proper pushforward commute in
the Cartesian square. Hence (2) implies

    beta_X = partial Xi_X = 0 in Z_2(Y)_Q,               (3)

for the pushed cycle representative, and therefore in CH_2(Y)_Q.
Concretely the unsigned boundary is twice the sum of sixteen cone surfaces:
the joins of either main quartic with any opposite-block contraction point.
Each cone lies in the signed central octic because each of its two blocks
satisfies its own degree-eight equation. First-block tau fixes or permutes
these cones, so the odd sum cancels. The cones are not asserted disjoint;
their intersections introduce no additional surface terms.

Using C^sharp instead of the regular surface S does not change the named
generic higher cycle. Proper localization is compatible with a common
proper refinement, or directly with closure of each cubical unit graph.
This allows a singular source product; it does not require an invented
flat map to the central octic. Formula (3) also applies at t=-2 after
interchanging the fourth-root signs. A unit d R^m(t-2)^a only multiplies
the boundary by m+8a, so cannot revive its zero coarse image.

## 4. What the semistable model now reveals

Let pi:X'->X be Theory269's model, Y' its central fibre and E=pi^-1(S)_red
for the sixteen-line support S. On the common punctured family Xi_X is
unchanged. Its actual cubical unit graphs may be closed on X' (or on the
proper strict component of a common refinement of the resolved join).
Their normalization and divisors of R define beta'=partial Xi' in
CH_2(Y')_Q. Proper functoriality gives pi_* beta'=beta_X=0.
The established support exact sequence therefore implies

    beta' in im(CH_2(E)_Q -> CH_2(Y')_Q),
    beta'|_(Y'\E) = 0.                                  (4)

This constructs the boundary as the localization of the SAME supplied
higher cycle and computes its common-open class. It does not enumerate
every exceptional surface in beta' or calculate its higher motivic/hypercover
representative. Those remain distinct questions.

There is also a source-supported NONVANISHING argument on the resolved
model, suggested independently during the source challenge. Suppose beta'=0.
Higher-Chow localization would extend Xi' from the punctured family to a
class in CH^3(X',1)_Q. Its ordinary higher cycle class would extend too,
and hence have zero cohomological residue along Y'. Theorem limThm(a) of
del Angel–Doran–Kerr–Lewis–Iyer–Müller-Stach–Patel, *Specialization of cycles
and the K-theory elevator*, [arXiv:1704.04779v2](https://arxiv.org/abs/1704.04779v2),
then implies zero singularity of the associated admissible higher normal
function. This contradicts Theory266's nonzero nearby Kummer/coinvariant
class for the same generic higher cycle.

Here every needed receiver condition is supplied: X' is smooth, projective
over the smooth local base, the punctured family is smooth projective, Y'
is reduced SNC, and Xi' has the admissible normal function already checked
in Theory266. The source uses d=dim X'=5, p=3, r=1, so its residue lands
in Borel–Moore degree 2(d-p)+r-1=4. Its theorem has no p>=d restriction.
We invoke only zero residue => zero singularity, NOT its separate
zero-singularity limit formula, and never apply it on singular X itself.
The main agent read the full statement and proof at the pinned source.
Consequently

    0 != beta' in im(CH_2(E)_Q -> CH_2(Y')_Q),
    pi_* beta'=0, and beta'|_(Y'\E)=0.                   (5)

This nonzero exceptional CLASS is not an enumerated exceptional cycle
or a formalized regulator theorem. It depends on the inherited geometric
and admissibility results and the exact sourced implication, separately
from the finite cycle computation. Multiplying the base unit by R^m(t-2)^a
scales this class by m+8a; for a nonzero coefficient it remains nonzero.

Theory266's nonzero nearby Kummer/coinvariant class is not contradicted:
the target is different and the contraction is lossy. We have upgraded
Theory267's external counterexample to a receiver-local vanishing theorem
for the actual named octic class. This closes the attempted nonzero
COARSE-BOUNDARY route for this cycle, not the Hodge benchmark, the global
atlas, a different cycle, or an exceptional/nearby realization.

## 5. Reusable mechanism and falsifiers

If a proper equivariant fold f sends a cycle z to an invariant cycle,
then f_* (1-tau)z=0. The exact invariant image, not mere source symmetry,
is the necessary datum. This instance is supplied by component degree
calculations and the complete tail orbit.

Controls: discard a tail or change its coefficient and the pushed odd
cycle can remain nonzero; forget source multiplicity on bridges and
finite-flat degree accounting fails even though their final push is zero;
replace projection degree two with four and the boundary is misnormalized;
nearby nonvanishing does not repair the vanished common-open image.
An executable finite cycle packet checks these bookkeeping identities only.
The geometric maps, flatness and Chow implications are the proof above.
