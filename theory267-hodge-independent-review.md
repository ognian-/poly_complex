# Theory267 — independent Hodge/support review and selective formal kernel

Reviewer role: independently reconstruct the supplied quadric obstruction,
the original octic strata, and the finite support-descent producer. This is
not a blind Hodge benchmark pass or a literature-authority promotion.
Baseline `adbdfe6c2d8649c8313ca526bf6851d23c9f1c9c`;
`automatic_promotions = 0`. No Hodge source, atlas, grammar, or historical
record was edited by this reviewer.

Reviewed mathematical packet SHA256:
`ed1075d1ed86a8489602e2b8461ca407261477afb003ae9d2f3c9d3a6856ddbd`.
Reviewed final producer SHA256:
`b6b37a93fcb862c9cbd4c6f43bcf02e8d10a346b0b027cb58185d94bdd4a6207`.

## Mathematical reconstruction

**Quadric.** On s≠0, the change a=z−sw, b=z+sw is invertible and identifies
the family with the constant quadric xy=ab. The two marked lines meet once
and belong to opposite rulings. Thus A²=−2 and hyperplane degree(A)=0; the
trivialization fixes both rulings, so their difference has identity monodromy.
The Kummer boundary on the original singular model is literally zero because
both flat line closures have the same multiplicity-one special line.

Blowing up the ideal (x,a) gives the two proper-transform charts
`x=au,b=uy` and `a=xv,y=vb`. These are three-dimensional smooth affine charts;
the derivatives of s with respect to a and b are respectively −1/2 and 1/2.
In the first chart the strict transform of L+ is a=0: imposing s=0 then gives
uy=0, with each irreducible component appearing once. The exceptional curve
is a=y=0 there; the other component a=u=0 is the strict special line. The
strict transform of L− is u=0 and only the latter component occurs. Thus the
boundary difference is exactly +E with the manuscript's ordering, and proper
pushforward of E is zero by the dimension rule for cycle pushforward.

On the central minimal resolution F2, write the intersection form in basis
(E,F) as `[[-2,1],[1,0]]`. The two ruling specializations E+F and F both have
square zero and intersect once, whereas their difference E has square −2.
These independently checked intersection controls agree with the chart
calculation. Projectivity supplies an ample intersection detector for the
nonzero Chow class E. Nothing here decides the original octic central Chow
image; the example obstructs an unguarded general implication.

**Octic.** The t=2 derivatives force x2=x5=0 and the two quartic block
equations, including when a block is zero. Each nonzero block has four
distinct projective roots. Their sixteen joins share exactly the eight
endpoints; no interior point belongs to two different joins. The total-space
derivative restricted to a line is −λ⁸−μ⁸, nonzero at each endpoint and with
eight simple interior zeros. This proves the 128 count on the *original*
total space, not a count of whole singular lines there.

After the specified R⁸ cover, dt/dR vanishes at R=0 and the completed-square
identity gives the manuscript's local equation. On a line interior, the
coordinate changes using x0⁴ and x3⁴ have nonzero derivatives, so the étale
chart is justified. At a distinguished point η⁸=−1, the coefficient has a
simple zero (8η⁷≠0); a further étale coordinate ξ=1+η⁸ would give
`UV−z⁸−w⁸+R⁸ξ=0`, not the generic unit-coefficient model. Endpoints require
different charts. The manuscript correctly keeps all three strata separate
and explicitly does not construct their ambient resolution or support maps.
K4,4 is used only as an incidence summary, not as the homotopy type of a
union of complex projective lines.

## Independent native validation

The intended conda path in SETUP.md is absent in this environment. The
available pinned mathematical runtime is
`/home/ogi-agent/.local/bin/glibc-local-run`
with `/home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python`,
SymPy 1.14.0. This wrapper changes the working directory to `/`; review runs
therefore used absolute import paths.

