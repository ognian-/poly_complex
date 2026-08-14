# Work 55 — exact secondary/fiber polytopes and flip persistence

Status: implementation and independent adversarial review complete
(2026-08-14).

This stage implements the exact finite polyhedral and persistence cut requested
by `audit-3.md`.  It concerns the selected labelled convex hexagon and its
complete 14-vertex/21-edge flip graph.  It is not a theorem about arbitrary
point configurations, label systems, extension complexity, or persistence
modules.

Artifacts:

- `apoly/polytope_invariants.py` — reusable exact Sage routines;
- `apoly/secondary.py` — one corrected shared-endpoint case in the public
  `chords_cross` predicate;
- `experiments/exp70_secondary_persistence.py` — deterministic fail-fast
  assertion suite;
- this work record.

The module is intentionally not imported by `apoly.__init__`: it requires
SageMath, whereas the ordinary package surface remains SymPy-only.

## 1. Fixed rational realization and GKZ secondary polytope

The primary point realization is fixed before any hull computation:

```text
p0=(0,0), p1=(2,0), p2=(3,1),
p3=(2,3), p4=(0,3), p5=(-1,1).
```

All coordinates lie in `QQ`.  The realization validator checks both that the
six consecutive oriented turns have one strict sign and that every other
vertex lies strictly on the corresponding side of every oriented boundary
edge.  The second, global condition rules out self-crossing vertex orders that
pass the local-turn test.  Triangle volume means twice Euclidean area.  For a
triangulation `T`, the GKZ vector is

```text
g(T)_i = sum_{sigma in T, i in sigma} normalized_area(sigma).
```

The 14 exact vectors are distinct.  Their convex hull `P_GKZ` has

```text
dimension 3,
f-vector (1,14,21,9,1),
six pentagonal facets and three square facets.
```

Its 21 polyhedral edges are literally the 21 bistellar flips returned by the
existing full flip graph.  An independent enumeration chose every set of
three pairwise noncrossing diagonals among the nine hexagon diagonals; it
recovered exactly the same 14 vertices and 21 single-diagonal exchanges.

### Exact affine hull

For rows `(c,n0,...,n5)`, the convention is
`c + sum_i ni z_i = 0`.  A primitive equation basis is

```text
( 78,  0, 0,-1,-3,-3,-1)
(132, -2, 0, 0,-3,-5,-4)
(180,  0, 2, 0,-7,-9,-4).
```

### Exact facets

For the same row convention, inequalities mean
`c + sum_i ni z_i >= 0`.  The complete primitive H-description, with active
triangulation indices, is:

| facet row | active vertices |
|---|---|
| `(-184,0,0,0,7,9,4)` | `5,6,8,11,13` |
| `(-69,0,0,0,0,6,5)` | `7,8,12,13` |
| `(-16,0,0,0,1,1,0)` | `0,1,5,6` |
| `(-4,0,0,0,0,1,0)` | `0,2,5,7,8` |
| `(-4,0,0,0,1,0,0)` | `1,3,6,9,11` |
| `(-3,0,0,0,0,0,1)` | `9,10,11,12,13` |
| `(75,0,0,0,-3,-3,-1)` | `2,4,7,10,12` |
| `(128,0,0,0,-3,-5,-4)` | `0,1,2,3,4` |
| `(321,0,0,0,-9,-15,-5)` | `3,4,9,10` |

These are inward facet rows; their negatives are the corresponding outward
normal rays.  The relevant vertex normal cones are recorded without a sign
ambiguity by listing active inward rows:

```text
T0: (-16,0,0,0,1,1,0), (-4,0,0,0,0,1,0),
    (128,0,0,0,-3,-5,-4)

T9: (-4,0,0,0,1,0,0), (-3,0,0,0,0,0,1),
    (321,0,0,0,-9,-15,-5).
```

A second preregistered rational realization

```text
(0,0),(3,0),(5,1),(4,4),(1,5),(-1,2)
```

has the same dimension, f-vector, and complete flip one-skeleton.  Swapping
the two ambient coordinates preserves every normalized-area GKZ vector;
cyclically relabelling boundary vertices cyclically permutes GKZ coordinates.

## 2. Signature hull and common-signature slice are different objects

For labels `[1,a,b,1,1,1]`, write a triangulation potential in the ordered
basis `(1,a,b,ab)`.  The 14 coefficient vectors are

```text
(1,1,1,1), (0,1,2,1), (1,2,0,1), (0,2,1,1),
(0,3,0,1), (1,0,2,1), (0,0,3,1), (2,1,0,1),
(2,0,1,1), (1,1,1,1), (1,2,0,1), (1,0,2,1),
(2,1,0,1), (2,0,1,1).
```

