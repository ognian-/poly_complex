# Native Tetrahedral Coherence Atlas

## Purpose

This atlas is the operational map for Works 257–270.  It locates the common
graded spine, the two native object-per-dimension carriers, the proof/history
lifts, the EML obstruction, coefficient and homology boundaries, virtual
realization, geometry, scheduling, and typed extraction.

## The common tetrahedral spine

```text
degree 0: presentations p0,p1,p2,p3
    │
degree 1: six corrections Qij
    │     delta(Q)=dQ+Qd
    │
degree 2: four route comparisons Hijk
    │     delta(H)=dH-Hd
    │
degree 3: one tertiary coherence K0123
          delta(K)=dK+Kd
          boundary = H123-H023+H013-H012
```

The degree is common.  The source meaning is typed.

## Object-per-dimension atlas

| degree | cellular carrier | Taylor/factor carrier | computational duty |
|---:|---|---|---|
| 0 | presentation vertex `pi` | prime generator `xi` | local object / factor |
| 1 | edge `qij` | weighted pair cell `eij` | correction / first relation |
| 2 | face `fijk` | weighted triple cell `eijk` | comparison / syzygy |
| 3 | volume `t0123` | weighted quadruple cell `e0123` | coherence among comparisons / higher syzygy |

Cellular boundary uses signs alone.  Taylor boundary removes a factor with
coefficient `(-1)^k*x_i`.  Specializing every `xi=1` maps Taylor incidence to
cellular incidence but loses factor information.

## Orientation and sign atlas

```text
dt = -f012 + f013 - f023 + f123
Hijk = -fijk
K = -t
dK = H123 - H023 + H013 - H012
```

| attack | residual | result |
|---|---|---|
| correct `K=-t` | `(0,0,0,0)` | admitted |
| reverse only `K` | `(2,-2,2,-2)` | rejected |
| remove volume | primitive shell in `H2` | obstruction retained |
| reverse unsigned geometry only | metrics unchanged | orientation still required |

## Quadruple-overlap atlas

| datum | count | role |
|---|---:|---|
| charts | 4 | local presentations |
| pair regions | 6 | correction restrictions |
| triple regions | 4 | admitted face coherences |
| fourfold core | 1 | admitted tertiary coherence |

A complete shell without the fourfold core is not a filled quadruple panel.

## Obstruction atlas

Let `s=(-1,1,-1,1)` be the primitive face shell and attach one volume by
`d3(t)=m*s`.

| `m` | `H2` | meaning |
|---:|---|---|
| 0 | `Z` | volume absent |
| 1 | `0` | primitive filler |
| -1 | `0` | reversed attachment with matching convention |
| 2 | `Z/2` | primitive shell remains obstructed |
| 3 | `Z/3` | ternary torsion obstruction |
| 5 | `Z/5` | bounded nontrivial check |

For the doubled attachment:

```text
mod 2: (rank H2, rank H3) = (1,1)
mod 3: (rank H2, rank H3) = (0,0)
```

This is a bounded characteristic-sensitive result, not a general derived
base-change theorem.

## Coefficient atlas

| map | equations preserved | obstruction reflected | reason |
|---|---:|---:|---|
| split injection | yes | yes in tested free sector | retraction |
| projection `(a,b)->a` | yes | no | kills `(0,1)` shell class |
| scalar map `[2]` | yes | conditional | injective over the tested free module |
| arbitrary rectangle | yes | not generally | functoriality is weaker than faithfulness |

## Carrier comparison atlas

| carrier | nonzero native `K` | independent carrier | admission/obstruction |
|---|---:|---:|---|
| oriented cellular | yes | yes | supplied oriented/Stokes volume |
| Taylor/factor | yes | yes | weighted coordinate-prime volume |
| Taylor-backed ETP | yes, bounded | no: typed adapter | declaration, trace, weights, exact children |
| ordinary EML branch | no | yes | strict cocycle; winding obstructs lift |
| HDAG joint history | yes, supplied | yes | one source three-event restricts to all faces |

