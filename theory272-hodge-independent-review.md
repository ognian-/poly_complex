# Theory272 — independent attack on endpoint support and multiplicities

Advisory independent review of `theory272-hodge.md`, SHA-256
`07129d21cc9af49705dc42971501b5bc9a1688c9590321de1f05eba201c72222`.
Main alone admits the mathematics. `automatic_promotions = 0`.

Conclusion: the endpoint-only refinement, the displayed integral surface
models, and coefficient-one unsigned divisor calculation survive the attacks
below, conditional on the explicitly inherited finite-flat graph, semistable
model, same-cycle join, and global detector. The review supplied the generic
étaleness justification now included in section 6. No claim of a Chow basis,
independence of the 32 terms, or a full motivic cocycle follows.

## 1. A section-closure attack does not restore toric terms

The weighted quotient vertex has `U=q^4,V=q^4 v` and
`z=q a,w=q b,R=q c`. The ambient equation alone allows the quotient origin;
the separate first-plane equation on the actual join imposes
`(1+v)^2/4=a^8-c^8`. At the vertex `a=b=c=q=v=0`, the difference is `1/4`.
This is a regular equation obtained by dividing on the dense generic support
and then closing, not an assertion that the ambient hypersurface satisfies it.

The dangerous endpoint closure is covered by the first endpoint slope chart.
Its actual equation is `a0^2=zeta^8-rho^8`, and second weighted substitution
gives the same contradiction. It is independent of the unchanged slope `s`.
At the other endpoint use the corresponding second-plane equation. Thus both
ordered quotient sections are excluded on each **complete** strict line,
not only away from the endpoints. The closed support is disjoint from the
closed repair center. Blowup and subsequent toric repair restrict to an
isomorphism on its complement, so no boundary component is produced there.
The special zeros of `1+eta^8` have not been removed.

## 2. All endpoint boundary charts retain the correct deck action

After the first endpoint blowup, the genuine reciprocal-X relation is

    zeta^2 omega^2 = c0^2 rho^2 x0 beta.

This follows by cancelling the same factor `s^4` from the original relation;
the original parameter remains `R=s rho`. Near an incoming strict line,
`x0 beta` is a unit. At the second weighted exceptional divisor, weight
comparison `4` against `2` forces `rho_hom=0`. No coefficient involving
`1+s^8`, a special tangent direction, or `1+eta^8` is inverted. The deck
action changes only `rho` before weighted projectivization, so it fixes that
support pointwise. It also multiplies the original unit `R` by `i`, preserving
the divisor orders. Naturality of the normalization/divisor construction gives
`delta_* b=tau_* b`; every fixed-support term therefore has zero odd part.

On the first endpoint exceptional divisor, the complement of the R-direction
chart is precisely the weighted locus `rho_hom=0`. Its pointwise fixedness
gives the same cancellation. The second blowup's extra sectors were just
handled; the third repair has no joined support. This deals with a surface
lying in a first/second divisor intersection as well as one dominating a line.
Forgetting `s` in `R=s rho` would invalidate this argument; it is retained.

## 3. Independent reconstruction of the endpoint equations

At a first endpoint `x0^4=R^4 a-t/2`, hence

    1-x0^8 = R^4 (t a+R^4(1-a^2)).

Substitution into `Y'=iY/(R^4 X^4)` gives at `R=0` the relation
`(d^8-b^8)/h^8=-i a`, equivalently the asserted
`a h^8=i(d^8-b^8)`. The reciprocal-X relation gives
`q^2 h^2=c0^2 beta0 b d`. Thus the sign of `a` is fixed by the actual Y
relation, not chosen after squaring.

At a second endpoint `x3^4=t/2+R^4 b0`, so

    1-x3^8 = R^4 (-t b0+R^4(1-b0^2)).

Combining reciprocal X and Y now gives `b0 h^8=i(b^8-d^8)`. The reversed
numerator is necessary. With `u=b/d,v=h/d`, the two substitutions reduce to

    first:  v^8=(u^4-1)^2, q^8=-4u^4/v^8;
    second: v^8=(u^4+1)^2, q^8=+4u^4/v^8.

They imply `a^2=q^8-1` and `b0^2=q^8-1`, respectively. Exact polynomial
coefficient expansion with integer arithmetic independently checked both
identities; this check supports algebra only, not the geometry. The initially
attempted optional SymPy check did not run because SymPy was unavailable;
the successful check used only Python's standard library.

