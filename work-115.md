# Work 115 — bounded contextual coherence on the hexagon

Status: complete; the focused gate and independent geometry, formal-scope,
and verifier reviews pass.

Work 115 introduces the bounded higher presentation

```text
Coh_poly/contextual-Z22-hexagon/v1
```

over the exact selected literal presentation

```text
M_total/post-audit5/defect-wallet-pilot/v3.1.
```

Its concrete scope is one fixed all-zero reverse collar around a labelled
hexagon.  Inside that collar, the fourteen triangulations and their Z22 flips
form the complete hexagonal associahedral atlas.  Work 115 attaches the three
independent-flip Peiffer squares and six overlap pentagons of this atlas,
declares inverse bigons, and performs an explicit nonabelian Tietze
elimination.  The resulting quotient of parallel paths is thin in this
bounded subsystem.

This is not a global coherence theorem for `v3.1`.  A primitive unfilled
two-shell remains, and the exact global debt matrix still has no
occurrence-complete admitted fillers.

Artifacts currently in scope:

- `apoly/contextual_coherence.py` — the exact contextual atlas, attached
  square and pentagon certificates, nonabelian Tietze replay, primitive
  cellular two-shell, component-choice inputs, and global debt matrix;
- `env-lean/EnvLean/ContextualCoherence.lean` — choice-family comparison at
  object-component level, free typed paths and proof-relevant two-cell
  derivations, the supplied bounded Tietze interface, normalization bounds,
  path-class thinness, and an unfilled two-shell boundary type;
- `experiments/exp130_contextual_coherence.py` — the 190-check exact,
  mutation, fresh-dependency Lean, and cold-Sage replay gate; and
- this Work log.

## 1. The selected all-zero contextual atlas

The atlas has exactly

```text
14 objects,
21 undirected flip edges,
42 directed Z22 arrows.
```

The fourteen objects are the fourteen triangulations of a labelled hexagon.
A deterministic four-colouring gives the four selected triangles of every
triangulation literal face identifiers `0,1,2,3`; a triangle shared by two
triangulations retains its identifier.  Six fixed reverse-collar triangles
with identifiers `100,...,105` surround the selected region.  All seven
semantic vertices carry the zero atomic label.

Every directed edge is an actual Work-109 certified Z22 occurrence in this
fixed carrier.  The implementation selects the unique forward or reverse
schema whose rebuilt target is the next atlas object, checks the unchanged
face identifiers, and checks exact inverse replay.  Thus the 42 arrows are
not merely edges inferred from equal endpoint snapshots.  They are 21
literal reversible pairs, and endpoint equality is explicitly not used as a
filler.

The scope is deliberately narrower than all occurrences of a Z22 move.  It
does not include arbitrary collars, arbitrary whiskerings, Z13/Z31 overlaps,
retained-ground interactions, or wallet interactions.

## 2. Primitive two-cells

The nine facets of the hexagonal associahedron give nine closed literal
boundary words:

```text
3 length-four independent-flip boundaries,
6 length-five overlap boundaries.
```

Work 115 attaches these as separately typed cells:

```text
3 contextual-Z22/Z22-independent-flip-square cells,
6 contextual-Z22/Z22-overlap-pentagon cells.
```

The squares are the bounded Peiffer/interchange cells for independent flips;
the pentagons record the bounded critical overlap relation.  Each boundary is
replayed as a literal composite of its directed Work-109 arrows and is
compared with the identity path at its initial vertex.  No filler is inferred
from the fact that a loop has equal endpoints.

Lean keeps the higher syntax proof-relevant.  `FilledPath` is freely generated
by identities, single arrows, and binary composition.  `PathDerivation` is
generated only by reflexivity, reversal and vertical composition,
congruence, left and right unit cells, associators, the two orientations of
inverse bigons, and the declared face fillers.  Hence the quotient discussed
below identifies paths admitting such a derivation; it does not identify or
truncate the derivation terms themselves.

## 3. The bounded nonabelian Tietze calculation

A primal spanning tree on the 14 atlas objects uses 13 of the 21 undirected
edges.  Collapsing it leaves

```text
21 - 13 = 8
```

chord generators.  The nine square/pentagon facet relators form the concrete
presentation

```text
8 chord generators and 9 literal facet relators.
```

