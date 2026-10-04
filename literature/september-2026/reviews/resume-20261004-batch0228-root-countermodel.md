# Receiver-local check of the closed-pair M-basis proposition

Pinned source: `2609.24065v1/source/main.tex`, SHA256
`10d1b2b6b5b2160ec6e58de09fe40b55eb0eabefece215fdadfc3d2b5250365e`.
The definition at150–156 requires continuous biorthogonal functionals,
dense linear span and totality. The literal proposition at318 assumes:
for each closed pair X strictly contained in Y, there exists an M-basis
of X that extends to one of Y. It does not quantify over every preselected
M-basis. Root actually reread150–188 and302–325 in untruncated deliveries
5a38d6 and827320 before this reconstruction.

Take E = C^R with the product topology, over the complex field, in ZFC.
It is a complete Hausdorff locally convex topological vector space. It is
separable: the countable family of polynomials with coefficients in Q+iQ
is dense. Indeed, a basic neighborhood restricts only finitely many
distinct real coordinates. A complex interpolating polynomial attains
the required values there, and sufficiently close rational complex
coefficients approximate those finitely many evaluations. This density
argument does not assert that E is metrizable or has a countable M-basis.

Write V = C^(R), the algebraic direct sum. Then E is the full algebraic
dual V*, with pointwise convergence on V. If Y is a closed linear
subspace of E and K is its annihilator in V, then Y = K-perp. To see the
reverse inclusion, an x outside Y admits a basic finite-coordinate
neighborhood disjoint from Y. Its finite coordinate projection lies
outside the projected linear subspace, which is closed in finite
dimension. A finite-dimensional linear functional separates that point
from the projected subspace. Its pullback belongs to K and is nonzero
on x. Thus Y identifies with (V/K)* with its pointwise topology. Every
continuous linear functional on Y is evaluation at an element of V/K:
continuity bounds it using finitely many evaluation coordinates, so it
vanishes on their common kernel and factors through their finite image.

Now let X be any closed subspace of Y. Put W=V/K and let L be the
annihilator of X in W. The same finite-coordinate argument gives
X=L-perp in W*. Choose a Hamel basis of L and extend it to a Hamel basis
B of W, using the basis-extension theorem in ZFC. With these coordinates
Y is homeomorphic to C^B; X consists exactly of the coordinates that
vanish on the basis of L. This is a homeomorphism, since each element of
W is a finite linear combination of basis elements, and every basis
element has a representative in the original direct sum V.

For each b in B, the coordinate vector delta_b in C^B and evaluation at
b form a biorthogonal pair. Their finite spans are dense in the product,
and the evaluations are total. The vectors indexed by B minus the
basis of L, with the corresponding restricted evaluations, form an
M-basis of X. Adding the remaining coordinate pairs extends this basis
to an M-basis of Y. This verifies exactly the existential closed-pair
extension hypothesis for every closed X strictly contained in Y. The
zero subspace has the empty basis. No arbitrary given basis-extension
claim is needed.

Nevertheless E fails C0. For each real r, let M_r be the closed
coordinate kernel {f:f(r)=0}. Their full intersection is zero. A
countable selected collection omits some real s; delta_s belongs to
every selected kernel and is nonzero. Thus no countable selection has
zero intersection. In particular, the source's separability-to-countable
M-basis step at322 is invalid for this separable nonmetrizable TVS.

This independently reconstructed argument rejects the literal general-TVS
proposition at318 under its displayed hypotheses. It does not reject
the separable metric-space theorem at237–272. Authority remains a
receiver-local mathematical reconstruction with the ZFC basis-extension
guard; it is not a Lean proof, an atlas mutation, or source-wide theorem
certification. The original native card remains a proposed countermodel
with its original bytes and advisory authority. The363 finite interpolation
checks in the accompanying control are only rational finite shadows;
the infinite-product reasoning is given above, not inferred from them.