Shared boundary shape does not imply shared semantic origin.

## Taylor/factor atlas

```text
Z[x0,x1,x2,x3]
    4 prime cells
      -> 6 weighted pair cells
        -> 4 weighted face syzygies
          -> 1 weighted volume syzygy
```

The top boundary is

```text
-x3*f012 + x2*f013 - x1*f023 + x0*f123.
```

| probe | outcome |
|---|---|
| consecutive weighted boundaries | zero |
| unweighted cellular shell over polynomial ring | nonzero residual |
| specialize `xi=1` | cellular matrices recovered |
| witness `x0-x1` | nonzero before, zero after |

## ETP atlas

```text
Taylor weighted faces
    -> signature adapter retaining labels/orientation/weights
       -> four declared rewrite:3 children
          -> one declared rewrite:4 proof cell
```

Admission requires all of:

- literal factor trace;
- explicit `rewrite:4` declaration;
- exact child identifiers and digests;
- weighted oriented boundary;
- zero polynomial residual.

Endpoint equality, an unweighted shell, a missing declaration, or a corrupted
child is rejected.  The result extends one bounded sector; the old ETP
inventory and its missing generic constructor remain unchanged.

## EML branch atlas

```text
local logarithm potentials
    -> integer deck transitions
       -> zero face coboundary
          -> zero volume coboundary
```

| branch datum | face status | volume status |
|---|---|---|
| honest local potentials | strict zero | strict zero |
| winding-one edge attack | nonzero closed face defect | zero next coboundary |
| injected arbitrary face datum | may fail closedness | no ordinary filler |
| old rank skip | auxiliary algebraic filler | not native branch geometry |

Reopening paths:

1. explicit path-homotopy 2-cells;
2. a gerbe or 2-local system;
3. an auxiliary rank-skipped analytic realization kept explicitly auxiliary.

## Fold/HDAG history atlas

```text
four occurrence-rich presentations
    -> six pair histories
       -> four joint triangle histories
          -> one supplied joint-history three-event
             -> forget to cellular tetrahedron
```

| datum | preserved by forgetting | reflected by formal target |
|---|---:|---:|
| oriented boundary | yes | yes |
| `Q/H/K` equations | yes | yes |
| occurrence traces | no | no |
| history identifiers | no | no |
| fact that source event occurred | only as supplied provenance | no |

## Lazy-family atlas

At `N=10^12`, four schemas denote:

```text
4N presentation vertices
6N correction edges
4N H faces
1N K volumes
15N = 15,000,000,000,000 virtual cells.
```

No ambient index is iterated.  Restriction, intersection, and compatible
union act on interval endpoints.  Orientation, coefficients, admission, and
`Q/H/K` provenance must agree on overlaps; conflicts require an explicit
adapter.

## Dynamic geometry atlas

For the unit regular tetrahedron:

```text
edge length squared        1
face area squared          3/16
volume squared             1/72
internal dihedral cosine   1/3
total boundary curvature   4*pi
dual face graph            K4
```

| stage | cells `(V,E,F,T)` | `H1` | `H2` | event |
|---|---:|---:|---:|---|
| correction tree | `(4,3,0,0)` | 0 | 0 | pasted routes |
| complete skeleton | `(4,6,0,0)` | 3 | 0 | shortcuts/cycles |
| shell | `(4,6,4,0)` | 0 | 1 | faces kill `H1`, create shell class |
| fill | `(4,6,4,1)` | 0 | 0 | volume kills `H2` |
| elementary collapse | `(4,6,3,0)` | 0 | 0 | support changes, contractibility retained |

Shell and fill have identical entire boundary geometry.  Metrics reveal
events and optimization costs but do not classify `K` or semantic admission.

## Schedule and rewrite-coherence atlas

For a symbolic `10^6 x 10^6` family:

