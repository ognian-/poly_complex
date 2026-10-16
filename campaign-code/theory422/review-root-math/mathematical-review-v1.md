# Theory422 independent review of the NS and octic root mathematics

This is an advisory mathematical review. It grants no atlas, callable-registry,
native, or Lean authority. Root remains responsible for integration. The
pre-existing Theory418 maps, Theory421 marked comparison, and Theory296
relative existence are explicit prerequisites; unrelated old campaigns were
not replayed.

## NS field and compact differential result

The original field identification is valid. Starting from the original
quartic and putting `v=r*y*t`, multiplication by `r^4*t^4` gives
`v^4+6*v^2+16*v*r*t-3=0`. Thus the displayed sign of `r` is forced.
The equations for `t(t+1)` and `w^2` follow without choosing a new radical.
The three inverse identities for `t_j` were independently expanded in a
three-variable polynomial ring. Their denominators are nonzero functions:
`t_j=-t_l` would imply `u_j=u_l`, whereas their displayed difference is
nonzero. Hence this is the original C49, not an auxiliary same-genus cover.

I reconstructed the divisor table by Laurent series over QQbar at all 16
relevant geometric points of E0. At quartic branch points I used
`v=v0+z^2`, and at both infinities `v=z^-1`,
`w=+/-z^-2*sqrt(1+10z^2+9z^4)`. These independently reproduce all orders
of `t`, `2t+1`, and `q`. They also check each of the 49 proposed forms at
every point: 784 nonnegative integral local orders.

Connectedness of `h^2=q` is not inferred merely from the even divisor. If
q were a square, its inverse square root f would have
`div(f)>=P+I-A`. On the smooth affine quartic, `Q*f=A(v)+B(v)*w`.
The two infinite conditions bound degrees by 3 and 1; the two v=0
conditions force A and B divisible by v. Vanishing on the four opposite
Q-branches is a four-by-four homogeneous system in the coefficients of
`v,v^2,v^3,v*w`. I independently obtain rank 4 over Q, hence over C.
Thus this double cover is connected and étale, and Eprime has genus 1.

The cube classes remain independent after this unramified double cover:
J3 forces the exponent of `(2t+1)/t` divisible by 3; B then forces the
exponent of `1/t` divisible by 3. The subsequent degree is 9. The eight
ramified E0 points lift to 16 Eprime points, with inertia 3, giving genus
49 by Riemann--Hurwitz.

Completeness can be checked independently of the claimed completeness of
the polynomial ansatz. Within every block I reconstructed the coefficient
matrix and checked its row rank. The sum is 49. Distinct characters of
the actual group C2 x C3 x C3 make the blocks independent, while the local
series checks show holomorphy. Genus 49 therefore proves that these 49
forms exhaust the holomorphic differentials. The 25/24 parity split and
six odd kappa-invariants follow. This gives no values for the original
98 oriented geometric integrals and no original-marking comparison.

The four maps given by s, p, sp, sp^2 have quotient genera 13, 13, 17, 9.
I verified the projectors as nine-by-nine permutation-representation
matrices, independently of the candidate's group-ring implementation.
Their ranks are 1,2,2,2,2, and they are orthogonal idempotents summing to
the identity. Pullback and norm for the actual finite curve maps realize
these rational operators on the Jacobian. For each intermediate quotient,
the image of its connected norm kernel pulls back isogenously onto the
corresponding nontrivial projector image. Their dimensions 12,12,16,8,
with the base elliptic factor, sum to 49. This proves the stated rational
isogeny decomposition, with no integral gluing or polarization assertion.

The new elliptic nonisogeny guard is also valid. An independent binary
quartic invariant computation gives `j=35152/9`. Direct enumeration over
F5 gives traces -2,0,0 for the Legendre representative, Eplus, and Eomega;
all three discriminants are units at 5. An isogeny over C between the
algebraic elliptic curves descends to a number field, since its kernel is
finite torsion and the quotient and final isomorphism are algebraic. It
and its dual extend to good reduction by the Néron property; their
composition stays multiplication by their degree. They therefore remain
nonconstant isogenies on the special fibers, including when that degree
is divisible by 5. Ordinary/supersingular status is an isogeny invariant,
so the reductions contradict the existence of the complex isogeny.

I additionally checked the required elementary reduction criteria against
Andrew Sutherland's primary lecture notes, Theorems 14.1 and 14.2:
https://math.mit.edu/classes/18.783/2017/LectureNotes14.pdf . The web tool
read the source; an attempted direct download returned HTTP403, so no
downloaded-content hash is claimed. Milne section17 supplies the separate
good-reduction extension input. A hostile control constructs an actual
degree-two isogeny between two unequal j-invariants, confirming why a bare
j comparison would not suffice here.