There are nine distinct signatures.  Their image hull `Q_sig` is not the GKZ
polytope.  It is two-dimensional, with f-vector `(1,4,4,1)` and vertices

```text
(0,0,3,1), (0,3,0,1), (2,0,1,1), (2,1,0,1).
```

It lies in

```text
c_ab = 1,
c_0 + c_a + c_b = 3,
```

and its four primitive inequalities are

```text
3-c0-ca >= 0,  ca >= 0,  c0 >= 0,  2-c0 >= 0.
```

The nonnegative triangle-incidence slice over target `(1,1,1,1)` is a third
object.  The 20 candidate triangles split into signature classes of sizes
`4,6,6,4`; setting the sum in each class equal to one gives

```text
F_sig = Delta_3 x Delta_5 x Delta_5 x Delta_3,
dimension 16,
576 vertices,
20 facets.
```

Exactly two of its 576 zero-one vertices are polygon triangulations, `T0` and
`T9`.  Their geometric hull is a segment.  Thus the 16-dimensional algebraic
signature fiber, its two-point geometric subset, the two-dimensional signature
image, and the three-dimensional GKZ secondary polytope are never identified.

## 3. One precisely named Billera--Sturmfels fiber polytope

Fix the generic rational projection

```text
h(z0,...,z5) = z0 + 2 z1 + 4 z2 + 8 z3 + 16 z4 + 32 z5.
```

On `P_GKZ`, its image is exactly `[402,798]`, with source `T13` and target
`T0`.  For an increasing edge path `gamma`, Work 55 fixes the normalized
Minkowski-integral convention

```text
m_gamma = 1/(798-402)
          sum_[u,v] in gamma (h(v)-h(u)) (g(u)+g(v))/2.
```

The convex hull of these edge-section integrals is the normalized
Billera--Sturmfels monotone-path fiber polytope for
`h : P_GKZ -> [402,798]`.  Exhaustive DAG recursion finds exactly nine paths:

```text
13-8-5-0                 13-8-7-2-0
13-11-6-1-0              13-11-6-5-0
13-11-9-3-1-0            13-12-7-2-0
13-12-10-4-2-0           13-12-10-4-3-1-0
13-12-10-9-3-1-0.
```

All nine normalized integrals lie over the midpoint `h=600`, all nine are
exposed vertices, and their hull is a two-dimensional nonagon.  Projection
to its first two GKZ coordinates is an affine isomorphism.  In coordinates
`(z0,z1)`, its nine primitive inequalities are

```text
-161+33z0 >= 0
-15379+1947z0+462z1 >= 0
-1597+165z0+66z1 >= 0
1849-121z0-88z1 >= 0
10223-847z0-352z1 >= 0
-590+57z0+27z1 >= 0
-130+11z0+11z1 >= 0
-76+33z1 >= 0
614-51z0-21z1 >= 0.
```

Multiplying `h` by a positive rational and reversing its sign reproduce the
same normalized integral hull (the latter reverses every path).  Removing one
integral removes one exposed nonagon vertex.

## 4. Extension-complexity boundary

The displayed H-descriptions give finite upper bounds, while a bounded
extension of a `d`-polytope needs at least `d+1` facets:

```text
4  <= xc(P_GKZ) <= 9,
3  <= xc(Q_sig) <= 4,
17 <= xc(F_sig) <= 20,
3  <= xc(Sigma_h(P_GKZ)) <= 9.
```

Only these explicit brackets are claimed.  The minimum extension complexity
of the secondary polytope, signature slice, or nonagon is not computed and
remains open.  In particular, the displayed facet count is not relabelled as
an extension-complexity theorem.

## 5. Complete parameter equality arrangement

All nine distinct potentials have `ab` coefficient one.  Pairwise differences
therefore really are linear in the declared coordinate ring `QQ[a,b]`; no
bilinear term is discarded.  After primitive normalization the complete set
of distinct equality loci is

```text
a-b=0
1-3a+2b=0
1-2a+b=0
1-a=0
1-b=0
1+a-2b=0
1+2a-3b=0
2-3a+b=0
2-a-b=0
2+a-3b=0.
```

All ten lines pass through `(1,1)`.  Their exact characteristic polynomial is

```text
x^2 - 10x + 9,
```

so the arrangement has 20 open, all-unbounded chambers.  The declared point
`(a,b)=(2,5)` lies on no wall and has sign vector