Before execution the reviewer communicated this finite suite to the main
agent: all 729 pairs consisting of a 2×2 contraction and 1×2 detector with
entries in {−1,0,1}; four fractional/zero/redundant-target edgecases; and the
F2 intersection controls above. A separate `fractions.Fraction` elimination
routine tested descent by comparing the row ranks of c and the stack `(c;ℓ)`.
It did not call the producer's nullspace or linear solver. Results: 529
descending and 200 obstructed cases, all matching the producer. Every returned
extension was directly multiplied by c; every lost witness was directly
checked in ker(c) with nonzero detector value. All four additional cases pass.

One hostile input issue was found and reported: SymPy's `Rational('1/0')`
raises ZeroDivisionError, outside the original ValueError/TypeError handler.
The main author added ZeroDivisionError to the handler. The reviewer then
confirmed typed ValueError rejection of `1/0`, `0/0`, boolean and floating
coefficients, a wrong-shaped detector, and ragged contraction: six hostile
cases. The final producer's chart controls and 128-point count also pass.

These finite checks do not compute Chow groups, a geometric contraction map,
nearby cycles, or the actual exceptional-support space of the octic.

## Kernel-checked reusable result

The new file
`env-lean/EnvLean/Theory267Support.lean`
has SHA256
`8dc41923155934ca68b7b7fd54dd140288100742efaf853a7f2c635868068b08`.
The command

```
./lean-env.sh lake env lean EnvLean/Theory267Support.lean
```

passes with four theorems and no `sorry`:

1. `detector_descends_to_image_iff`: a supplied detector factors through im(c)
   if and only if ker(c)≤ker(ℓ).
2. `descended_detector_unique`: the factor on the actual image is unique.
3. `lost_support_obstructs_descent`: a supplied v with c(v)=0 and ℓ(v)≠0
   obstructs image descent.
4. `lost_support_obstructs_target_factorization`: the same witness obstructs
   a factor through all of W.

The proofs apply to modules over any ring, with arbitrary target module and
without finite-dimensional hypotheses. Existence on the image is constructed
through the quotient by ker(c) and the first isomorphism theorem. Thus this is
a reusable semantic kernel, not an arithmetic shadow of the E,F example.
Extension from the image to all W still requires the manuscript's field
hypothesis; it is not asserted by the general-ring kernel.

The first three theorems use only the standard Lean axioms `propext`,
`Classical.choice`, `Quot.sound`; the fourth uses `propext`, `Quot.sound`.
No external geometric axiom was introduced. The formal boundary is explicit:
the file does not formalize higher Chow localization, the quadric blowup,
Kummer/regulator specialization, the octic singular locus, or the production
of the supplied geometric maps. Main-campaign mathematical adjudication remains
responsible for those receiver-local bridges.

Verdict: no mathematical blocker found for the stated scoped packet; the one
native malformed-input handler issue is corrected and rechecked. The original
octic central Chow image and ambient exceptional-support construction remain
open obligations.

## Append-only followup: fourfold bidegrees

After the initial review was frozen, the main manuscript added the external
product with P². The updated manuscript SHA256 is
`dd750f56c06b592438e0222f49ffaee9fe65c40e34f0c4cffe0c5c375b34b7cf`;
the compatible exact-source packet SHA256 is
`19bb5fe051c5809c951e3b946bffc574f25ec1f9739eb8200ce4c1a7e957538f`.
The original review pins above still describe the originally reviewed version.

The new paragraph is correct within the same guards. The product cycle A×h
has codimension two and nonzero H⁴ class by Künneth; multiplication by the
Kummer class gives CH³ of the punctured fourfold in higher degree one. Its
central boundary is (L0−L0)×h=0. On the resolution it is E×h. Intersecting
E×h with the external product of an ample divisor on F2 and another hyperplane
on P² has positive degree, so the resolved boundary is nonzero in CH². Proper
pushforward kills the E factor. This supplies precisely (p,n,d)=(3,1,4),
without changing the example into the split octic or deciding the octic's
specific boundary. No new formal-geometric claim is added to the Lean kernel.
