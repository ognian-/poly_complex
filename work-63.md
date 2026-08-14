# Work 63 — bounded ball-preserving geometric-kernel classification

Status: complete and independently adversarially reviewed on 2026-08-14.

This stage classifies every exact-`Phi` fiber of the independently frozen
Work-62 ball census under the six guarded Work-30 move directions.  It then
performs a second exhaustive search in a preregistered larger box, records
every original-bound exit, imports the exact scope of Work 54, and separates
finite induced obstructions from unrestricted claims.

Artifacts:

- `apoly/ball_kernel.py` — exact move/exit records, directed and reversible
  occurrence contracts, component and all-pairs classifiers, expanded
  closure, replaying path/obstruction certificates, and the Work-54 bridge;
- `experiments/exp78_ball_kernel.py` — deterministic enumeration, independent
  union-find recount, removal/relabeling controls, and forged-certificate
  attacks;
- this work record.

The result is a finite classification.  It is not a proof that the six moves
generate the unrestricted geometric kernel.

## 1. Frozen input and the second bound

Work 63 accepts only a `BallCensus` whose full independently replayed payload
has the Work-62 digest

```text
601c3a79e5201b9c5e19419315a9059512c07d2e7ec736b2c14fd10af37d1073.
```

Thus its original universe is exactly:

```text
labels                 {-1,0,1,a,b}
vertices               <= 5
tetrahedra              <= 4
coefficient l1          <= 6
labelled isomorphism classes   1,470
exact Phi fibers                  298
```

Before inspecting any component, the expanded search fixed:

```text
vertices               <= 6
tetrahedra              <= 6
state ceiling           20,000
moves                   1-4, 4-1, 2-3, 3-2, b1-3, b3-1
```

The six-tetrahedron cut was selected by a viability run: the otherwise
natural seven-tetrahedron attempt reached the 20,000-state stop with a
nonempty queue, whereas the six-tetrahedron closure exhausted below it.  No
component statistic was inspected before fixing the cut.  The first complete
expanded payload was then frozen at

```text
0183bd5c2cede29a8dd85faf83cbb3023355156bb9103fc3f96b84f8dcf93473.
```

## 2. Every occurrence and every original-bound exit

For each of the 1,470 independently enumerated records, the implementation
reconstructs the labelled tetrahedral ball and enumerates every guarded move
site and allowed new boundary label.  Label-preserving canonicalization maps
an in-bound result back to its unique census record.  An out-of-bound result
retains its complete target key, move site, added label, exact target `Phi`,
local-manifold certificate, and every crossed original bound.

The complete directed occurrence census is:

| kind | all occurrences | edgewise exact |
|---|---:|---:|
| `1-4` | 70 | 70 |
| `4-1` | 350 | 350 |
| `2-3` | 525 | 525 |
| `3-2` | 525 | 525 |
| `b1-3` | 1,400 | 312 |
| `b3-1` | 1,050 | 234 |
| **total** | **3,920** | **2,016** |

All 1,904 nonexact occurrences are boundary-stellar.  The four interior
directions preserve the triangulated boundary and hence `Phi` identically.

There are exactly 42,525 original-bound exits:

| exit direction | occurrences |
|---|---:|
| `1-4` | 4,025 |
| `b1-3` | 38,500 |

Because one target can cross several bounds, the retained reason counts are:

```text
vertex bound          42,525
tetrahedron bound     26,775
coefficient bound      4,344
```

Every target remains locally valid.  No exit is inferred from a missing hash
alone: the target carrier and exact semantic value replay before its reasons
are accepted.

After that complete replay, the entire 3,920-occurrence, 42,525-exit, and
adjacency payload was externally frozen at

```text
dc9746882faa1d3aeed7b07cf1a29d83fe3e13a040a0a7a27c069513ed82d019.
```

This is not a self-supplied certificate hash.  Path and obstruction witnesses
must match this reviewed literal, so deleting incidence cannot manufacture a
new finite obstruction while retaining apparently valid local edges.