```text
(-,+,+,-,-,-,-,+,-,-)
```

in the displayed wall order.  This arrangement controls the raw-potential
ordering.  Work 55 does not claim a chamber classification of the additional
absolute-value equality loci used by the derived debt filtration below.

## 6. Exact lower-star persistence and merge quotients

All tied vertices and induced edges enter a filtration in one exact batch.
Components born and killed inside a single batch are ephemeral and are not
reported as bars.  This fixes tie behavior before the calculation.

### Raw specialized potential

At `(a,b)=(2,5)`, the 14 values are

```text
(18,22,15,19,16,21,25,14,17,18,15,21,14,17).
```

Every nonempty sublevel graph is connected.  Thus

```text
H0 barcode: [14,infinity),
merge quotient: one branch, no merge vertex.
```

The earliest tied vertices `T7,T12` are already joined by an edge, so this is
not a tie-breaking artifact.

### Centered absolute scalar debt

Centering at `Phi(T0)=Phi(T9)=18` and taking exact absolute values gives

```text
(0,4,3,1,2,3,7,4,1,0,3,3,4,1).
```

Its full barcode and compressed lower-star merge tree are

```text
[0,infinity), [0,3), [1,3),
three branches with one simultaneous merge at height 3.
```

The first exact `T0--T9` connection occurs at height three; one shortest
sublevel path is

```text
T0 -> T2 -> T4 -> T3 -> T9.
```

This scalar-specialized absolute debt is a declared derived filtration.  It
is not the coefficient norm used in Work 40.

### Work-40 coefficient debt

The coefficientwise `l1` distance from the common signature of `T0,T9` is

```text
(0,2,2,2,4,2,4,2,2,0,2,2,2,2).
```

Its barcode is

```text
[0,infinity), [0,2),
```

and its two branches merge at height two.  The Work-40 balanced path
`T0->T1->T3->T9` realizes this threshold.  Hence the finite bar death is
exactly the previously proved minimax semantic-debt barrier, not merely a
visually similar number.

At the wall point `(2,3)`, simultaneous batching gives two copies of `[0,1)`
and one `[0,infinity)` bar for centered absolute debt.  At the total tie
`(1,1)`, all potentials equal four and the raw filtration has only
`[4,infinity)`.  Negative labels `(-2,3)` give the separately checked barcode
`[0,infinity),[0,3),[2,5)`.  No positivity assumption is hidden.

Finally, at `a=1+10^-30,b=5`, exact arithmetic sees nine potential levels,
whereas binary floating point sees only four.  This is a permanent negative
control: numerical hull/order evidence is never promoted to an exact claim.

The implemented quotient is specifically the lower-star merge quotient
(components of sublevel sets).  It is not called the full level-set Reeb graph
of an arbitrary graph-valued function.

## 7. Facets, persistence events, and Work-53 syzygies

The six pentagonal and three square GKZ facets have boundary supports exactly
equal to the nine occurrence cycles from Work 53.  Their integral boundary
matrix has rank eight and the primitive relation

```text
(-1,-1,1,-1,1,1,1,1,1).
```

Thus the familiar equality

```text
cycle rank of the flip graph = 21 - 14 + 1 = 8
```

is realized by the secondary-polytope facet boundaries, with one relation
among the nine displayed faces.

The persistence events do not become algebraic minimal syzygies merely
because cycles appear at the same threshold.  Exact integral comparison gives

| filtration level | graph-cycle rank | distinct-defect syzygy rank | minimal `<a-1,b-1>` rank |
|---|---:|---:|---:|
| centered scalar debt, merge `3` | 2 | 1 | 0 |
| coefficient debt, merge `2` | 4 | 2 | 0 |
| complete graph | 8 | 3 | 0 |

Every embedding into the Work-53 fundamental-cycle coordinates is integral.
The zero final column is the exact telescoping statement: graph cycles map to
constant redundancy directions and not to the essential Koszul generator.
No higher cell or polygraphic filler is inferred from a polytope facet.

## 8. Controls and the shared predicate correction

The independent diagonal census exposed a pre-existing public edge case in
`apoly.secondary.chords_cross`: its strict interleaving formula treated some
nested chords sharing one endpoint as interior crossings.  Flip detection had
only supplied disjoint exchanged diagonals, so previous flip counts were
unchanged.  The predicate now returns `False` whenever the chords share an
endpoint, as its documented geometric meaning requires.  Work 10's full
secondary regression is rerun below.

Additional controls cover:

