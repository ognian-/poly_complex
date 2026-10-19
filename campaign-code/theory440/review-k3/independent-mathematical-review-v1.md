# Independent reconstruction of the K3 arithmetic comparison

This is an advisory mathematical review. Root owns admission. I reconstructed
the algebra and point counts without importing the proposed checker. The
companion `independent-reconstruction-v1.json` records exact computations.

## Quotient equations and the rational correspondence

The Tate translation formula is correct. The line through the order-three
point and `(x,y)` has slope `y/x`; the third intersection has first coordinate
`-B*y/x^2`, and elliptic inversion gives second coordinate `-B^2*y/x^3`.
Reduction modulo the curve equation verifies preservation, order three, cyclic
permutation of the displayed root triple and inversion's transposition.

The sextic resolvent is correct, including its sign and coefficient. I used
independent root triples `(r,s,-r-s)` and `(t,u,-t-u)`, multiplied all six
pairing factors, and obtained

`(w^3-3*b*v*w-(27/2)*c*d)^2-Delta1*Delta2/4`.

Specializing the second constant coefficient to2 gives equation(8). Changing
the sign of the cubic constant fails the universal identity. The function-field
generation is a separate argument: each pointed elliptic cover has degree six
and deck group `S3`; the product cover has degree36 because its variables are
independent. Over the first curve's function field, the three second-curve root
functions span the faithful standard `S3` representation and have precisely
their sum-zero relation. Distinct pairings can agree only if the differences
of their three first-root coefficients are equal, hence all zero. Their
stabilizer is therefore exactly diagonal `S3`. This proves the stated invariant
field and geometrical irreducibility, including at smooth CM parameters. It
does not construct an isomorphism from either displayed elliptic K3 model.

The radical-free map also admits a direct degree argument. On its generic
target, choose one of the three roots of `z^3=e/D` and one of the two roots of
`W^2=d/D^2`; the displayed equations then recover `xi` and `eta` uniquely.
All six choices satisfy the source equations. This proves degree six on the
function fields, independently of the inherited complex coordinate comparison.
The exclusions used for this calculation are generic affine denominators;
they do not shrink the stated smooth parameter domain.

Direct differentiation gives

`htilde^*(du wedge dx'/y') = 3*z*dz/W wedge dxi/eta`.

The inherited pointed donor differentials pull back as `(z-1)dz/W` and
`(z+1)dz/W`, so the proposed factor `3/2`, and after the degree-two trace the
factor3, are correct. The involution eigenspaces give zero cross trace. The
actual change `eta_old=i*eta` respects the specified torsion point, so it also
respects the cyclic-three quotient used in439. The integral transcendental
comparison and its factor2 remain inherited439 input, now conjugated by explicit
maps. The coefficient `1/6` in the Kummer comparison follows from the image
`kappa^*T(Km(A))=2T(A)`; it is not an integral Chow-correspondence claim.

For a general characteristic-zero field, phrase the complex comparison using
an embedding of a finitely generated field of definition into `C`; an arbitrary
large characteristic-zero field need not itself embed into `C`. The rational
maps and algebraic correspondence are defined over the stated field regardless.

## Explicit good reduction at the separating prime

The finite point count needs good reduction of the actual smooth K3s. The
following argument supplies that missing local detail rather than inferring it
from a good-looking Weierstrass equation.

Work over `R=Z_5`, at `a=2`. The four singular sections `u=4,-4,5,infinity`
are disjoint modulo5. In local coordinates their equations are

`y^2=x^3+t^m*U(t)`, with `m=3,3,2,4` and `U(0)` a unit.

The infinity chart is `X=t^4*x`, `Y=t^6*y`, and its final coefficient is
`c*t^4*(1-16*t^2)^3*(1-5*t)^2`, for `c=-1` or `1/9`.
Since2,3,4 are units in `R`, after a finite unramified extension and an etale
local coordinate change `t'=t*U(t)^(1/m)`, the local equations are constant
`A2`, `D4`, `E6` equations. The following blowups resolve them relatively:

- `A2`: write `(y-t)(y+t)=x^3`; one blowup of the relative singular section
  resolves it. The `x` chart is `uv=x` and the other two charts are smooth.
- `D4`: the first blowup's `t` chart is `Y^2=t*(X^3+1)`. It has three disjoint
  ordinary double-point sections over a finite etale algebra. Blowing up that
  complete singular locus resolves them; the other charts are smooth.