## 3. A directed/reversible distinction hidden by the old BFS

The historical one-seed search inserted an undirected adjacency entry for
every discovered directed move.  The independent census exposes one piece of
data that this convention had hidden.

Work 30 canonically labels a newly inserted interior `1->4` vertex by `0`.
Work 62, deliberately independent of that search convention, assigns the
full alphabet to every vertex, including an interior vertex.  Consequently a
valid `4->1` occurrence can erase an interior label `-1`, `1`, `a`, or `b`,
while no literal canonical `1->4` generator restores it.

The exact audit is:

```text
edgewise-exact directed occurrences        2,016
distinct ordered endpoint edges             1,860
edges without a declared reverse               280
kind of every such edge                       4-1
inverse occurrence certificates replayed     2,016
```

An inverse occurrence certificate is not a new forward generator.  It retains
the erased source decoration and replays the inverse local operation over the
finite frozen alphabet.  Directed reachability is necessarily a relation on
ordered pairs; treating only the lower census index as source would be
order-dependent.  The index-invariant audit is:

```text
directed reachable ordered pairs                    54,510
mutually directed-reachable unordered pairs         20,795
one-way directed-reachable unordered pairs           12,920
directed-incomparable pairs in one reversible component 2,100
reversible occurrence-reachable unordered pairs      35,815
reversible occurrence-reachable ordered pairs        71,630
ordered-pair gain from retained-data inverses         17,120
```

The counts satisfy two exact checks:

```text
54,510 = 2*20,795 + 12,920
35,815 = 20,795 + 12,920 + 2,100.
```

Thus retained inverses add the missing orientation to every one-way pair and
both orientations to the 2,100 weakly connected but directed-incomparable
pairs: `17,120 = 12,920 + 2*2,100`.  The former figure `26,984` was only
reachability from the lower-numbered record to the higher-numbered record;
the reverse arbitrary orientation gives `27,526`, exposing why neither is a
directed invariant.

All component statements below refer to the reversible occurrence relation,
matching the project's historical geometric-move convention.  The directed
figures remain first-class output, so the distinction cannot be silently
erased or mistaken for a canonical relabeling theorem.

## 4. Exhaustive induced classification

Partitioning each exact-`Phi` fiber by the 2,016 reversible exact occurrences
gives:

```text
Phi fibers                         298
induced components                 436
fragmented Phi fibers               44
largest component count in a fiber  50
```

Forward and reverse seed orders give the identical sorted partition.  An
independent union-find over the raw occurrence endpoints reproduces all 436
components.

There are 70,847 unordered pairs of distinct records with equal `Phi`.  Every
one receives exactly one of two finite answers:

```text
positive induced pairs        35,815
induced-graph obstructions     35,032
```

The complete shortest-distance distribution for positive pairs is:

| distance | pairs |
|---:|---:|
| 1 | 1,070 |
| 2 | 2,540 |
| 3 | 3,399 |
| 4 | 8,180 |
| 5 | 8,728 |
| 6 | 7,101 |
| 7 | 3,958 |
| 8 | 839 |

Every returned path stores occurrence indices, detects whether each step is
forward or a retained-data inverse, and replays the underlying exact move.
The lexicographic longest-shortest witness connects records `35` and `896` in
eight steps, never exceeds five vertices or three tetrahedra, and stays below
the original four-tetrahedron cap.  A disconnected equal-`Phi` representative
is stored separately and verifies by exhaustive component membership rather
than a search timeout.

## 5. Removing one inverse-closed move family

The control removes a family together with its declared inverse, rather than
removing only one orientation and manufacturing a directed artifact.

| removed family | components | fragmented fibers | positive pairs | obstruction pairs | maximum shortest distance |
|---|---:|---:|---:|---:|---:|
| interior stellar `1<->4` | 786 | 79 | 17,740 | 53,107 | 8 |
| interior bistellar `2<->3` | 961 | 273 | 16,450 | 54,397 | 6 |
| boundary stellar `b1<->3` | 595 | 54 | 1,575 | 69,272 | 2 |