- the second rational realization;
- ambient-coordinate swap and cyclic vertex permutation;
- positive rescaling and reversal of the interval projection;
- deletion of one exposed fiber-polytope vertex;
- wall ties, the total tie, and negative labels;
- exact-versus-float disagreement near a wall;
- Boolean, Python-float, Sage-inexact-real, and NumPy-floating coordinates;
- collinear/nonconvex points and a self-crossing order whose six local turns
  nevertheless have one sign;
- nonlinear equality loci, nongeneric projections, malformed graph endpoints,
  duplicate edges, and incomplete triangulations.

## 9. Reproduction

Environment A with SageMath:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPYCACHEPREFIX=/tmp/apoly-work55-pycache
sage -python -m py_compile \
  apoly/polytope_invariants.py \
  experiments/exp70_secondary_persistence.py
sage -python experiments/exp70_secondary_persistence.py
python experiments/exp25_secondary.py
sage -python experiments/exp68_defect_resolution.py
sage -python experiments/exp69_geometric_lifts.py
git diff --check -- \
  apoly/polytope_invariants.py apoly/secondary.py \
  experiments/exp70_secondary_persistence.py work-55.md
```

Reviewed implementation result:

```text
56 Work-55 assertions pass (including exact facet-edge support assertions).
14 GKZ vertices / 21 edges / 9 facets.
9 signature points with a four-vertex hull.
576 algebraic target-slice vertices / 2 geometric vertices.
9 monotone paths and a nine-vertex interval fiber polytope.
10 potential walls / 20 open chambers.
barcodes [14,infinity), [0,infinity)+[0,3)+[1,3),
         and [0,infinity)+[0,2) in the three declared filtrations.
