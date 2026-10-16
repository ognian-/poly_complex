# Independent checks of root423 selected octic boundary operands

This checks `../root/octic-tail-maps-output-v3.json`, with selected native target
t=+14. Earlier opposite-sheet versions are not substituted.

For H²=Z⁸+1, eta⁴=-1, set X=4 eta²(H+1)/Z⁴ and
Y=8 sqrt(2) eta³(H+1)/Z⁶. Direct calculation gives

    Y²-X³-16X = 64 eta⁶(H+1)(1-H²+Z⁸)/Z¹² = 0.

Moreover W=Z²=2 sqrt(2) eta X/Y and H=XW²/(4eta²)-1, so the induced
elliptic function field is exactly k(Z²,H). The map has generic degree two,
with the two sheets Z and -Z. Pole denominators extend by properness on the
smooth projective curve; affine denominator omission is not a new component.

For z⁴=sigma(x⁴+y⁴), sigma=±1, the quartic map
X=4sigma x²/y², Y=8sigma xz²/y³ also satisfies Y²=X³+16X. Generically X fixes
two choices of x/y; Y then fixes z²/y², and each has two z/y choices. Its degree
is four. Therefore the two quartics contribute degree eight and four tails
degree eight, recovering the generic degree sixteen.

The proposed stable source has two genus-three quartic components and four
genus-three hyperelliptic tails. Each tail joins the two quartics. The dual
graph has six vertices and eight edges, hence first Betti number three. Its
arithmetic genus is 2*3+4*3+3=21, exactly that of a smooth plane octic. This
independent genus check supports the tail inventory, but does not itself
construct the stable model or its descent.

The local isolated hypersurface spectrum with weights (1/2,1/8,1/8,1/8,1/8)
has 7⁴=2401 monomials. Exactly 300 have unit eigenvalue, leaving 2101 per
point. On nonunit eigenspaces the global vanishing-cycle sequence identifies
the nearby middle cohomology with the direct sum of local vanishing cohomology:
the cohomology of the central fiber has trivial monodromy. Thus four points
supply 8404 nonunit dimensions; summing local unit dimensions would not compute
the global unit sector.

These are independent algebraic and topological checks, not global promotion.
Original24/Pham integral markings, signed projector cancellation, global unit
extension and the full Chow specialization remain under root review.