## 4. Missing d=0 or h=0 surfaces cannot occur

For the first endpoint, impose `d=0`. If `h!=0`, reciprocal X forces `q=0`,
the plane equation gives `b^8=h^8`, and reciprocal Y gives `a=-i`.
This locus has dimension one: a nonzero scale and finitely many ratios.
If `d=h=0`, the second plane equation forces `b=0`; only the curve
`a^2=q^8-1` remains. Alternatively, imposing `h=0` directly gives
`b^4=d^4` and `bd=0`, hence `b=d=0`, with the same curve.

For the second endpoint the identical argument uses `b^4=-d^4` when
`h=0`, and yields `b0=i` when `d=0,h!=0`. Again the loci have dimension
at most one. Every surface in the R-chart therefore meets `dh!=0` densely.
These are necessary equations of the full strict graph closure, so hidden
scheme structure cannot create an additional dimension-two **support** there.
Multiplicity still requires the separate valuation argument below.

## 5. Connected double covers and distinct embedded surfaces

Each plane quartic `u^4 +/- 1=epsilon v^4` is smooth in projective space in
characteristic zero. The rational function `u=b/d` has four simple zeros and
four simple poles; the zero and pole sets are disjoint. Thus `u` is not a
square in the quartic function field. Adjoining its square root gives one
connected degree-two curve, not two components. The eight odd valuations are
exactly its branch points, and Riemann–Hurwitz gives genus nine.

The independent joining scale makes each surface birational to that curve
times `P1`. The signs of reciprocal X give distinct embedded surfaces because
their nonzero right-hand sides are negatives on the common dense chart.
The first-plane involution permutes first-block endpoints and preserves
second-block endpoints, changing the X sign in either case; it does not
silently identify the signed surfaces. Abstract isomorphism of their covers
does not imply equality as cycles or classes in the central fibre.

## 6. Why the coefficient is one, not two or a bridge multiplicity

The relevant central source component is tail/main (or main/tail), with both
central component multiplicities one. Outside finitely many branch and node
points the degree-two tail map and degree-four main map are separable and
étale. Their finite-flat graph pullback is generically étale over the regular
quotient graph. Its normalized total surface is consequently regular at the
generic point of the central curve, and the inherited base parameter `R`
has order one. This is the source-model fact needed here; reduced equations
alone would not imply it.

The actual join is a projective-line bundle over that source, so the scale
`mu` is an independent local coordinate at its first-block section. In the
regular two-dimensional local normal slice `(R,mu)`, the exceptional valuation
of the blowup of `(R,mu)` has `ord(R)=ord(mu)=1`. On its R-chart,
`mu=R lambda`. Its exceptional surface maps to the claimed endpoint surface.
The displayed endpoint coordinates recover the tail point `(q,a)`, the main
point `[u:1:v]`, and `lambda`. Hence the function-field degree is one, not the
degree two of the projection forgetting the tail point. Proper pushforward
therefore assigns coefficient one to the unsigned surface.

Each connected cover and each `epsilon` has one such generic branch. Later
common refinements cannot change this generic divisorial valuation or add a
second degree to its pushforward. Source bridge/bridge terms have no further
dense surface receiver beyond the just-classified R-chart components; the
other sectors have fixed-support cancellation. The same reasoning applies
to the opposite endpoint type and the translated graph.

The odd projector contributes `1/2`, giving the 16 positive and 16 negative
surface terms of formula (8). Their equality is with the divisor boundary of
the same supplied graph-unit cycle. This is what allows the inherited global
residue/nearby detector to certify a nonzero **class of the whole sum**.

## 7. Authority boundaries and residuals

This review reconstructs the new local geometry and stresses the missing
sectors. It does not reprove the entire inherited semistable resolution,
finite-flat source family, generalized-normal-function admissibility, or
polarized nearby detector. Those dependencies are pinned below. The source
scope of the last detector was freshly rechecked in the companion corpus
review. No formal verification is claimed.

Still missing: all global rational-equivalence relations among endpoint and
other strata; an evaluated compatible intersection detector on individual
surfaces; a full same-cycle motivic total cocycle; and each of the three
standing Hodge hard outputs. Genus and term counts do not discharge those
obligations. The review recommends admission only at the scoped theorem
level just described, subject to main adjudication.
