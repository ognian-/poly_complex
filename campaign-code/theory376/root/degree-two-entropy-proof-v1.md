# Primitive degree-two classes retain alternating-form information

This is a root-authored candidate, pending independent review and adjudication.
The prospective question and current-library search were frozen before this
construction. Coefficients are integral throughout.

Let X be the three-skeleton of the standard 3-grid product four-torus and let
G=(Z/3)^4 act by translations of one grid step. We consider integer cellular
2-cocycles on X, each having the same six compact 2-periods. A probability law
on these cocycles must be G-invariant. Its entropy is Shannon entropy on the
countable set of integral cochains, not entropy of a von Neumann algebra state.

Write e_i for the integral degree-one classes in coordinate order. The minimum
entropy for profile alpha=e_1 wedge e_2 is log(9), whereas that for
omega=e_1 wedge e_2 + e_3 wedge e_4 is log(81). Both six-period vectors are
primitive. Consequently their gcd alone cannot determine this degree-two
minimum, unlike the codimension-one formula proved in the companion note.

## Necessary stabilizer restriction

For a subgroup H of G, set L_H=Z^4+H/3 inside Q^4, using integral representatives
of H. Translation acts freely on cells with unchanged increasing-axis
orientations. H-invariant integral cochains therefore are exactly cochains on
the quotient cell complex, which is the three-skeleton of R^4/L_H.
Degree-two cocycles and their cohomology are unaffected by adding the top
four-cells. The integral torus cohomology ring identifies the image of quotient
degree-two cohomology in that of the original torus with Lambda^2 L_H^*.

The reduction modulo 3 of L_H^* inside (Z^4)^* is the annihilator ann(H):
an integral covector belongs to L_H^* precisely when it pairs to a multiple
of 3 with every representative of H. Hence an H-invariant cocycle with
class a must satisfy a mod 3 in Lambda^2 ann(H). Contracting this expression
with any h in H gives zero. Thus H is contained in the radical of the
alternating form a mod 3. This is a necessary condition; it is not asserted
to be sufficient for arbitrary integral degree-two profiles.

For alpha the radical is span(e_3,e_4) in the coordinate vector space over
F_3, of order 9. Every alpha cocycle has stabilizer of order at most 9,
so its orbit has at least 9 elements. For omega the alternating matrix is
the direct sum of two nonsingular 2 by 2 skew blocks; its radical is zero.
Every omega cocycle has a free G-orbit, of size 81.

## Actual native cochains attaining the bounds

Index a positively oriented 2-cell by its increasing pair I and its lower
grid vertex v in {0,1,2}^4. Define J_12(I,v)=1 when I=(1,2) and v_1=v_2=0,
and zero otherwise. This value is independent of v_3 and v_4. Its coboundary
vanishes: the only possible differences are in directions 3 or 4, where
it is constant. Its compact periods are 1 on the coordinate (1,2)-torus
and zero on the other five. Its stabilizer consists exactly of translations
in directions 3 and 4, so it has a nine-element orbit.

Define J_34 in the analogous manner. J_12+J_34 is a cocycle with profile
omega and trivial stabilizer. Translations preserve the cell direction I,
so the two summands cannot cancel a stabilizer failure in the other summand.
These constructions live on all 486 actual native 2-cells. They satisfy
all 324 native degree-three coboundary equations, not a projected model.

Any invariant law is a countable mixture of uniform finite orbit laws.
If the orbit masses are w_O, its entropy is
H(w)+sum_O w_O log |O|, also as an extended nonnegative quantity.
The lower bounds therefore hold for all invariant laws, and the uniform
laws on the displayed orbits attain them. Equality requires a single orbit
of the minimum size; this note does not classify all such orbits.

## Provenance, guards, and successor

The integral exterior-ring and covering-lattice inputs are the primary
Hatcher passages pinned in general-grid-primary-book-pins-v1.json. The
new alternating-rank comparison follows from the displayed descent argument
and the actual cellular witnesses checked by degree_two_controls_v1.py.
The earlier searchable Gamma2 full-fibre entry uses a different punctured
receiver; it is not imported as a proof of this native statement.

No symmetric metric, Hamiltonian or Floer construction is supplied by an
alternating form. No homology/cohomology variance change, coefficient
rationalization, native search executor, or original EML/Fold adapter is
implicit. The next question is the full integral six-period stabilizer
criterion, including divisibility beyond reduction mod 3 and actual
operation maps. Broader object-per-dimension, poly, RDIC and retained-choice
commitments remain open.
