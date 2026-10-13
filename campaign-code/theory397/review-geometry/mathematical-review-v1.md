# Theory397 independent geometry review

This is a fresh conditioned skeptical review after the frozen blind packet. It
is advisory: the root decides admissions. No primary packet, old evidence,
atlas, grammar, goal, or git state was changed. The independent computation is
`independent_checks_v1.py`; its result is `independent-checks-v1.json`.

## Required correction: the actual theta detector

The primary `finitefield-chow-v1.json` uses the wrong theta multiplier in its
description of the full rational J11 translation family and the C13 order-53
class. For a genus-g Abel curve C in its principally polarized Jacobian,

    Alb(Theta . (T_t C - C)) = (g-1)t.

The translated intersection contributes g t. Pulling the translated theta
bundle back to C contributes the extra -t. This is also the already proved
convention in Theory395's `geometry-derivations-v1.md`, first section; the
correction preserves that convention rather than changing a sign retrospectively.
The primary multipliers 5 and 6 must therefore be 4 and 5 for J11 and J13.

The order-53 conclusion survives: 5 is a unit modulo 53. The assertion that
theta alone injects the entire 268-element J11(F3) group is false: theta
annihilates its two-torsion. The complete classification nevertheless survives
using the actual additional divisor already constructed in Theory394:

    D=(1-zeta)^*Theta, defined over F243,
    Alb(D . (T_t C11-C11)) = (11 I-(1-zeta)^dagger(1-zeta))t.

The independent script reconstructs its full 10-by-10 integral matrix from the
retained cyclotomic marking and verifies determinant one modulo two. This
detects every nonzero rational two-torsion point after extension to F243.
A nonzero restriction proves the original F3 cycle nonzero; no descent of D
to F3 is required or claimed. Theta detects the 67-part through 4t. Applying
these two detectors to the prime parts proves injection of the full group
Z/67 plus (Z/2)^2 into CH1(J11/F3). The degree of theta on C detects the free
coefficient, giving exactly Z[C11] plus Z/67 plus (Z/2)^2 for the span of all
F3-rational translates. The primary phrase claiming that no geometric F243
divisor is required must be superseded.

The separate computation of point orders has been independently reconstructed
using polynomial Euclidean composition and reduction of Mumford pairs, without
calling Sage's Jacobian group implementation used by the primary author. It
finds order 67 for the J11 point, order 106 for the J13 point, and the displayed
order-53 double `(x^2+2x+1,2x)`. The exact order-two Delta_v argument already
uses the appropriate non-theta detector and survives unchanged.

## Primary-source audit and a positive Chow upgrade

I read Kerz--Saito, arXiv:1304.4400v4, Theorem III and Corollary IV, pages 2--3,
from the primary PDF. For a smooth projective geometrically connected variety
over a finite field of characteristic different from two, empty modulus gives
the reciprocity isomorphism from degree-zero CH0 to the degree-zero abelian
arithmetic fundamental group. The source does not itself name the latter as
the Albanese; that is a necessary receiver-local argument.

For an abelian variety A with its rational origin, all pointed geometric
finite etale covers are isogenies. Thus the geometric fundamental group is
the product of the prime-to-p Tate modules and the etale p-adic Tate module.
The arithmetic origin splits the sequence, and abelianization takes
Frobenius-minus-one coinvariants. The Lang isogeny identifies these with
A(Fq), including the etale p-part. Its Frobenius value on a closed point is
the trace of that point, so the resulting CH0 map is the Albanese map (up to
a consistent reciprocity sign). This proves the claimed injectivity on the
actual characteristic-three J11 and J13 receivers. It cannot be transported
to characteristic zero or to the open punctured surfaces.

This argument also resolves the root's previously guarded multiplication-by-two
Chow inverse on the actual finite-field J11 receiver. Let dim A=g>=1. The
finite etale zero-cycle A[2] is defined over the base field, has degree
d=2^(2g), and its Albanese is the sum of every vector of (Z/2)^(2g), hence zero.
Consequently

    [A[2]] = d[0] in CH0(A).

