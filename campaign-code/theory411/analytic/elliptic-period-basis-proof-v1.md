# Actual elliptic target lattice and certified Betti extraction

The target is the fixed compiler curve E: Y²=X³−1 over C, with differential
η=dX/Y. Let ζ=exp(2πi/3), and orient the lift a₀ of the ray [1,∞] by going
from 1 to infinity on Y=+sqrt(X³−1), returning on the other sheet. Then

    ∫a₀ η = Ω = 2∫₁∞ dX/sqrt(X³−1) = (2/3) B(1/6,1/2) > 0.

The last equality follows directly from s=X⁻³. The automorphism
R(X,Y)=(ζX,Y) sends η to ζη, so a₁=R(a₀) has period ζΩ.

These are an integral basis, not merely a sublattice. On the X sphere take
the tree with center infinity and three radial edges to 1,ζ,ζ². Its double
cover has four vertices and six edges. The two lifts of each edge give three
integral edge-difference cycles, freely generating H₁ of that graph. The
complement of the tree is simply connected and contains no branch values,
so its preimage consists of two disks. Their oriented boundaries give one
primitive relation between the three cycles: each edge-difference appears
once, with a sign fixed by its orientation. Thus any two cycles give an
integral basis of H₁(E,Z). Equivalently their transverse intersection has
absolute value one. The R-equivariant orientations have the relation
a₀+a₁+a₂=0: their periods sum to zero, and the period map on an elliptic
curve is injective on H₁(E,R). This also supplies an independent sign check.

Put z₆=1+ζ=exp(πi/3). Replacing a₁ by b=a₀+a₁ is an integral basis change
of determinant one. The target period basis is therefore (Ω,z₆Ω). Its
positive complex orientation has Im(z₆)>0. Multiplication by z₆ has matrix
M=[[0,-1],[1,1]] in this basis.

The source is the actual compact C: v⁶=x(x²−1)(x²−4), with roots
−2,−1,0,1,2 and the inherited upper-bank sixth-root convention. The exact
normalized map attached to catalog index r has

    X=−Q₂(x)/v²,  Y=i B₃(x)/v³,  B₃²−Q₂³=P,
    fᵣ*η = i hᵣ(x) dx/v⁵,
    hᵣ=B₃ Q₂'−(2/3)Q₂ B₃'.

Its equation, degree six, and exact complex-place selection are completed
Theory410 inputs. The new calculation evaluates these known coefficients
as outward complex balls. It does not use interval overlap as a proof of
the polynomial identity.

For interval i and monomial j, x=i−2+t, t=u⁶/(u⁶+(1−u)⁶), converts
xʲ|P(x)|^(−5/6)dx into a regular integrand on [0,1]. Arb certifies all
sixteen real integrals. The upper-bank phase is
exp(−5πi(4−i)/6), and the closed adjacent-sheet difference has the further
factor (1−z₆)z₆ᵏ. Multiplying by i hᵣ gives the actual closed-cycle period.
Deleting either factor would compute a different object.

Every such period belongs to Ω Z+z₆Ω Z because the exact algebraic map
sends an integral closed source cycle to an integral target cycle. If its
normalized complex ball is z, set n=Im(z)/Im(z₆), m=Re(z)−n Re(z₆).
The program verifies that each ball contains one integer and lies strictly
between the adjacent integers. Existence comes from the map and topology;
the interval calculation proves uniqueness. This is a certified lattice
label, rather than a rational reconstruction guess.

The resulting four 2×20 maps (24,27,48,51) are individually surjective over
Z and have pullback cup 6J. Their combined 8×20 matrix has Smith factors
(1,1,1,1,1,1,3,3), hence index nine in Z⁸. They span exactly the primitive
sixth-root rational character. The saved exact rational 4×8 matrix A obeys
A B=P for the original Work2 quotient; its denominator is three. This
does not identify P with the mixed Eplus×Eomega compiler quotient. The
old CM/non-CM and deck-involution mismatch remains a completed guard.

The calculation is at the fixed lambda-zero fiber. Actual local family
maps, global monodromy, higher cochains, residue80, and the full surface134
marking need their own constructions. The companion genus-two 3-torsion
calculation may explain this index-nine gluing, but group orders alone do
not establish that comparison.
