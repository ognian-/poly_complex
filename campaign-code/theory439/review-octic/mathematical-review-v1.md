# Independent review of the Theory439 octic packet

**PASS within the stated receiver and bounds; advisory to root.** No mathematical
promotion, full-parent closure, or native composition is supplied by this review.
The reviewed proof is `octic/arithmetic-and-geometry-proof-v1.md`, SHA256
`8fd71eddf84078fe6f77afd9061cb583f43f948cfec37da9714a8978e8519107`.
The receiver is the smooth central signed Fermat octic. The integral rank36
input and its actual integral Pham duals remain inherited, separately reviewed
Theory438 results; this review uses them and does not silently reprove them.

## Independent reconstruction

`reconstruct_v1.py` imports no author code. It reconstructs all32768 diagonal
phase patterns from the frozen36 characters, all128 actual reduced Groebner
bases, and the eight coefficient automorphisms on those ideals. The resulting
128 scheme/class correspondence is bijective. Every diagonal stabilizer has
order256; every arithmetic scheme stabilizer has order1. The arithmetic lattice
matrices are reconstructed from the integral generator/dual coordinate
identity, rather than copied from the proposed Theory439 matrices.

Enumerating all256 subsets of the eight automorphisms independently recovers
exactly ten subgroups. Each fixed module, actual distinct-component orbit sum,
subgroup norm image, Smith invariant and image index agrees with the proposal.
In particular the full-group image has fixed rank6 and Smith factors
`1,1,2,2,8,8`, hence index256. The primitive class of the `(0,1,0)` orbit has
fixed coordinates `(2,0,0,0,-5,0)` and is nonzero. These results concern the
displayed orbit-cycle family. They determine neither the full integral Chow
descent image nor a nonexistence theorem for other rational cycles.

The geometric-integrality argument is valid. The diagonal quartic base is
smooth and integral, and its coordinate sections are smooth plane quartics,
hence integral. Their valuations independently detect the two quadratic
radicands. The monic quadratic extension is free of rank4 over the base ring
and injects into the generic degree4 field. Thus each component is reduced and
geometrically integral, and the orbit sums have multiplicity one.

`rational_ideal_v1.py` reconstructs the descended rational ideal by an alternate
elimination. It introduces actual field variables `p=c,j=i` with
`p^4+2=j^2+1=0`, together with `x2^2=p*A`,
`p*x5^2=(j-1)*B`, `U=j*W`, and the localization equation. Eliminating these
variables gives exactly the31 reported saturated generators. The Hilbert
polynomial is `64*t^2-128*t-2144`, degree128, and the ambient equation vanishes.
This verifies the equation output independently of substituting the author's
three proposed rational generators into the same calculation. Saturation is
essential: the ambient octic equation is already a witness lying in the
saturation but outside the unsaturated three-generator ideal.

The proposed descent follows from [Stacks0CDR](https://stacks.math.columbia.edu/tag/0CDR)
applied to the invariant ideal sheaf and its inclusion in the structure sheaf;
the canonical conjugation data satisfy the cocycle condition. Faithful flatness
preserves the ideal property. [Stacks0245](https://stacks.math.columbia.edu/tag/0245)
also applies because a closed immersion is affine. Neither theorem divides
an arithmetic norm by a stabilizer from a different group action.

## Rank38 and singular intersections

The three displayed planes lie on the signed octic. Independent linear algebra
gives stacked ranks6 and5, respectively. At the single intersection point
`[eta:1:0:0:0:0]`, both plane tangent spaces lie in the smooth octic tangent
space and meet only in the projective radial line before projectivizing.
Thus the intersection multiplicities are exactly0 and1. The343 plane
characters and their phases are disjoint from the36 residual characters and
their complements, so the asserted orthogonality is valid.

The coefficient-extraction proof of primitivity is sound: pairing an integral
class `a*h²+v+b*Pi` with `Pi0` and `Pi1` gives `a` and `a+b` as integers.
Subtracting the resulting integral plane/hyperplane combination reduces to
the inherited primitive rank36 theorem. This is stronger than a determinant
calculation alone. The explicit block Gram matrix has determinant
`343*2^276`; its independently computed Smith factors agree. The alternative
dual adjustment is also valid, without claiming that the uncomputed old-to-new
plane periods have been numerically evaluated.

The singular scheme was independently computed from all3-by3 Jacobian minors.
On each of the six projective coordinate patches it equals the two stated
node schemes, with no omitted support or embedded singular structure. Each
side has degree8; the Jacobian determinant has the stated inverse. The local
quadratic form has nonzero determinant `-2*c²`, so the sixteen singularities
are ordinary double points. The three blowup charts are smooth; their
exceptional conic has the restriction of `O(-1)` from the projective tangent
cone, namely `O_P1(-2)`. This resolves the singular surface inside the smooth
fourfold and supplies no semistable singular ambient family.

The no-common-zero coefficient argument proves that the complete intersection
surface is a regular codimension2 immersion in the smooth octic even at its
nodes. The normal sequence gives `c1=0,c2=20*h²`, self-intersection320 and
primitive square288. [Stacks0FV9](https://stacks.math.columbia.edu/tag/0FV9)
applies by base-changing the immersion along itself: the resulting morphism
is the identity of the surface and the excess bundle is the normal bundle.
This clarifies the earlier draft's ambiguous phrase “identity base change”;
the frozen proof already includes the correct diagram interpretation.
[Stacks0FVA](https://stacks.math.columbia.edu/tag/0FVA) retains its independent
regular-center and blowup hypotheses and does not prove a singular ambient
specialization.

## Runtime, source priority and limits

Ten independently generated public subprocess tests pass: three changed
accepted inputs, including a negative multiple, an intermediate fixed field
and the zero cycle; seven hostile inputs reject arithmetic or diagonal norm
division, Boolean target coordinates, a nongroup, a changed receiver, an
authority override and the wrong action. All outputs preserve
`automatic_promotions=0`, `native_ports=0`, and the unknown full Chow image.
The output is a separately callable exact finite service, not a native rule.

The cached Aoki source supports the declared priority: Theorem1.1 supplies
linear-cycle characters, Theorem1.4 the Shioda/Ran joining/deletion mechanism,
Remark2.2 the standard curves, and Corollary2.3 rational Hodge algebraicity for
prime-power Fermat degrees. The cited Aljovin–Movasati–Villaflor abstract
explicitly names quartic and quintic fourfold computations. This comparison
does not establish exhaustive novelty of the rank38 sector or orbit equations.
The moving first-order calculation is a separately pinned shared input and
requires its own moving-lane mathematical review; this packet receives no
duplicate execution or independent-reconstruction credit for it.

The first independent reconstruction attempt encountered the unavailable
external `Singular` binary when using a relative number-field polynomial
ring. Switching to an explicit absolute-field isomorphism enabled the bundled
libSingular engine; the complete reconstruction then passed. Both logs are
retained. This was an environment adapter failure, not a failed mathematical
identity. All review files are advisory and no authoritative record was edited.