- `E6`: the first blowup's `t` chart is `Y^2=t*X^3+t^2`. Completing the square
  makes it `UV=-X^6/4`, an `A5` singularity. Successive ordinary blowups leave
  `A3`, then `A1`, then a smooth chart. The first blowup's other relevant chart
  is `Y^2=x+x^2*T^4`, which is smooth along its exceptional divisor.

These operations blow up the whole relative singular locus, not a chosen
exceptional chamber. Their centers and resulting modifications are invariant
under descent from the etale cover. Thus the local resolutions glue and descend
to a smooth proper model over `R`. This also explains why a bad-characteristic
or colliding-section specialization must be excluded. None occurs here.

The elliptic discriminants are units at5: the first is
`-2^12*3^3*a^2/(a^2-1)^4`, and the second is `-2^4*3^3`.
The rational order-three subgroup is finite etale, so its abelian quotient has
good reduction. Its2-torsion is unchanged by the degree-three isogeny. Blowing
up the finite etale2-torsion and taking the involution quotient gives the usual
smooth Kummer model over `R`, since2 is invertible.

## The actual finite-field separation

Independent enumeration gives six points on each elliptic factor over `F5`,
six points on each quadratic twist, and four rational points on `Aminus[2]`.
The Kummer quotient followed by the four rational-node resolutions therefore
has `(36+36)/2+5*4=56` points. This also agrees with Rybakov's Theorem7.1.

The `I0*` resolution has its rational central component, rational proper fibre
component, and one rational exceptional arm: cubing is bijective in `F5`.
Each contributes `3*6-2=16` points. The leading square classes at the `IV` and
`IV*` fibres are both the square class of `c`; for `c=-1=1/9=4 mod5` they split.
Their counts are respectively `3*6-2=16` and `7*6-6=36`. The two smooth
fibres each have six points by direct enumeration. Both K3 models therefore
have96 points. These are counts on the resolved surfaces, not the singular
affine equations.

Consequently their Frobenius traces on `H2` are70, whereas the Kummer trace is30.
Smooth proper base change applies to the models just constructed. A
`Q`-isomorphism would identify these Galois representations and hence their
Frobenius traces. The claimed two non-isomorphisms at `a=2` follow.
Equal counts would supply no converse; none is asserted.

The seven independently enumerated finite instances include a changed prime,
parameter and nonsplit fibres. They agree with the proposed finite formulas.
The integral complex transcendental isometry is compatible with these unequal
total traces: it does not identify the full arithmetic algebraic lattice.

## Generic assertion and sources

The generic argument is valid once the stated smooth proper families are made
explicit. The same relative singular-locus blowup construction works over
`Z[1/(6*a*(a^2-1))]` locally on its parameter base: singular sections remain
disjoint, the units above remain units and the equisingular charts use only
etale unit roots. The quotient abelian scheme and its Kummer resolution exist
there as well. In particular both smooth proper families exist on a connected
open over `Q` containing `a=2`.

A generic isomorphism gives an isomorphism of their generic `H2` Galois
representations. Both factor through the fundamental group of this smooth
base, and the generic fundamental group surjects onto it. Their lisse systems
would therefore be isomorphic on that base, including the `a=2` pullback.
The preceding Frobenius separation excludes the generic isomorphism over
`Q(a)`. This conclusion uses the relative-model argument; an isolated
special-fibre mismatch alone would not prove it.

I checked the pinned Rybakov1006.5959v3 text, section7 and Theorem7.1: it gives
the Kummer zeta-factor and point-count formula for odd characteristic.
Schuett–Shioda0907.0298v3 sections4.4–4.5 give the additive-fibre resolution
and valuation classification away from2,3; section7.10.1 gives the pointed
order-three Tate form. The translation and sextic identity above were
independently derived, rather than attributed to either paper. No exhaustive
object-level priority result follows from this source comparison.

Advisory conclusion: the explicit quotient field, rational twist map and
normalization, scoped integral comparison, concrete arithmetic separation and
generic separation are supported with the relative-resolution clarification.
Retain all six K3 facets. In particular a coordinate map over a sufficient
extension, the residual algebraic-lattice descent action, further actual CM
lattice calculations and object-level priority remain open.