This assertion requires neither rationality of each two-torsion point nor a
division by the degree of a splitting field. Push the external product of
this rational equivalence with A under `(t,x) -> (x,x+t)`. The resulting
identity in CH^g(A x A) is

    sum over t in A[2] of Gamma(T_t) = d Delta_A.

The sum is the scheme-theoretic fiber correspondence of [2]. Together with
the usual finite-flat push-pull identity, it proves that d^-1 times the
transpose graph is an actual inverse correspondence to the graph of [2]
over Z[1/2], hence after scalar extension to Z5. For J11, d=1024. Its induced
inverse pullback is a ring map because it is the inverse of the bijective
ring homomorphism [2]^*. Thus the root's diagonal/addition cup retract may
be upgraded from cohomology to a Chow correspondence on this receiver.

The finite-field and properness guards are essential to this proof. Inverting
two still kills the actual two-torsion Chow classes. This does not recover the
old NS14 action, supply the original coefficient/state connecting class, or
construct characteristic-zero CM15 H1 maps. This is one mathematical family
with the finite-field CH0 application, not independent literature credit.

## Literal K3 and all perfect kernels

The order-four automorphism is valid on the compact weighted model. I checked
the homogeneous equation and exhausted its three projective charts. On Y=1,
g fixes only (2,0,0), with tangent eigenvalues (i,-i). At [1:0:0:0], use X=1:
the denominator 4Y-1 changes the tangent eigenvalues to (-i,i). At either
[0:0:1:plus-or-minus i], use U=1; the tangent matrix in X,Y is
`[[i,-4i],[0,-i]]`. These points are smooth, with V eliminated by its nonzero
derivative. The square has (-1,-1) on each fixed tangent plane. Hence the
compact fixed counts really are four and eight, each with Lefschetz index one.

The independent character calculation gives multiplicities 8,6,4,4 for
1,-1,i,-i. The actual divisor permutation fixes H and reverses the five roots,
preserves the displayed Gram form, and has nontrivial rank two on the complete
sigma-fixed divisor lattice. The 14-dimensional symplectic coinvariant space
is rational (1,1); Lefschetz (1,1) gives divisor classes. Combining it with the
six invariant divisors yields rank eighteen, and the product graph projector
has rank twelve in the sigma coinvariant complement. Explicit integral marked
divisors, a full Poincare normalization, and a Kummer configuration are not
produced. The degree-two quotient and factor two in its holomorphic form are
correct. Rho is 18 or 20 because the remaining transcendental rank is even;
the original source's Picard-19 receiver remains distinct.

The E0 obstruction genuinely covers all perfect kernels on the fixed product,
not only graph kernels. Its rational nonintegral j proves E0 is non-CM. The
irreducible rational Hodge constituents of its powers are Tate twists of
Sym^r H1(E0). A level-two constituent has r=2, dimension three and endomorphism
algebra Q. The literal K3 transcendental Hodge structure is simple and has
Q(zeta3) in its endomorphisms; alternatively the new rank calculation makes
its dimension two or four. It cannot map nontrivially into a level-two
constituent. The source manuscript at lines 4671--4686 explicitly types each
homogeneous tau component as such a map. Algebraic perfect-kernel Chern
characters have no transcendental component, and Todd multiplication does
not create one. This excludes nonzero tau on the fixed S x E0^512, leaving a
compatible changed KS donor as a real producer obligation. The line square
-24 and its nonzero Atiyah obstruction also check correctly; this is not a
calculation of the original three Cech lifts.

## Other receiver and source boundaries