## Octic family and equation bounds

The factorization of `u^2-1` and `u_t^2-1`, the seven distinct finite
boundary points, and the additional infinity point check independently.
On their complement the three root equations have nonzero right sides;
in characteristic zero they define a finite étale cover. The native
parameter squares obey `s^2-4=4/(u^2-1)` and its target counterpart.
Thus the stated smooth native domain is correct. The removed quadratic
roots are singular native parameters, and the remaining removed places
are poles outside the affine family. This does not resolve compactified
or singular fibers.

There is one necessary proof addition to the v1 text: fiberwise extension
of rational maps does not by itself prove extension to a relative morphism.
On this smooth base curve both elliptic families are abelian schemes, so
they are the Néron models of their generic fibers. The native curve
families are smooth over the base. The Néron mapping property therefore
extends the generic maps uniquely, locally at each DVR and hence globally.
Their degrees remain 16: the degree of the pullback of a relatively ample
line bundle is constant in a proper smooth curve family. Similarly the
generic isogeny retains degree 6. The maps are proper and quasi-finite,
hence finite; the smooth source and target and equal dimensions give
flatness. This supplies the missing hypothesis for the graph construction
on the full stated open set, with no extra deleted points.

With that addition, `D -> C_s` is a base change of a finite flat degree16
map and is flat over the base. The joining projective-line bundle is also
flat. Generic components all dominate both curves; the actual triple
inverse proves degree-one proper pushforward on every fiber component.
Alternatively, the scheme-theoretic generic closure is torsion-free over
each base DVR and hence flat. Proper pushforward commutes with
specialization of fundamental cycles, retaining special multiplicities.
The contraction algorithm described in the candidate is valid: after a
finite localization a monic Gröbner basis has coefficients in the base
ring, so polynomial division proves equality with the generic contraction;
saturation contracts back before projective saturation. This is a finite
ideal algorithm, not an already expanded elimination computation.

All 512 diagonal projector actions preserve the deformed monomial
`t*X3^4*X4^4`, because the stated exponent condition forces its phase to
be 1. The simultaneous source-coordinate line scalings likewise preserve
the native curve equations. Thus the signed line combinations and the
1024 signed actions are relative algebraic correspondences. The known
origin comparison transports through this flat family of cycles. Only
the two actual transported classes are involved; the argument does not
trivialize the full rank24 integral local system.

The degree calculation is `8*16+8*96=896` for each uncombined effective
image cycle. Its preservation in the family concerns cycle degree with
multiplicity. There are at most 64*1024 raw occurrences. For
`r=A/D,s=B/D`, denominator16 from the inverse matrix, 32 from the signed
line expression, and 1024 from the projector give `2^19*D` as a clearing
integer. The Hadamard coefficient identity gives
`896*(|c0|+|c1|)=112*max(|r|,|s|)`. Multiplication gives the stated integral
degree bound `58720256*max(|A|,|B|)`. Independent changed inputs on all
four branches verify this bookkeeping, including zeros and cancellation.
None of these integers is an optimal degree or an integral saturation
index.

The inherited origin proof and the native graph producer are necessary
inputs, not new results of this review. Original24/Pham saturation,
singular fibers, unrestricted Chow corrections, and general marked-class
reconstruction remain open. Theory296 relative existence is retained;
the new contribution is the specified moving equation algorithm and its
uniform bounds.

## Callable scope, hostile controls, and authority

The NS service was tested on five new coefficient requests, and every
resulting nonzero form was checked at all compact places. The octic service
was tested on sixteen new requests. Eight new malformed or changed-receiver
requests were rejected. Three deliberately nonholomorphic differential
forms fail compact orders; the cleared-equation example `(a*x)` and the
collision `x^2-a*y^2` detect premature specialization and discarded
multiplicity. These services emit exact expressions and finite ideal
specifications respectively. They do not compute periods or expanded
Gröbner ideals, and are not native atlas composition by this review.

Recommended record verdicts are bounded acceptance for the NS portions of
83,88,89, and acceptance for the octic portions of 77,79,88 after the
relative-morphism paragraph is incorporated. The root2/discriminant and
324-catalog assertions also appearing in record88 are outside this review
and require their geometry-lane review. No full parent commitment closes.

Estimated substantive independent review effort is 14 agent-minutes:
five compact-field/divisor and completeness analysis, five independent
computation implementation, three relative-family and bound analysis, and
one quotient/nonisogeny guard analysis. Reading, administrative preparation,
and source-download failure receive zero paper-to-execution credit; this
review claims zero protected execution credit.