Work-10 `exp25_secondary.py` passes after the shared-endpoint predicate fix.
Work-53 `exp68_defect_resolution.py` remains 63/63.
Work-54 `exp69_geometric_lifts.py` remains 58/58.
```

The independent review gate is closed in Section 12.  Its disposition is to
approve the scoped ledger change below.

## 10. Proposed ledger disposition

After independent review, approve changing
`polytope.hexagon-persistence` from `open/planned` to `computed/computed` with
exactly the following record:

```json
{
  "id": "polytope.hexagon-persistence",
  "status": "computed",
  "object": "exact GKZ secondary polytope, signature image and target slice, normalized interval fiber polytope, and lower-star merge invariants of the selected labelled hexagon",
  "hypotheses": [
    "the fixed rational convex realization ((0,0),(2,0),(3,1),(2,3),(0,3),(-1,1)) with normalized triangle areas",
    "labels [1,a,b,1,1,1] and all 14 polygon triangulations with their 21 flips",
    "the signature target (1,1,1,1), projection h(z)=sum_i 2^i z_i, and normalized edge-section integral convention",
    "raw and centered rational specialization (a,b)=(2,5), plus the separately declared coefficient-l1 debt filtration",
    "exact batched lower-star ties over QQ"
  ],
  "quantifiers": "all 14 triangulations, 21 flips, nine distinct signatures, 576 vertices of the selected nonnegative target slice, nine monotone source-sink paths, ten potential-equality walls, and every sublevel of the three declared finite filtrations",
  "scope": "computes exact dimensions, facets, active normal rows, the named normalized Billera-Sturmfels interval fiber polytope, H0 barcodes, merge quotients, and Work-53 syzygy comparisons; minimum extension complexity, other realizations/labels/projections, absolute-debt chamber classification, arbitrary Reeb graphs, and higher fillers remain open",
  "evidence": [
    "apoly/polytope_invariants.py",
    "apoly/secondary.py",
    "experiments/exp70_secondary_persistence.py",
    "work-55.md"
  ],
  "permitted_wording": "the selected labelled hexagon has the computed exact GKZ, signature-slice, normalized interval-fiber-polytope, and declared lower-star persistence invariants",
  "forbidden_wording": "a graph potential alone is a fiber polytope, the displayed facets are minimum-size extensions, the result classifies arbitrary labels or realizations, or a scalar cycle supplies a higher coherence cell"
}
```

The artifact index should contain exactly those four evidence paths.  Coverage
should mark the Work-55 stage `computed` only at the selected exact scope.

## 11. Exact nonclaims

Work 55 does not prove:

- a formula for secondary or fiber polytopes of arbitrary configurations;
- minimal extension complexity for any object whose lower and upper bounds
  above differ;
- a chamber classification for centered absolute debt, persistence for every
  label specialization, or stability bounds beyond the finite exact panel;
- that the signature hull or signature slice is the GKZ secondary polytope;
- that the 574 algebraic non-geometric fiber points acquire geometric lifts;
- that a graph merge quotient is the full level-set Reeb graph;
- that a facet boundary, defect syzygy, or persistent cycle is a natural
  rewrite 3-cell;
- any unrestricted geometric generation or higher-coherence theorem.

## 12. Independent adversarial review

Completed by a reviewer who did not implement the original Work-55 module.
The review re-read the Work-55 cut of `audit-3.md`, did not import
`apoly.polytope_invariants` in its alternate reconstruction, and did not edit
the shared ledger or coverage files.

1. **GKZ hull, facets, and flips — accepted.**  The reviewer selected all
   three-element subsets of the nine hexagon diagonals, retained exactly the
   14 pairwise-noncrossing sets, reconstructed their four triangle faces as
   cliques of the boundary-plus-diagonal graph, and computed normalized areas
   from raw rational determinants.  A direct Sage hull reproduced all 14 GKZ
   vectors, affine dimension three, f-vector `(1,14,21,9,1)`, the displayed
   three affine equations, all nine primitive facet rows and active supports,
   and the 21 single-diagonal exchanges.  Raw determinant reconstructions for
   the second realization, ambient-coordinate swap, and cyclic relabelling
   reproduced the stated controls.
2. **Signature objects and walls — accepted.**  Direct membership bits for
   vertices `1,2`, rather than the reusable signature routines, reproduced
   the 14 ordered signatures, nine distinct points, the four-vertex
   two-dimensional hull, and the `4,6,6,4` triangle classes.  A separate
   20-variable H-representation gave the product slice dimension `16`, all
   `576` vertices, and `20` facets.  Pairwise polynomial subtraction retained
   precisely the ten displayed linear walls; the exact arrangement again had
   characteristic polynomial `x^2-10x+9`, 20 regions, and no bounded region.
3. **Normalized interval fiber polytope — accepted.**  Orienting the
   independently reconstructed flip edges by the raw height vector gave the
   unique source `T13`, unique sink `T0`, and exactly the nine displayed paths.
   Direct rational trapezoidal integration reproduced midpoint height `600`.
   Both the six-coordinate hull and the literal first-two-coordinate image
   were two-dimensional nonagons, and the latter had exactly the nine listed
   primitive inequalities.  Thus neither path completeness nor the displayed
   coordinate projection is inferred from the production helper.
4. **Persistence and Work-53 comparison — accepted.**  A separately written
   batched component genealogy reproduced the raw, centered-absolute,
   coefficient-`l1`, wall-tie, total-tie, and negative-label barcodes and merge
   events.  Direct kernels of the three sublevel incidence matrices gave image
   ranks `2->1->0`, `4->2->0`, and `8->3->0`; every coordinate lift was
   integral.  The Work-53 chain-map squares replayed exactly, and the nine
   face-boundary edge supports—not merely their vertex sets—equal the nine GKZ
   facet boundaries.
5. **Malformed realization validation — fixed.**  Consecutive turn signs do
   not characterize convex boundary order.  The permutation
   `(p0,p1,p3,p5,p2,p4)` passed the former test and produced a meaningless
   six-dimensional “secondary hull.”  `validate_realization` now requires all
   other vertices to lie strictly on the oriented supporting side of each
   boundary edge.  Exhausting all 720 permutations of the primary point set
   now accepts exactly its six cyclic rotations and their six reversals.
6. **Exact-type boundary — fixed.**  Python floats were rejected, but Sage
   `RR`/`RDF` elements and some NumPy floating dtypes were silently rationally
   reconstructed by `QQ`.  The exact coercion gate now rejects explicitly
   inexact Sage parents, SymPy floats, and NumPy real/complex floating dtypes.
   Permanent controls cover Python, Sage, and NumPy representatives while
   exact Python/Sage rationals remain accepted.
7. **Assertion and shared-predicate hardening — accepted.**  Exp70 now checks
   the literal three edges of the Work-40 path, exact facet edge supports, and
   integrality at all three syzygy profiles.  An exhaustive independent
   endpoint-alternation panel for polygon sizes `3..12` agrees with the narrow
   `chords_cross` correction, and the full Work-10 regression is unchanged.

The reviewed panel passes all 56 Work-55 assertions, Work-10 Exp25, all 63
Work-53 assertions, and all 58 Work-54 assertions.  No headline invariant or
scope boundary changed.  Review disposition: Work 55 satisfies its selected
exact finite exit condition, and `polytope.hexagon-persistence` may move to
`computed` with precisely the scope and nonclaims in Sections 10 and 11.
