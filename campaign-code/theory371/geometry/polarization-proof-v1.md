# Actual restricted polarizations for the CM15 factor compiler

This is an append-only companion to proofs-v1.md §4. The full actual principal
polarization is the physical A14 skew intersection matrix J in the fourteen
oriented adjacent-cycle basis. For each SATURATED factor lattice L_d, use its
actual integral kernel basis B_d from CM15-integral-factor-gluing-v1.json,
and restrict the form to B_d J B_d^t. A connected abelian subvariety inherits
the ample polarization by restriction; it is not automatically principal.

Exact alternating Smith data give symplectic elementary types

    X3:(5),     X5:(3,3),     X15:(1,1,3,15).

The corresponding polarization kernel orders are25,81,2025. All cross-factor
pairings are exactly zero in the actual marking. Equivalently, polarization
preservation by sigma permits a nonzero eigen-pairing only between opposite
labels, which lie in the same cyclotomic factor. The product of elementary
polarization type entries is5*9*45=2025, agreeing with the degree of the
addition isogeny from the saturated H1 lattice sum. Determinant of each
restricted Gram matrix is the square of that factor's type product; no
numerical rank or principal-polarization assumption is used.

The primitive divisor compiler therefore uses an actual polarization of type
(1,1,3,15). Its associated map X15→X15dual is an isogeny of degree2025,
not an integral dual isomorphism. This does not invalidate rational divisor
span or all-power pairing, but every proposed integral Poincare-kernel/diagonal
comparison must retain that finite kernel and its chosen rational inverse.
The full A15 principal polarization used in the existing ordered four-map
separator remains a different map. These are useful actual native geometric
inputs for the compiler, not an exceptional CH2 surface producer or a standing
Hodge-gate output.
