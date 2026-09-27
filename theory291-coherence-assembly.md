# Theory291 — actual cycle producer and rational assembly on its own image

The independent corrected source/geometry review in theory291-review-hodge.md
admits the specific producer pair
A=e[Z], B=rho_q^*e[Z], where Z is the actual degree(2,2,4) complete
intersection on the finite cover of the smooth octic. These are rational
signed algebraic cycles. Their intersection Gram matrix is exactly 32 I2,
by the separately reconstructed source formula and four-term determinant.

Define Phi:Q² -> H⁴ by Phi(u,v)=uA+vB, and O(alpha)=(alpha.A,alpha.B).
Then O Phi=32 I2. Thus Phi is injective, and on its own image the inverse
coordinates are O/32. The input pair (16,32/3) constructs the actual rational
cycle A/2+B/3, with exactly those two intersection coordinates.

This matrix is not invented from a dimension count: its columns are supplied
by actual algebraic cycles, and its entries are their verified intersections.
It is also not the missing Theory284 projected-boundary producer matrix.
For an arbitrary external class alpha, its two pairings alone do not prove
alpha=Phi(O(alpha)/32); they determine only the observed component. The
executable therefore constructs an element in the known image and explicitly
does not recognize external-target membership.

The projector has denominator 2|G|=1024. Hence multiplying A/2+B/3 by6144
gives an integral signed combination of actual automorphic images of Z.
This is a sufficient denominator, not a minimal denominator or a statement
about saturation of the full integral Hodge/Chow lattice. Neither effectivity
nor descent of a chosen cover branch to Q(T) is asserted.

Executable: apoly/theory291_coherence_assembly.py. The common coherence
test suite checks reconstruction and rejects floats, old-target names,
and extra external-target fields. automatic_promotions=0.