The eight chord edges are also the edges of the complementary dual tree on
the nine facets.  Processing its nonroot facets from leaves to the root gives
eight explicit Tietze steps.  At each step, after deleting primal-tree
letters and the generators already eliminated, free reduction leaves the
single noncommutative letter

```text
g_edge_e^(+1)  or  g_edge_e^(-1).
```

That relator eliminates `g_edge_e`.  All eight chord generators disappear,
and the remaining root relator freely reduces to the empty word.  The replay
stores the ordered signed words themselves and explicitly records that an
exponent-vector or abelianization argument was not used to infer thinness.
Together with the 21 inverse-arrow pairs and their inverse bigons, this gives
the trivial fundamental group for the connected bounded presentation and one
filled path class for each ordered pair of its fourteen objects.

The formal conclusion is intentionally phrased at path-class level.  Given a
supplied typed `BoundedTietzeEliminationCertificate`, Lean constructs a
derivation from every path to its canonical tree path and proves

```text
cost(normalize(path))
  <= (localBound + 2) * nodeCount(path),

cost(compare(left,right))
  <= (localBound + 2) * (nodeCount(left) + nodeCount(right)) + 1.
```

It follows that every quotient

```text
FilledPath(source,target) / PathDerivation
```

is a subsingleton.  This is thinness of path classes, not uniqueness of
two-cell derivations and not a category, bicategory, or quotient-groupoid
construction supplied with all laws as structure.

There is an explicit formal/executable boundary here.  Python replays the
eight nonabelian word eliminations for the concrete atlas.  Lean proves the
normalization and thinness consequences from a supplied certificate whose
fields are actual typed `PathDerivation` witnesses.  The current files do not
construct a definitional Lean instance of that record from the Python
certificate.  The focused gate must therefore treat this as a supplied
Tietze-certificate seam, not silently promote the executable word replay to
a kernel-checked instantiation.

## 4. Choice-family coherence only after `pi0`

For two supplied Work-113 tree--cotree choice families, let

```text
E_left  : pi0(M_left)  ~= im(Phi),
E_right : pi0(M_right) ~= im(Phi).
```

Lean defines the component-set comparison

```text
C(left,right) = E_left.trans(E_right.symm).
```

It proves that this comparison preserves the common `im(Phi)` coordinate,
is uniquely characterized by that property, carries every semantic original
to the component of the same original, and satisfies the exact component-set
equations

```text
C(A,A) = id,
C(A,B)^(-1) = C(B,A),
C(A,B);C(B,C) = C(A,C).
```

The Work-114 literal-to-Morse comparison also commutes with this change of
choice.  The executable side records two distinct tree--cotree choices on one
contextual object, their certified SDRs, and their common exact normal.

All these statements are after proof-irrelevant `Relation.EqvGen`
object-component truncation.  They do not identify contraction paths, compare
proof-relevant zigzags, give a natural transformation, or supply coherent
path-level choice comparisons.

## 5. The primitive unfilled two-shell

The nine facet boundaries also have a separate integral cellular meaning.
For the bounded two-complex,

```text
d2 : Z^9 -> Z^21
```

has rank `8`.  Its kernel has rank `1`, and the stored nine-face relation has
coefficient gcd `1`; it is therefore primitive.  Because no three-cell is
attached in this presentation,

```text
H2(contextual associahedral 2-complex; Z) ~= Z.
```

Thus the same bounded subsystem whose path-class quotient is thin still has
a nontrivial two-dimensional shell.  Thinness of paths does not imply
uniqueness or coherence of their two-cell derivations.

The executable certificate stores the primitive nine-face cellular cycle and
explicitly leaves `filled_by_three_cell = False`.  Lean defines a
`PrimitiveTwoShellBoundary` from two parallel proof-relevant derivations, but
the current formal module neither attaches a three-cell nor definitionally
instantiates that type with the Python nine-face cycle.  No globular filler or
three-dimensional coherence theorem follows.

## 6. Exact global `v3.1` debt

The selected `v3.1` inventory has 21 distinct registered slots:

```text
4 vertical
14 horizontal = 4 retained-v2 + 4 zero-Pachner + 6 wallet
3 structural
```

There are 18 move slots before the three structural slots are added.  The
global debt matrix counts the following tagged schema-Cartesian obligations:

| family | left | right | formal pairs | global admitted | bounded here |
|---|---:|---:|---:|---:|---:|
| vertical/vertical | 4 | 4 | 16 | 0 | 0 |
| horizontal/horizontal | 14 | 14 | 196 | 0 | 9 |
| vertical/horizontal | 4 | 14 | 56 | 0 | 0 |
| structural/vertical | 3 | 4 | 12 | 0 | 0 |
| structural/horizontal | 3 | 14 | 42 | 0 | 0 |
| Peiffer/interchange | 18 | 18 | 324 | 0 | 0 |
| equation coherence | 3 | 1 | 3 | 0 | 0 |
| **total** |  |  | **649** | **0** | **9** |

Every row remains `OPEN` and non-occurrence-complete.  The nine bounded
fillers are evidence in one fixed contextual horizontal/horizontal atlas;
they are not globally admitted schemas and do not reduce the global admitted
count from zero.  The seven rows are distinct *kinds* of obligation: in
particular the `18 x 18` Peiffer/interchange budget reuses move pairs also
indexed by the vertical/horizontal rows under a different tag.  Therefore
`649` is the sum of seven formal budgets, not a disjoint-union cardinality,
not a count of realized critical overlaps, and not a count of fillers.

The residual obligations are correspondingly concrete:

- classify every Z13/Z31 and remaining all-zero contextual overlap;
- construct zero/wallet and wallet/wallet overlap fillers;
- prove vertical transport through arbitrary contextual carriers;
- compare retained-v2 ground cells with contextual cells;
- construct the full structural action on all move families;
- fill the three equation-coherence obligations; and
- upgrade Work-113 component choice independence to coherent path-level
  comparisons.

## 7. Retained boundaries

Work 115 does not prove:

- occurrence-complete square or pentagon schemas for arbitrary carriers;
- a classifier for arbitrary occurrences, contexts, or whiskerings;
- global double coherence for the selected `v3.1` presentation;
- a three-cell filling the primitive two-shell or any globular coherence;
- uniqueness, contractibility, or equality of proof-relevant derivations;
- coherent path-level independence of Work-113 tree--cotree choices;
- a functorial or natural comparison with literal geometry;
- termination, confluence, convergence, or finite derivation type; or
- a global theory obtained from this bounded atlas.

## 8. Verification and replay

The final source commitments are

```text
apoly/contextual_coherence.py
  e573c714f3fdf3ed369eaf9a1a08896a2a13dd8b18e3e7d63722d0a7bc66362b
env-lean/EnvLean/ContextualCoherence.lean
  fa222e0bb6b8d7c9c3661e1dab941761b7ec2975288879aa985637a1f725149d
experiments/exp130_contextual_coherence.py
  57e8c1eed7fbf578049742c6d30dfcbea353f85f2f74b306e144589306bb4738
```

The formal seam also pins the direct Work-114 Lean dependency
`ComponentModuliComparison.lean` at
`bdfce6d8cd239ef478bc9b8d5a71191e0a3d7cc752bc764c40e30d3198211dba`
and inventories sixteen claim-bearing Work-115 declarations, including the
`toPhi` and original-object laws.  The gate compiles a fresh Work-114 olean in
a temporary dependency overlay and then compiles Work 115 against it.

The final certificate digests are

```text
atlas      c67bf4de6b5897b8955065d46710398d6d266b59162b9748ff874f6a5511d1af
thinness   bda554ee4a8029cb8c350d7b6269dd4431f94f78ee3ba05bdc7aadaae311549b
shell      d7cac772941df4f9ed2cb51a96a28cf0804b0484c2ef67f2562a08a6232c5efa
pi0        144471eb8858812b9217d8e1ebf49608dcf4a6c10df1e303b4d412658d853d20
formal     caa301a634b769b75c0ebd0ea247247dec7bd05ed58f93fd52d3b21b6e1c8cf0
debt       575f43cd85606ea3ce60c961185cafe2168e6f6865a6577ee19191ca041ee6c3
report     c45a8fd4a3c751181cc698e96a7b72a4bc99aa9291e3e0535197d3eab914a777
```

`exp130` finishes with `190 PASS, 0 FAIL`.  Its independent cold Sage process
rebuilds and verifies the report with the same digest.  The mutation suite
freezes exact dependency types, stale-cache Boolean/integer aliases, boundary
closure and filler typing, both inverse pointers and the stored paired steps,
nonabelian elimination order and words, primitive-shell inputs, debt
provenance and products, formal theorem inventory, and every retained
nonclaim.  Three independent review lanes approved the repaired bounded scope.