The independently enumerated Galois support of rational Hodge matrix entries
confirms Gaussian-to-CM3/CM5/primitive-CM15 Hom zero, without imposing
CM-linearity. Gaussian self-Hom is the positive dimension-two control. The
changed J5 donor has lower-CM5 Hom dimension four and primitive-CM15 Hom zero.
The degree-three curve quotient, norm-pullback identity, primitive transfer
and polarization multiplier agree. Its chosen real marking preserves all
85 topological chains while changing the Hodge structure and periods; the
four maps do not become four different original switch types. The compact
four-cup and the vanishing ordinary open four-cup are correctly distinguished.

The C11 polarized F,V construction has precisely candidate authority. Its
unit correction is compatible with the two Weil roots and the given mod-three
matrix, but neither the matching characteristic polynomial nor matching cup
proves the missing integral geometric basis comparison. The CM19 calculation
has the right norm-compatible character convention; a nonsquare discriminant
is an obstruction to an eigenline over Q(zeta19) for this one Frobenius, not
to every geometric factor after extension. Neither source statement is used
to erase its original field or same-surface obligation.

The nearby local chain maps, sheet homotopy and index-two base map are valid
with the stated orientations. They do not perform global branch-path gluing.
Bridge stabilization really multiplies its two smoothing parameters; the
cross coefficient two must retain the stack degree. The conductor's swapped
direct-sum determinant keeps the sign even though the ordinary tensor of its
two normal lines is trivial. The Blaschke boundary ratio is 5/3. On a compact
abelian variety, a nonzero translation vector contracts the Kahler form to a
nonexact one-form, so the moment-Lagrangian Hamiltonian hypothesis fails.

The new Fano ruling curve has degree-three Plucker coordinates with no common
zero; its cylinder is the actual scroll and remains in V. The good-reduction
elliptic spread distinguishes generic NS rank three from the special rank
six. Diagonal complete intersections and quadratic norms supply only the
bounded even-degree obstruction claimed. None classifies all possible curves.

## The root quotient and geometric realization

The serialized one-dimensional rational SDR has been independently checked,
and its tensor homotopy has the standard signed product form. Euler
characteristics with the unchanged low-degree torus homology give 84 and 259
top classes, confirming the extra 175. The declared cochain DGA is valid:
the kernel of the cochain retraction is a square-zero differential ideal,
with both coarse actions through the chosen augmentation. This is a new cup.
The changed positive metric makes the chain projection orthogonal and hence
reduces the graded adjoint. The original fine diagonal and fixed quotient
metric remain different objects.

For V=A minus P256, each punctured four-cube is equivalent relative to its
outer boundary to that boundary with k-1 additional three-spheres. Arc trees
and orientations give the stated equivalence under X, keeping the 85 chains.
The mixed Hodge exact sequence has ranks four in weight three and 255 in
weight four. On cohomology, U->V is restriction and retains the old residues;
on homology, V->U forgets the 175 new linking spheres. The finite torsion set
is not invariant under all original translations. No exact geometric strict
cochain comparison, canonical mixed-Hodge splitting, or original metric
realization follows just from the relative homotopy and SDR.

## Conditioned halo and reopening

Hodge gains the rank-twelve algebraic projector, actual quotient, precise
donor obstruction, and corrected finite-field torsion constructions. The
original simultaneous full18 kernel and CM15 switch remain open. Categorical
Kahler gains actual local attaching and conductor data, with a real
Hamiltonian obstruction; its original global/Floer and energy inputs remain
open. No extra claim for discrete-Lie or condensed-perfectoid is made by this
geometry review; the latter may consume the explicitly guarded crystalline
candidate, not an actual comparison theorem.

The positive Chow inverse is a cross-line reopening from the new finite-field
CH0 source to the retained-choice and coefficient receiver. Another promising
successor question is to express the literal K3 Euler integrals as explicitly
branched multivariable hypergeometric periods and test the Gamma/Fox-H
normalization tools on this actual geometric input. This is an unexecuted
proposal requiring its own branch, contour, and original-marking checks.
