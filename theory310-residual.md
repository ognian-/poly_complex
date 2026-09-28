# Theory310 — A nonframe minimum-six orbit and exact residual gluing

Authority: a native finite lattice theorem, with an exact rational exhaustive
certificate for one coset and transport by the already established isometries.
It is not a construction of new effective cycles, a saturation theorem, or a
classification of all radical minima.

## The residual is a coupled lattice, not an independent real vector space

Use the positive rank175 Gram Q of Theory305 and the actual integer-coordinate
action and radical lifts of Theory306. Split the last48 coordinates off:

    Q = [[K,B],[Bᵀ,D]],    A=K⁻¹B,
    D−BᵀK⁻¹B=16I₄₈,      R=[−A;I₄₈].

For every rational vector (a,w), completing the square gives the exact identity

    (a,w)ᵀQ(a,w) = (a+Aw)ᵀK(a+Aw) + 16 wᵀw.                 (1)

The residual rank is127. Integrality couples its projection to the frame:
for integer a,w, the residual projection lies in the affine coset Aw+Z¹²⁷.
The matrix A is half-integral and the binary rank of 2A is4. Its kernel on
integer tails is precisely the old code H(w mod2)=0. Thus forgetting this
four-bit syndrome would change the available integer configurations.

The two saturated intersection lattices are

    Λ₀ = Z¹²⁷×0,    Λ_F = {Rw : w∈Z⁴⁸, H(w mod2)=0}.

They are Q-orthogonal, but

    Z¹⁷⁵ / (Λ₀⊕Λ_F) ≅ (Z/2)⁴.                              (2)

Indeed tail projection identifies this quotient with Z⁴⁸/ker H. The exact
Hermite basis and full Smith reconstruction in the packet give index16.
This is the same general projection/gluing mechanism as the K₇ lane, with a
different native receiver: here exponent2 and order16, there exponent48 and
order1536. No equality of those lattices is asserted.

## An actual previously nonattaining class

Number coordinates from zero. Set

    v = −e₂₆ + e₂₇ + e₃₃ + e₄₅,   x=v/2.                  (3)

The source matrices give xᵀQx=6. Its full123-coordinate address is reconstructed
from L mod2; the first12 quotient coordinates vanish, so it is an actual
radical class. Its48 tail coordinates are zero. Appending v mod2 to the old
rank48 frame image raises the rank to49: this is **not** a frame-group class.

We prove its full native coset minimum is6, not merely an upper bound. Let U
be the stored integer LLL change of basis. The certificate checks det U=±1
and Q′=UᵀQU exactly, and changes the complete parity address to U⁻¹v mod2.
It then enumerates this parity coset through norm4 using a checked exact
positive rational LDL factorization. The recursion explores4468 nodes,
finishes, and finds no vector. Pruning is by rational square inequalities;
LLL supplies coordinates only and does not certify optimality.

The full radical extension Z¹⁷⁵+(1/2)L_rad Z¹¹¹ has an integral Gram with even
diagonal, verified in an integer Hermite basis. Therefore every norm in this
coset is an even integer. Positivity and nonzero parity exclude0; the complete
enumeration excludes2 and4; (3) attains6. This proves the minimum.

The three native S₄ generators preserve Q, the radical, frame subgroup and
zero-tail locus. Their orbit contains12 distinct full parity classes, all
outside the frame, and all of minimum6. The packet retains each full175
witness,123-bit address and native generator word. This is not12 independent
enumerations: one complete proof is transported by exact isometries.

## Why a broader failed search is retained separately

An exploratory search over the entire rank127 zero-tail superlattice exhausted
its50000-node budget. That traversal is incomplete and gives no global
nonexistence or minimum claim. It is unrelated to the successful complete
4468-node proof for the one specified coset. Both routes remain visible.

The global zero-tail minimum, all other nonframe minima, all nonattaining
frame minima, integral saturation and effective cycle realization remain
open. The new outcome is one proved nonframe orbit plus the finite coupling
law (1)–(2), not a norm oracle or a Hodge-class producer.

The literal search service accepts only the twelve registered native parity
addresses and returns their exact witnesses and scoped proof. An unfamiliar
address is outside this service, not a certificate of larger minimum.
