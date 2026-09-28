# Theory315 blind orthogonal reopening: a coherent relative cap receiver

Advisory packet; no atlas/grammar promotion. Baseline
`6ad629b9e1cdc4e23a3ef273299922ff79f950f2`; `automatic_promotions=0`.
This packet was developed from in-house records before reading literature or
the campaign's proposed constructions. The role is historical reopening,
not a second independent benchmark sentinel. The inherited fifteen broad
obligations remain open.

## 1. Productive proposal and scope

The known bad simplex need not merely be rejected again. Its cap-commutation
defect has an **explicit integral chain homotopy supported at the corner**.
That homotopy gives a corrected total differential on a larger, concrete
relative simplicial-chain receiver. This is a positive changed-receiver
construction: retain the noncommuting caps and add their actual coherence,
rather than claiming arbitrary chains were properly admissible all along.

The precise scope is two normal-crossing coordinate directions, their four
zero/infinity strata, ordered simplicial chains over Z, transported closed
Thom 2-cochains, and any supplied relative subcomplex. This does not produce
Chow chains, a moving lemma, an integral cubical/simplicial Chow comparison,
or a higher-coherence construction for three or more coordinate directions.

Success means a formula whose correction is nonzero on an actual chain,
whose corrected differential squares to zero, and which descends to a
literal relative quotient while retaining the prior strict submodule.

## 2. An explicit binary cap homotopy

Let alpha,beta be closed integral simplicial 2-cochains. For a four-vertex
ordered simplex write

    H(0123) = alpha(013) beta(123) - alpha(023) beta(012).       (1)

Direct expansion, using d alpha=d beta=0, gives

    dH(01234) = alpha(012) beta(234)
                - beta(012) alpha(234)
              = (alpha cup beta - beta cup alpha)(01234).     (2)

This is the degree-(2,2) cup-one formula with the convention determined by
(1), reconstructed here. The displayed formula and its expansion, not a
source citation or a named operation, fix the sign.

Use the inherited front cap convention

    gamma cap [v0,...,vk]
      = gamma([v0,...,vr]) [vr,...,vk],   r=degree(gamma).

For a degree-r cochain its elementary boundary expansion is

    boundary(gamma cap c)
      = (-1)^r (gamma cap boundary(c) - dgamma cap c).

Thus h(c)=H cap c has degree -3 and satisfies the exact integral identity

    boundary h + h boundary
       = beta_cap alpha_cap - alpha_cap beta_cap.             (3)

No cycle, proper-intersection or boundary-admissibility assumption on c is
needed for this simplicial identity. It is not strict cap interchange.

### Literal corner support, not just a chain-homotopy class

Suppose the selected faces F_alpha,F_beta are terminal in each simplex,
and alpha(ijk) nonzero implies vk is in F_alpha, similarly for beta.
In the first term of (1), v3 belongs to both faces. In its second term,
v3 belongs to F_alpha and v2 belongs to F_beta; terminality puts v3 and
every later vertex in F_beta too. Hence h(c) lies literally in
`C_(k-3)(F_alpha intersection F_beta)`.

These hypotheses are exactly realized by the reverse-inclusion barycentric
order and transported Thom cochains of Theory314. Restrictions to an
already fixed face retain the same identity and support property.

## 3. A closed relative module with a corrected total differential

For the actual Theory314 ball B and any specified subcomplex R of B, let

    C_I = C_*(B intersection F_I; Z)
           / C_*(R intersection F_I; Z),

where I is a face address fixing zero, one or two coordinate poles. Keep
different addresses separate, including empty strata. The concrete proposed
relative boundary is `R=boundary B`, taken as its literal face subcomplex.

All caps and h preserve each relative subcomplex: every output is a suffix
of its input simplex. Thus they descend to the displayed quotients, without
requiring an unspecified relative contraction or selecting representatives.

