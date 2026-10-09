# Full nearby normalization on the actual CM7 nodal receiver

Fresh cross-paper author advice, for independent/root mathematical adjudication.
The actual CP2 Source portfolio returned paper 2610.00289. Its selected primary
TeX and the new CM7 receiver are pinned in
`surprise-question-proposal-freeze-v1.json` before this calculation.

The source's lines 738–817 recall the standard ordinary-zero motivic nearby
formula for a regular function on a smooth characteristic-zero total space.
The at-infinity compactification theorem in lines 1256–1339 is a different
receiver and is not applied here. The general SNC formula is an imported
foundation; the following substitution and its guards are reconstructed.

Let `B = Bl_(p,0)(C7 × A1)` be the actual Theory366 model, where
`C7: v² = u⁷ − 1` is the smooth projective genus-three curve. The proof in
`geometry/CM7-nodal-comparison-proof-v1.md` supplies a proper map `B → A1`,
regular total space, and reduced central fibre `D = C7 ∪ E`, with `E = P1`
and a single transverse rational intersection point `p`. In the local node
chart the base parameter is exactly `t = z ξ`. Thus both components have
multiplicity one. Every Kummer cover appearing in the SNC formula has degree
`gcd(1) = gcd(1,1) = 1` and has trivial motivic monodromy action.

Push the relative nearby class from `D` to `Spec Q`. In the absolute localized
monodromic Grothendieck ring its three nonempty strata give

    S_B = [C7 \ {p}] + [P1 \ {p}] + (1 − L)[{p}]
        = ([C7] − 1) + L + (1 − L)
        = [C7].

Here `L = [A1]`, and `[P1] = 1 + L`. The generic fibre is literally the
constant curve `C7`, so this agrees with its class, without an inference from
numerical rank. By contrast the ordinary scissor class of the reduced central
fibre is

    [D] = [C7] + [P1] − [p] = [C7] + L.

Consequently `S_B − [D] = −L`. In the SNC formula the intersection stratum has
coefficient `1 − L`, whereas in the raw stratification it has coefficient one.
Suppressing the intersection correction gives the wrong full invariant even
though both `D` and the nearby fibre have integral H1 of rank six. Suppressing
the rational tail happens to give the right absolute nearby class here, but is
not a legitimate replacement for the general formula.

After base change to C, the Hodge–Deligne realization of the smooth projective
curve is

    E(C7; u,v) = 1 − 3u − 3v + uv.

The central fibre instead realizes to `1 − 3u − 3v + 2uv`. Their difference is
`uv`, which is nonzero even after the Lefschetz class is inverted. Thus the
extra `L` in the raw central class is an actual separator, not merely a
presentation artifact. At `u=v=1`, the nearby Euler characteristic is −4 and
the central Euler characteristic is −3. The difference is the extra degree-two
rational-tail class; it is not lost H1, a monodromy rank, or an integral cycle
on a different target.

The blowdown `B → C7 × A1` is proper and an isomorphism away from the central
fibre. The source's proper-modification identity for the open pair gives an
alternate route: use `V = C7 × G_m`, whose closed complement is the central
curve. Push the nearby class through the blowdown, then to Spec Q. This agrees
with the constant-family class `[C7]`. This alternate argument is another
proof path for this same family, not an independent training example. Equality
after push to Spec Q does not identify the relative nearby classes over the
different bases `D` and `C7`, and does not identify their maps to the cusp.

The source explicitly records that motivic Hodge realization sees the signed
Euler specialization. From this Grothendieck-ring identity alone one cannot
recover an integral chain equivalence, the whole filtered degreewise Hodge
object, or a Chow correspondence. Those inputs come separately from the
actual marked comparison in the geometry packet. The original cusp map still
kills its degree-one realization and must not replace the blowdown.

The dependent triplebase receiver `t = t1 t2² t3³` may have singular total space
at coordinate intersections. The displayed SNC computation therefore is not
applied to that space directly. A literal regular toric/DVR resolution and its
multiplicities/Kummer covers are required before carrying this full invariant
through those singular charts. Even where the degree-one local system stays
constant, raw central strata remain a different receiver.

This bounded result supplies a concrete compiler normalization guard:
regularity, multiplicities, actual closed boundary, intersection correction,
absolute versus relative base, and realization level must survive a change of
geometric model. It supplies no standing 329/octic/Kuga–Satake cycle, no native
integral weight splitting, and no independent rank-three valuation producer.
