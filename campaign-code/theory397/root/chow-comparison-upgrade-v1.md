# Finite-field Chow upgrade of the disjoint/product comparison

This supplements `disjoint-product-comparison-v1.json`; its exact cohomology
matrices remain unchanged. The positive upgrade comes from the independently
reviewed Kerz–Saito/Albanese argument in
`review-geometry/mathematical-review-v1.md`.

For the actual proper abelian variety J11 over the characteristic-three finite
field, degree-zero CH0 is identified injectively with its rational point group.
This uses empty modulus in Kerz–Saito Theorem III/Corollary IV, the fact that
pointed geometric finite étale covers of an abelian variety are isogenies,
and the Lang/Frobenius coinvariant identification. It is not a statement about
the open punctured carrier or an arbitrary characteristic-zero variety.

The finite étale zero-cycle J11[2] has degree d=2^10. The sum of all its
geometric points is zero: in (Z/2)^10 every coordinate occurs an even number
of times. Thus [J11[2]]-d[0] has degree zero and Albanese zero and vanishes in
CH0(J11), over the original finite field. Individual two-torsion points need
not be rational. Push its product with J11 along (t,x)↦(x,x+t). This proves

    sum_(t in J11[2]) Gamma(T_t)=d Delta_J11

as an actual Chow correspondence, with the sum interpreted as the finite
subscheme correspondence. Together with finite-flat push-pull this proves
that d^-1 times the transpose graph is the two-sided inverse correspondence
to [2] after inverting2. Since [2]* is a bijective ring map on this Chow ring
with Z[1/2] coefficients, its inverse is a ring map as well. Scalar extension
to Z5 is valid; this does not claim integral invertibility at2.

Consequently the actual correspondence G in the root comparison (first
component, inverse[2], addition pullback) and the actual diagonal pullback F
satisfy FG=P_disjoint and GF=P_product at the Chow-correspondence level.
Their retained cup images are isomorphic after inverting2. The choice of
component is still retained; the specified NS14 action is still changed to
NS25. The actual order-two Chow classes are killed by this coefficient
change. Original coefficient/state comparison and characteristic-zero CM15
H1 maps are still separate obligations.

This is a co-consumer consequence of the finite-field CH0 source family; no
independent paper-execution credit is added for repeating its source proof.