For every row the artifact includes a replaying longest-shortest path and an
explicit equal-`Phi` pair in distinct induced components.  The boundary
stellar family is therefore essential for almost all connectivity in this
finite panel; this is a bounded structural statistic, not a universal
minimal-generator theorem.

## 6. Exhausted expanded search

Starting simultaneously from all 1,470 frozen states, the expanded search
closes under every forward declared move that remains within six vertices and
six tetrahedra and preserves `Phi` edgewise.  It exhausts at:

```text
states                         15,849
directed exact occurrences     48,907
state ceiling                  20,000
```

The occurrence split is:

| kind | occurrences |
|---|---:|
| `1-4` | 2,695 |
| `4-1` | 3,354 |
| `2-3` | 14,681 |
| `3-2` | 14,047 |
| `b1-3` | 8,676 |
| `b3-1` | 5,454 |

At this second box, moves rejected during closure are counted by the first
applicable gate:

```text
vertex-bound exits       604,623
tetrahedron-bound exits    6,965
nonexact semantic exits    35,128
```

Restricting expanded weak components back to the 1,470 original records gives
the identical 436-component partition.  Thus no original induced components
merge at this expansion.  Nevertheless expansion changes metric data:

```text
strictly shorter equal-Phi pairs                 525
chosen shortest paths leaving the original set 20,052
newly connected pairs                              0
```

The expanded distance distribution is:

| distance | pairs |
|---:|---:|
| 1 | 1,070 |
| 2 | 2,790 |
| 3 | 3,399 |
| 4 | 8,205 |
| 5 | 8,728 |
| 6 | 6,826 |
| 7 | 3,958 |
| 8 | 839 |

Across the chosen shortest paths both expanded bounds are attained.  The
stored strict-improvement witness connects records `31` and `133` in two
steps, leaves the frozen universe, and attains six vertices and six
tetrahedra.  The stored longest-shortest expanded witness again has length
eight.  Every other equal pair is certified by the complete expanded
component partition.

This is an exhausted forward closure from all frozen seeds followed by the
reversible relation on stored occurrences.  It is not a predecessor-saturated
enumeration of every six-vertex ball, which would be a different independent
census.

## 7. Work-54 gadgets and the missing-move outcome

Work 54's reviewed gadget grammar is two-dimensional: it requires six
distinct original boundary vertices and provides no exact atomic Graver
gadget.  Every frozen Work-62 ball has at most five total vertices.  Moreover,
no typed promotion from a Work-54 disk move to a three-dimensional
ball-preserving occurrence was constructed.  Its one endpoint connection is
balanced, not edgewise exact.

The imported interface therefore records:

```text
applicable certified 3D occurrences   0
component pairs merged                0
```

Because the expanded search also merges no induced components, there is no
certified corridor from which to synthesize a missing macro move.  The
candidate API returns `None`.  This is the required disciplined negative
outcome: the stage does not invent a generator from disconnected finite data.

## 8. Adversarial controls

Experiment 78 additionally checks:

- independent union-find component reconstruction;
- reverse seed order and arbitrary vertex relabelings;
- removal of every inverse-closed move family;
- exact replay of positive and negative representatives;
- all 2,016 retained-data inverse certificates;
- a fresh 9,590-state Work-54 gadget enumeration, all four atomic
  classifications, and its exact-versus-balanced endpoint result;
- literal directed versus reversible reachability;
- malformed bounds, digests, endpoints, and generator names;
- forged occurrence semantics, negative Python indices, and exit reasons;
- deleted graph incidence presented to false obstruction witnesses;
- forged expanded edges, malformed keys, state deletion, and self-rehashed
  exit counts;
- forged path indices/maxima/scope, induced-component identifiers, missing
  move candidates, and Work-54 applicability.

The full graph verifiers reconstruct the census balls and independently
reenumerate the expected occurrence/exit payloads.  The expanded verifier also
recomputes all 48,907 exact occurrences, all three exit counters, original-key
provenance, adjacency, and the frozen digest.

