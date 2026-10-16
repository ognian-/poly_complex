# The individual original complete intersection is not the curved-branch target

This is a new receiver-local obstruction, pending independent review. It
clarifies the original294 comparison obligation rather than abandoning it.
The existing relative existence and effective rank-two recipes remain inputs.

Let Z be the literal unprojected `(2,2,4)` complete intersection at the
Fermat basepoint in Theory294 section6. Its selected projection is A. On the
k=1 curved branch, the persistent Hodge subspace within the original four
marked classes is exactly

    V1=span_Q(v0=A+C-D, v1=B+C+D).

The geometric projector e is flat over the native family and respects Hodge
types. If the individual flat class `[Z]` remained Hodge identically along
this branch, then `e[Z]=A` would remain Hodge identically. But A is not in V1:
writing A=r*v0+s*v1 forces r=1,s=0 from the A,B coordinates and then gives
nonzero C,D coordinates. This contradicts the exact Theory294 classification.
Consequently **no relative family of algebraic rational cycles on that whole
germ can represent the flat transport of this particular individual Z**.
A finite cover of the germ cannot remove a local Hodge-type obstruction.
This does not preclude pointwise jumps or deformation on a different branch.

There is also a useful integral intersection diagnostic at the basepoint.
The smooth octic ambient fourfold contains the complete intersection as a
regular codimension-two immersion. Indeed the containment certificate
`F=q1*g1+q2*g2+Wplus*Wminus` and smoothness of F imply that the three
coefficients cannot vanish simultaneously along Z. Its normal exact sequence
is therefore

    0 -> N_(Z/X) -> O_Z(2)^2 + O_Z(4) -> O_Z(8) -> 0.

This argument does not require asserting that the chosen equations make Z
smooth everywhere. The complete-intersection regular immersion and the
normal exact sequence suffice for the self-intersection formula. Thus

    c(N)=(1+2h)^2(1+4h)/(1+8h)=1+20h^2 modulo h^3,
    Z^2=20*16=320,
    (Z-2h^2)^2=320-4*16+4*8=288.

The selected projector is self-adjoint for the intersection pairing: finite
group averaging is self-adjoint, and on its image the inverse of rho_q²
equals rho_q² because rho_q^4 is in the averaged group. It kills the ambient
class. As `A^2=32`, the unselected primitive residual has square256.
It is nonzero and cannot be erased by the selected period receiver.

The V1 basis has Gram96*I2, while the primitive class of Z pairs with it by
`(32,0)`. Its orthogonal projection to V1 is `(1/3)*v0`; the residual has
square `288-32/3=832/3`. These equalities are exact necessary diagnostics,
not an identification of the missing residual's individual marked coordinates.

Accordingly the next comparison must specify compatible combinations of the
original complete intersections whose e-projections lie in V1, retain their
unselected components, and test those components' Hodge transport. The
existing signed projected combinations already solve the V1 class problem;
they neither claim nor need to equal this individual unprojected Z in Chow.
Original equation reconstruction, quartic ambiguity, total/strict corrections
and any unrestricted Chow comparison remain explicit obligations. The newly
proved obstruction stops an impossible literal transfer from consuming more
campaigns while preserving the wider comparison question.

The numerical companion records normal Chern coefficients and the exact
rational projection arithmetic. Authority comes from the displayed argument
and the retained Theory294 geometric projector and Hodge-plane classification;
these finite arithmetic checks do not prove those inherited inputs anew.
