# Theory411: conic functions, torsion labels and local geometric transport

The fixed Theory410 prime conic ideals, common K192 complex place, norm maps
and fixed-catalog Chow theorem are inputs. The opening questions and atlas /
corpus queries were frozen before choosing the constructions below. No old
Hodge40 existence or original-P target mismatch is claimed anew.

## Explicit functions for an entire saturated subcatalog relation lattice

Let S be the actual surface V²+u⁶=P(t,z), and retain anti-conics24–35 and48–59
at their existing common coefficient place. The twelve input norm equations
B_i²−Q_i³=P give q_i=u²+Q_i and the actual two sheets V=±B_i. For each triple
with Q,ζ₃Q,ζ₃²Q and fixed B, exact polynomial multiplication gives

    (V−B)(V+B)=−(u²+Q)(u²+ζ₃Q)(u²+ζ₃²Q) on S.

The q factors define six opposite-sheet pairs per block. The sheet factors
V−B define the corresponding triples, each with multiplicity one. Indeed,
B and Q are coprime, so V+B is nonzero at the generic point of each V=B
conic; the three q factors are distinct. Their homogeneous degrees are2 and3.
The exact check evaluates all24 literal catalog ideals, including opposite
sheets, in the same K192. It does not substitute a conjugate coefficient place.

There are20 homogeneous section factors: twelve q's and eight sheet cubics.
For an integer exponent vector n, their product is a rational function on S
exactly when the total homogeneous weight is zero. The degree-zero exponent
lattice has rank19. Its divisor image has rank15 and equals, with index1,
the complete integral relation lattice of the24 actual marked divisor classes.
The latter span a rank9 lattice. The Hermite transformation is retained, so
this is constructive lattice equality, not only a rational rank comparison.

The callable candidate takes24 signed integer coefficients. It reconstructs
coordinates in the integral relation basis, rejects a nonrelation with its
exact residual, and emits the corresponding20-factor rational function.
The polynomial factors are exact pinned expressions, homogenized to their
specified degrees; expansion of their large products is unnecessary. The
numerator and denominator degrees before cancellation are both computed as
sum(weight·positive exponent) and sum(weight·negative exponent). Thus every
accepted input has a concrete degree bound and a verified principal divisor.
External product with either fixed elliptic divisor gives the corresponding
codimension-two rational equivalence. The ambient174-divisor relation lattice,
arbitrary CH2, and correspondence composition remain separate problems.

## The same norm equations have finite torsion information

On the genus-two curve G:y²=P(x), set D_i=(Q_i,y−B_i) and κ=2∞.
The divisor of y−B_i is3D_i−3κ. The reduced degree-two divisor is not canonical,
so T_i=[D_i−κ] has exact order3. Bruin–Flynn–Testa's genus-two descent paper,
section2, supplies a resultant formula for the Weil pairing. Its monic
normalization matters: H_i=Q_i/lc(Q_i), λ_i=−lc(Q_i)³. We use

    e₃(T_i,T_j)=(λ_j/λ_i) Res(B_j−B_i,H_j)/Res(B_i−B_j,H_i).

All six pairs among24,27,48,51 are exactly1. Independent Mumford arithmetic
then determines the actual relations: in the basis(T24,T27), these four
points have coordinates(1,0),(0,1),(1,2),(1,1). All81 additions in their
nine-element subgroup and16 additions using Sage's separate implementation
are checked. The subgroup is maximal isotropic in G's four-dimensional
3-torsion space. It is not a full symplectic marking. In particular the
four independent elliptic differential pullbacks forget information when
encoded by these two-dimensional torsion labels.

The analytic and integral lanes independently construct the actual8×20 Betti
matrix B of these four elliptic maps. Its image has index9, with quotient
F₃². Their explicit congruence matrix has each two-column block equal to
T_i⊗(1,−1). Consequently there is a marked abstract isomorphism

    coker(B) → <T24,T27>,  [(m_i,n_i)] ↦ Σ(m_i−n_i)T_i.

The20 actual source columns vanish under this map, and equality of the two
orders proves the induced isomorphism. Both deck actions are−I: the original
sixfold deck map induces y=v³↦−y on G. This identifies explicit marked finite
groups. It does not construct a canonical geometric cover, Prym correspondence,
or a comparison independent of the chosen elliptic periods and torsion basis.
Those are new successor questions, rather than inferred geometric theorems.

## Local lifting of the norm conics

Consider the polynomial map (B₃,Q₂)↦B₃²−Q₂³ between two seven-dimensional
coefficient spaces. Its differential is (b,q)↦2B₃b−3Q₂²q. If B₃ and Q₂ are
coprime, its kernel is zero: Q₂² divides b, but deg b≤3<4, so b=q=0.
Thus it is an isomorphism. The checked source mechanism is the invertible
Jacobian criterion for an étale map and unique infinitesimal lifting.
It applies after inverting the resultant and restricting to smooth sextics
and conics, in characteristic zero.

An exact inverse is implemented by Euclidean arithmetic: reduce
q=−p·(Q₂²)⁻¹/3 modulo B₃, then b=(p+3Q₂²q)/(2B₃). Every one of the seven
monomial tangent directions is checked on each of the four actual conics.
For P_a=x(x²−1)(x²−a²), a=2+ε, first and second coefficients are emitted
and checked against the full norm identity modulo ε³. A common-factor
hostile example has deficient tangent rank and is outside the étale domain.

This supplies an actual algebraic local family after retaining a solution
on the étale coefficient cover. Its conic classes and induced elliptic-map
cohomology are locally flat under a compatible topological trivialization.
It does not make a global marking path-independent or compute braid monodromy.
The two specially retained conic targets have t·u and u·z terms and are not
of this norm form. Their separate normal-space calculation is recorded in
retained-conic-deformation-derivation-v1.md; applying the seven-variable
shortcut to them would be a receiver error.

## Boundaries and source use

The BFT application is exact on actual divisor equations and includes monic,
field, support and sign guards. The étale criterion becomes an implemented
seven-direction inverse and actual second-order lifts. These are paper-to-
execution work. Search retrieval, repetition of source statements and the
consumer bookkeeping have no independent execution credit. Written arguments,
computer algebra, interval certificates from the analytic lane, independently
reconstructed arithmetic, and a public checked service retain different
levels of authority. No broad parent or standing benchmark gate is closed.