| transformation | legal | reason |
|---|---:|---|
| spatial interchange `(i,j)->(j,i)` | yes | preserves local phase dependences |
| reverse `presentation,Q,H,K` | no | violates dependence order |
| integer shell reassociation | yes | exact coefficient vector retained |
| floating reassociation | not admitted | no error certificate supplied |

Schedule interchange, coefficient projection, and finite restriction commute
in the bounded family.  One cube stores their independence:

```text
(vertices,edges,faces,volumes) = (8,12,6,1)
six application orders -> one semantic endpoint.
```

The cube does not claim that traces are identical or that this representation
beats equality saturation.

## Typed-extraction atlas

| candidate | endpoint | `H` | formal `K` | admitted `K` | geometry |
|---|---:|---:|---:|---:|---:|
| collapsed endpoint | yes | no | no | no | no |
| direct `Q` | yes | no | no | no | no |
| `H` shell | yes | yes | no | no | partial |
| formal `K` | yes | yes | yes | no | yes |
| admitted `K` | yes | yes | yes | yes | yes |

Compact endpoint extraction chooses the collapsed macro.  An admitted-`K`
query has exactly one eligible candidate.  Typing filters before cost.

## Tournament atlas

| formulation | score | veto | disposition |
|---|---:|---|---|
| bounded native tetrahedral coherence | `42/42` | none | promoted |
| all carriers have native nonzero `K` | `32/42` | ordinary EML strictness | refuted |
| universal coefficient reflection | `38/42` | killed shell class | refuted |
| boundary metric classifies `K` | `34/42` | boundary-isometric shell/fill | refuted |
| generic ETP `rewrite:4` completeness | `12/42` | only one bounded constructor | refuted |
| ordinary EML has native `K` | `19/42` | zero strict defects | refuted |
| specialization identifies factor/cellular | `29/42` | killed polynomial witness | refuted |

## Forgetful-map atlas

```text
Taylor factor --xi=1--> cellular incidence
ETP proof -----forget--> weighted factor boundary
HDAG history --forget--> cellular Q/H/K
EML branches --forget--> analytic value/domain fragment
typed carrier -extract-> endpoint / Q / H / K observation
```

Each arrow preserves something useful.  Each has an explicit nonreflection or
admission boundary.  The pattern of preserved and forgotten data is currently
the most concrete candidate for unifying the lineages.

## Global-theory atlas

```text
typed semantic object on each cell
    + oriented boundary/restriction
    + graded Q/H/K correction tower
    + provenance and admission
    + homology/monodromy obstruction
    + symbolic indexed family
    + metric/schedule decoration
    + query-typed extraction
```

This substrate can host polynomial state sums, factor syzygies, ETP proofs,
EML branches, fold fibers, HDAG histories, topology, and hardware realization
without identifying them.

## Reopening atlas

| frozen boundary | evidence that could reopen it |
|---|---|
| automatic volume | admitted filler or proven vanishing with semantic witness |
| generic ETP higher completeness | general constructor plus completeness argument |
| ordinary EML nonzero higher cell | path 2-cells, gerbe, or 2-local system |
| arbitrary coefficient reflection | faithful/injective/derived hypothesis |
| factor/cellular identification | faithful comparison retaining weights |
| formal cell implies history | reflective history functor or source event |
| metric classification | typed interior invariant proving reflection |
| arbitrary phase scheduling | dependence-preserving legality proof |
| canonical cost | declared universal objective, if one exists |
| fixed operation-per-dimension | comparison/universality theorem |

## Creative frontier

- totalization, nerve, and spectral-sequence readings of the `Q/H/K` tower;
- enriched EML branch 2-cells rather than another formal rank skip;
- non-coordinate monomial ideals and minimal-resolution geometry;
- real HDAG history data and higher operations;
- measured cubical-coherence versus e-graph compression;
- approximate/error witnesses as typed higher cells;
- discrete forms, curvature, and Stokes objectives;
- a universal comparison object organized by its forgetful functors.

> **Freeze evidence, not ontology.**
