# Theory319 — a codimension-two producer immune to point-exception ambiguity

This is a conditional geometric construction with explicit input, not an
algorithm producing a bundle from an arbitrary Hodge class. Source existence
of the Weil/hyper-Kähler embedding remains source-scoped. The following
Chow argument isolates a reusable improvement of its implementation.

## 1. Geometric input and the exact target

Let B' and B be smooth projective abelian fourfolds, s:B'→B an isogeny,
p:Btilde=Bl_(B[2]) B→B the point blow-up, q:Btilde→K(B) the resolved
Kummer quotient, and i:K(B)→X an actual smooth closed embedding into a
smooth projective hyper-Kähler sixfold. These are supplied geometric maps,
not outputs of a Hodge-number or quaternionic test. The construction of
2607.18341 supplies such input for its very-general discriminant-one Weil
family up to isogeny. Its map B dashrightarrow K(B) is not everywhere
defined. Exceptional and special fibres cannot silently inherit existence.

Define the actual rational Chow class

 z=s* p_* (i q)* c2(T_X) in CH²(B')_Q.                       (1)

Pullbacks to smooth varieties are the ordinary Chow-ring pullback;
p_* is the proper pushforward. Here s* denotes pullback, not pushforward.
Equation(1) uses a resolved graph and does not pretend that a rational map
has an unrestricted functorial pullback on every cohomology operation.

Our initial target is z modulo divisor products on this supplied family.
The source establishes a nondivisor component; checking its exact pure
Weil normalization and all Néron–Severi contributions is separate source
work. We do not assume every smooth fibre of an arbitrary family has the
same Hodge numerator, or declare an unaudited remaining class open.

## 2. Removing finitely many points makes the correction unique

Set S=s^-1(B[2]) and U=B' minus S. The omitted set is generally not B'[2].
Since S is finite and dim B'=4, localization for Chow groups gives

 CH_2(S)=0 → CH_2(B') → CH_2(U) →0.

Thus restriction CH²(B')→CH²(U) is an isomorphism, integrally. Every
codimension-two class on U has a unique extension to B'. A cycle supported
on a point-exceptional divisor in a resolution and of dimension2 pushes
to zero when its image is finite. This is why the formula below needs no
guessed exceptional correction in codimension2.

On U, the map f to X is unramified and differential-injective (locally an
analytic immersion, not necessarily a global scheme-theoretic immersion):
s is étale, the Kummer quotient is
étale away2-torsion, and i is an embedding. There is an exact sequence

 0 → T_U → f* T_X → N →0,

with N an actual algebraic rank-two normal bundle. T_U is trivial and
det T_X is trivial. Consequently c1(N)=0 and c2(N)=z|_U in CH²(U).

Choose an ample line bundle H on B', write h=c1(H), and extend N to a
coherent reflexive sheaf on B'. For sufficiently large integer m its twist
is globally generated. Restrict a general global section to U; it is a
regular section of N tensor H^m there, with zero scheme Z_U of codimension2
(or empty in the zero-class case). Let Z be its cycle closure in B'. Then

 [Z_U]=c2(N tensor H^m)=c2(N)+m²h²|_U.

The restriction isomorphism proves the integral identity

                       [Z]-m²h² = z.                     (2)

All choices of extension, sufficiently large m and regular section satisfy
the same identity. Thus we obtain actual surfaces minus complete intersections,
not only a harmonic representative, from the supplied geometric producer.
Existence of generators/regular section is the stated projective algebraic
premise; no claim that their equations have been computed for a generic
Weil fourfold is made. This is a choice-parametric construction, not a
universal executable Hodge inverse.

## 3. Generalization and exact boundary of the argument

For a smooth n-fold and a closed omitted locus S of dimension<n-p,
localization gives CH^p(X)≅CH^p(X minus S). Therefore any codimension-p
cycle producer on that open set extends uniquely. This is a standard
localization consequence, now applied to the actual producer, not a claim
of a new general localization theorem. When dim S>=n-p uniqueness is not
automatic: on a surface, removing a point destroys the degree-one point
class in CH². The support bound cannot be replaced by a numerical match.

For a general rank-two N with c1(N)=c, the correction is instead

 c2(N tensor H^m)=c2(N)+m h c+m²h².                       (3)

Dropping the mixed term is invalid outside the determinant-trivial receiver.
Fixed-bundle deformations leave c2(N) fixed; finding a new target component
requires new bundle/correspondence data, as proved in the torus pilot.

## 4. Transport and unresolved extension

An isogeny transports rational Chow classes with s_*s*=deg(s) id, retaining
the denominator if divided afterward. Markman's rational Hodge-isometry
correspondences offer another guarded producer, with their K3^[n] scope,
rank-normalized kappa and Todd factors. Neither result supplies a direct
octic map: Theory261's Albanese obstruction and rank-zero semiregularity
problem remain unchanged. A concrete new octic correspondence or a new
Weil-type receiver outside the source family remains missing.

The attempted extension to arbitrary discriminant/higher-dimensional Weil
varieties is not licensed. Section1.15 of2607.18341 obstructs the required
degree-two K3-type route in its general cases. What remains productive is
an explicit representative on a named source family, or a genuinely different
producer; source failure is not global Hodge nonalgebraicity.

The finite service verifies rank-two Chern-root identities and the integer
support inequality. It does not manufacture N, an embedding, an isogeny or
a regular section from input labels. automatic_promotions=0.