## 9. Verification record

Run in the pinned `apoly` environment:

```text
python experiments/exp78_ball_kernel.py
# exp78 summary: 45/45 checks passed

python experiments/exp77_ball_census.py
# exp77 summary: 50/50 checks passed

python experiments/exp69_geometric_lifts.py
# ALL 58 WORK-54 ASSERTIONS PASSED

python -m py_compile apoly/ball_kernel.py \
  experiments/exp78_ball_kernel.py
# exit 0, with PYTHONPYCACHEPREFIX outside the repository
```

The experiment performs a fresh Work-62 census and both complete graph
enumerations.  It does not load a cached component table.  The independent
review also ran `git diff --check` successfully after the external-cache
compile.

## 10. Proposed ledger disposition and nonclaims

After independent review, the precise disposition is:

```text
ball-search.bounded-universe-classification: open -> computed
```

Scope of `computed`: the 1,470-state Work-62 universe, the six listed move
directions, the reversible retained-occurrence contract, the complete exit
list, and the frozen 15,849-state expanded closure.  It includes the literal
directed comparison and exact shortest-path/obstruction classification above.

It does **not** prove:

- global ball-preserving completeness or finite generation;
- unrestricted disconnection of any displayed pair;
- a polynomial bound on intermediate carrier size;
- completeness of the expanded states as an independent ball census;
- a universal interior-redecoration generator;
- a three-dimensional realization of Work-54 disk gadgets.

## 11. Independent adversarial review disposition

The 2026-08-14 review re-read the Work-30/31 move contracts, the Work-47
retained-inverse boundary, the reviewed Work-54 dimensional scope, and the
independent Work-62 handoff before attacking every Work-63 verifier.  It
reproduced the frozen census, all 3,920 occurrences, all 42,525 exits, the 436
induced components, the 70,847-pair classification, all three generator
removals, and the complete 15,849-state expansion.

Three material defects were found and repaired.

1. The original directed comparison classified each unordered pair only from
   its lower record index to its higher index.  Its `26,984` result was
   therefore not invariant under reversing the census order (`27,526`).  The
   repaired audit counts ordered reachability and decomposes it into mutual,
   one-way, and reversible-only incomparable classes, giving the exact
   identities in Section 3.
2. Python negative indices let forged occurrence sources, occurrence targets,
   exit sources, and path move indices alias genuine entries and verify.  Every
   record and occurrence index now has an exact non-Boolean range check; the
   expanded verifier also returns `False`, rather than raising, on unhashable
   or malformed state keys.
3. Obstruction witnesses trusted whatever graph object the caller supplied, so
   deleting edges could manufacture a false obstruction.  An expanded merge
   witness also did not replay its claimed distinct induced-component IDs, and
   the missing-move selector trusted arbitrary witness instances.  The new
   external induced digest binds the complete reviewed occurrence/exit graph;
   both graph families bind the mathematical Work-62 payload; merge witnesses
   replay the exact induced partition; and a nonempty missing-move proposal now
   requires those verified inputs.

The reviewer separately confirmed the key scope seam: the expanded object is
the exhausted forward closure of all frozen seeds, followed by reversible
traversal of stored occurrences.  It is not predecessor-saturated and is not
an independent census of all six-vertex balls.  The 280 nondeclared reverse
edges are exactly nonzero inert interior decorations erased by `4->1`; their
retained-data inverses do not enlarge the canonical forward generator.  Work
54 supplies neither a typed three-dimensional promotion nor an exact atomic
gadget, so zero applicable occurrences and no synthesized move is the correct
scoped negative result.

Disposition: accepted after repair as a complete finite classification at the
two declared bounds.  The proposed ledger transition remains exactly

```text
ball-search.bounded-universe-classification: open -> computed
```

with every global completeness, unrestricted-disconnection, independent
expanded-census, and polynomial-size claim still excluded.