Let p be the number of fixed coordinates and give a k-chain total degree
`k+p`. Let f be the inherited cubical alternating zero-minus-infinity cap
operator. Let h_tot act only from the unfixed component to the four corner
components, with `(epsilon_0,epsilon_infinity)=(+1,-1)` and component

    (h_tot)_(z=e,w=e') = epsilon_e epsilon_e' h_(e,e').

Then

    f^2 = boundary h_tot + h_tot boundary,
    D = (-1)^p boundary + f - h_tot,
    D^2 = 0.                                                 (4)

Proof: the ordinary-boundary/cap cross terms cancel because closed
degree-two caps commute with boundary while f raises p by one. Equation
(3) identifies the two-face square f^2. Since h_tot raises p by two, its
cross terms with the signed ordinary boundary are
`-(boundary h_tot + h_tot boundary)`, cancelling that square. Every
composition of f with h_tot, or h_tot with itself, would fix at least
three coordinates and is zero in this two-direction receiver. Each of the
three summands in D has total degree -1. The argument is integral and
passes to the relative quotient term by term.

This provides an honest chain complex on **all** chains of the supplied
finite triangulation and its face strata, not only the old small strict
submodule. The correction is a map assembled from existing chain tables,
not a free formal generator asserted to be native.

## 4. Actual hostile computation and strict-submodule compatibility

An exact in-memory probe used only the unchanged baseline modules
`theory313_geometry` and `theory314_geometry`. Over all 20,161 nonempty
simplices of B and all four pole pairs it checked (3) and literal corner
support in 80,644 instances. Twenty simplex/pole cases have nonzero h;
two have nonzero cap commutator. Therefore the correction is not vacuous.

For the already recorded hostile simplex put

    S = [(0,0),(0,1),(0,4),(1,4),(4,4)],
    s = [bar(S),bar(S[1:]),bar(S[2:]),bar(S[3:]),bar(S[4:])],
    v = ((4,4),).

With alpha the z-zero and beta the w-zero Thom cochains, the exact outputs
are

    beta_cap alpha_cap [s] = 0,
    alpha_cap beta_cap [s] = +[v],
    h[s] = 0,
    h boundary[s] = -[v].                                    (5)

Thus uncorrected totalization really has square `-[v]` here and (4)
cancels it. Since v is not on boundary B, this defect also survives the
specified relative quotient; declaring everything relative does not itself
remove the obstruction. The homotopy on the boundary is essential.

For the old whole oriented ball, hB=0 for geometric dimension reasons:
it would be a 1-chain in a zero-dimensional corner. Its two caps commute,
so (3) also gives h boundary B=0; the probe verifies both equalities.
The old submodule generated by B, its boundary, the literal cap disks,
their boundaries and corners therefore retains exactly its old differential.
The new receiver extends that mathematics rather than retrospectively
claiming the old service accepted arbitrary chains.

Probe history retained: the first tentative formula used the negative of
(1), and an exact random integral coboundary check returned `dH=1` against
the required cup commutator `-1` on its first input. Reversing the formula
gave (1); the full native 80,644-instance reconstruction then passed. No
numerical tolerance or source authority was used to settle the sign.

## 5. Why this reopens the historical object/law issue

The Work2 relift-stack record distinguishes actual native fillers from free
cones; merely raising a cell rank cannot manufacture a missing incidence.
Here the higher correction is actually produced by existing ordered
cochains, with every coefficient specified by (1). The old rank-law lesson
also persists: rank or object dimension does not force strict interchange.
The stronger law is a **coherent law with a native supplied witness**, not
the false claim that two operations on all chains are equal.

This offers a clean separator under receiver change:

- Forget h while retaining all chains: D^2 fails on (5).
- Retain h and its support/boundary data: an integral relative complex is
  produced by (4).
- Restrict to the old strict generated submodule: h vanishes, recovering
  the prior answer without changing its authority.

It does not equate the fourteen historical addressed UX obstructions with
this cap commutator, nor does it attach new historical UX cells. It gives a
concrete test for when a change of receiver can preserve law data by carrying
coherence instead of discarding the defect.

## 6. Guards, falsifiers, residuals and provenance

Guards: integral coefficients; ordered normalized simplicial chains; closed
degree-two cochains; specified terminal face support; literal retained face
addresses; the front-cap convention above; two coordinate directions only;
an actual relative subcomplex preserved by suffix maps. No arbitrary
semialgebraic-to-algebraic cast, filtration transfer, or Chow return.

Falsifiers: a single nonzero coefficient in (2), (3), or (4); a nonzero
homotopy tail outside its corner; a relative-subcomplex input with output
outside that relative subcomplex; loss of (5); or a nonzero correction on
the inherited strict generated submodule. Removing closedness or terminal
support gives a distinct receiver requiring new data, not silent acceptance.

Residuals: package the all-chain receiver with exact schema guards and
reproducible receipts; compare actual relative homology with and without
the coherent correction; construct functorial subdivision comparison;
determine the additional triple-coherence needed beyond two directions;
and separately supply a genuinely algebraic-chain comparison. None is
claimed solved by this blind packet.

Provenance: `AGENTS.md`, Theory314 synthesis/successor, Theory314 geometry
and Hom proofs, Theory312 geometric Work2 and rank-law records,
`theory157-object-per-dimension.md`,
`theory217-object-per-dimension-trace.md`,
`theory180-virtual-rank-law.md`, `theory184-window-rank-law.md`,
`theory194-rank-two-heisenberg-law.md`,
`work2-relative-unit-prism-boundaries.md`, and
`work2-derived-relift-stack-theorem.md`. No external source, corpus mirror,
or new formal proof was consumed. The current AtlasSearchCurrent-v1 receiver
is Theory314; this packet does not alter it.

Baseline SHA-256 pins:

- `atlas-deltas/theory314/atlas/manifest.json`:
  `2eee10aeb66ca15417b775979b6d91b1a4c53f5e751f42525f07928bc4596567`.
- `atlas-deltas/theory314/grammar-manifest.json`:
  `ccfc662c4208b34a4bb1f094464f6bba0b12436276ce09bcec3738e36f02e080`.
- `theory314-geometry.md`:
  `a0f7e0dadfd1d6fcd11338590af324c3db01de4f3c5592621d5adc60db656f5f`.
- `apoly/theory314_geometry.py`:
  `250c049f1733439d227dbda7cfec9ba00a8a7a93af0a00e30ce90862869836a6`.
- `theory312-rank-laws.md`:
  `8abcf0400aff32f14f9250fb74981b7190784b6c7f2100e6dbebbbb0030574f9`.

Authority: advisory explicit derivation plus exact native finite probe. Main
adjudication and durable implementation remain required before publication.
