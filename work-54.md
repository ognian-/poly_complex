# Work 54 — bounded geometric lifts of the hexagon Graver chain

Status: implementation and independent adversarial review complete (2026-08-14).
Ledger disposition: approve `toric.geometric-lifts` as `computed` only for the
frozen 9,590-carrier grammar below.

This stage executes the finite geometric-lift cut of `audit-3.md`.  It reuses
Work 40's complete 576-point algebraic toric fiber and its four-step Graver
decomposition, then exhausts a separately fixed finite universe of genuine
triangulated-disk carriers.  The result is an exact bounded obstruction: none
of the three proper algebraic intermediates acquires a carrier lift, even with
the declared stellar scaffolding.

Artifacts:

- `apoly/geometric_lifts.py` — validated carrier grammar, reversible move
  certificates, exhaustive closure, lift predicate, and shortest-path APIs;
- `experiments/exp69_geometric_lifts.py` — deterministic Sage/SymPy acceptance
  suite and Work-53 comparison;
- this work record.

The exact backends are SageMath `10.7`, Singular `4.4.1` (only through the
Work-53 comparison), and SymPy `1.14.0`.  No numerical geometry or floating
point predicates are used.

## 1. Grammar and budgets fixed before search

The outer interface is the oriented combinatorial hexagon

```text
0--1--2--3--4--5--0
```

with boundary labels

```text
[1,a,b,1,1,1].
```

The finite gadget grammar was fixed as follows.

| datum | fixed value |
|---|---|
| named interior stellar vertices | `6,7` |
| auxiliary label alphabet | `{-1,0,1}` |
| maximum auxiliary vertices | `2` |
| maximum triangular faces | `8` |
| reported gadget path budget | `8` moves |
| fail-closed state ceiling | `100,000` |

A state is a pure abstract triangulation of a disk whose count-one edges are
exactly the six outer boundary edges.  The validator independently checks
triangle uniqueness, the declared vertex set, edge incidences, Euler
characteristic, connectedness, boundary links, and cyclic interior links.
With `k` active interior vertices, every valid state has exactly `4+2k`
triangles.

The reversible move occurrences are exactly:

- an interior `2 <-> 2` diagonal flip;
- insertion of one unused named vertex into a triangle (`1 -> 3`) with one of
  the three fixed labels;
- its degree-three stellar collapse (`3 -> 1`).

The state universe is **not** a depth-eight BFS sample.  Starting from all 14
unrefined hexagon triangulations, the implementation closes under every
allowed move until no new carrier exists.  The eight-move number is used only
as the preregistered size cap for a returned gadget.  Exhaustive closure gives

| auxiliary vertices | carriers |
|---:|---:|
| 0 | 14 |
| 1 | 504 |
| 2 | 9,072 |
| **total** | **9,590** |

and the complete directed occurrence census is

| move kind | directed occurrences | edgewise exact |
|---|---:|---:|
| flip | 53,466 | 6,776 |
| insert | 9,408 | 824 |
| collapse | 9,408 | 824 |
| **total** | **72,282** | **8,424** |

Every occurrence replays its exact source and target and has a literal inverse
occurrence.  Geometry is enumerated first; exact equality of face sums is a
separate predicate.

## 2. Literal lift predicate

Let the 20 positive triangles on the six original vertices be the Work-40
toric coordinates.  For a geometric carrier `K`, define `core(K)` to count
only its faces supported entirely on vertices `0,...,5`.  Auxiliary faces are
not discarded semantically: a carrier lifts an algebraic point `u` only when

```text
core(K) = u
```

literally and

```text
Phi(K) = ab+a+b+1
```

in `ZZ[a,b]`.  Thus an auxiliary triangulation is a lift only if all of its
scaffolding contributions cancel exactly.  Merely projecting away auxiliary
faces does not pass the gate.

The declared grammar contains 84 carriers with the common endpoint value:
the two original no-auxiliary endpoints and 82 two-auxiliary carriers.  This
is therefore not a no-result caused by an empty semantic carrier universe.
The complete zero-only scaffolding subgrammar alone contains 1,190 carriers.

## 3. Four Graver swaps: complete endpoint obstruction

Work 40's exact chain is retained occurrence-by-occurrence:

```text
+345 -> +045,
+235 -> +234,
+015 -> +014,
+125 -> +124.
```

Write its five nonnegative algebraic points as `u0,...,u4`, with `u0=T0` and
`u4=T9`.  Exhaustion gives the following lift counts both before and after the
full-face semantic condition:

```text
|lifts(u0)|,...,|lifts(u4)| = (1,0,0,0,1).
```

Consequently:

- swap 0 has a lifted source but no lifted target;
- swaps 1 and 2 have neither endpoint lifted;
- swap 3 has no lifted source but has the final lifted target.

Each atomic swap therefore receives a complete no-lift certificate in the
9,590-state grammar.  This is stronger than failing to find a path: one of its
required endpoint sets is empty.  Allowing all auxiliary labels rather than
only zero scaffolding does not change that classification.

No successful atomic gadget boundary is invented, so there is no vacuous
claim that a Graver move has acquired a geometric realization.

## 4. The endpoint pair: exact versus balanced geometry

There are two separate path questions.

### Edgewise-exact subgraph

Retain only local moves whose complete face sum is unchanged.  Exhaustive
component search—not an eight-step cutoff—finds that the lifted `T0` is an
isolated vertex.  It does not meet the `T9` lift.  Thus there is no edgewise-
exact `T0--T9` path anywhere in the fixed grammar.

### Geometry-only subgraph with endpoint balance

If intermediate flips may incur semantic debt while the endpoints must agree,
exact BFS recovers the Work-40 path

```text
T0 -> T1 -> T3 -> T9.
```

It is shortest, uses three ordinary flips, lies within the preregistered
eight-move budget, and has exact debt profile

```text
(0, 1-b, 1-a, 0).
```

It is balanced but not edgewise exact.  Removing stellar moves leaves this
three-flip path; removing flips makes the complete stellar-only component
disjoint from `T9`.  This distinguishes the known balanced positive carrier
path from the missing exact lift gadgets.

## 5. Comparison with the Work-53 occurrence resolution

The three geometric flips map to the fixed Work-40 edge occurrences

```text
(0,1), (1,3), (3,9).
```

Their 21-coordinate occurrence vector is

```text
(1,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0).
```

Work 53's exact raw differential sends this vector to zero because the
endpoint potentials agree.  Its displayed `R^20 -> R^21` basis reconstructs
the vector with raw coordinates

```text
(1,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,0).
```

After compression it uses constant redundancy directions only and maps to
zero in the essential minimal Koszul direction.

However, the graph incidence boundary is

```text
T9 - T0,
```

not zero.  The balanced path is therefore a scalar defect syzygy but not a
graph cycle.  It is also not a polygraphic 2-cell or 3-cell.  This is the
precise Work-53 comparison for the only successful endpoint path.  Since all
four atomic lift sets fail at an endpoint, there are no successful atomic
gadget boundaries to compare or promote.

## 6. Adversarial controls and reproduction

The deterministic suite additionally checks:

- reversed seed order and reversed local-move order reproduce all 9,590
  carriers and 72,282 directed occurrences;
- swapping the named auxiliary vertices preserves every carrier and exact
  face sum;
- permuting the auxiliary alphabet by `-1 <-> 1` preserves the carrier
  census;
- every move has an inverse replay;
- zero-only scaffolding does not lift any proper Graver intermediate;
- removing flips destroys the endpoint connection while retaining flips alone
  keeps the minimal balanced path;
- deleting a face, using an out-of-alphabet label, Boolean bounds, negative
  path budgets, and forged endpoints are rejected; and
- every carrier retains exactly the original boundary interface.

The review-strengthened boundary controls additionally reject Boolean or
floating vertex/label aliases, duplicate auxiliary labels, malformed raw
carrier data, forged move/path certificates, incomplete or non-replaying raw
universes, non-Boolean traversal flags, Boolean move budgets, unknown move-kind
filters, and forged search endpoints.  Predicate-style validation and
certificate verification fail closed.

Reproduce with

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-review54-pycache \
  sage -python -m py_compile \
    apoly/geometric_lifts.py experiments/exp69_geometric_lifts.py
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-review54-pycache \
  sage -python experiments/exp69_geometric_lifts.py
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-review54-pycache \
  python experiments/exp55_defect_toric.py
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-review54-pycache \
  sage -python experiments/exp68_defect_resolution.py
```

The reviewed implementation run passes all 58 Work-54 assertions, the 39-check
Work-40 predecessor regression, and all 63 Work-53 assertions.

## 7. Ledger disposition

The independent review gate in Section 8 is satisfied.  Disposition: approve
changing `toric.geometric-lifts` from `open` to `computed` with the following
exact record:

```text
object: bounded geometric lift classification of the four Graver swaps and
        T0--T9 in the selected hexagon
hypotheses:
  - boundary labels [1,a,b,1,1,1]
  - combinatorial disk grammar with named interior vertices 6,7
  - auxiliary labels {-1,0,1}, at most two auxiliary vertices and eight faces
  - reversible 2<->2 flips and stellar 1<->3 moves
  - literal core incidence and full-face polynomial equality for a lift
quantifiers: all 9,590 carriers, all 72,282 directed move occurrences, all
             four fixed Graver swaps, and both selected endpoint lifts
scope: complete classification inside the declared finite grammar; geometry-
       only balanced paths are distinct from edgewise-exact paths
evidence:
  - apoly/geometric_lifts.py
  - experiments/exp69_geometric_lifts.py
  - work-54.md
permitted wording: none of the three proper Graver intermediates has a carrier
                   lift in the declared grammar; T0 is isolated in its exact
                   component, while the shortest balanced geometric endpoint
                   path is the three-flip debt-height-two path
forbidden wording: the bounded no-lift result proves failure of arbitrary
                   geometric generation, stellar/macroface lifts, signed
                   gadgets, or paths outside the declared grammar
```

The independent reviewer deliberately did not edit shared ledger or coverage
files; the campaign owner applies this approved disposition.

## 8. Independent adversarial review

Completed by a reviewer who did not implement the original module.

1. **Independent carrier and move reconstruction — accepted.**  The reviewer
   generated the 14 seeds by testing all four-element subsets of the 20
   boundary triangles, then used a separately written link/Euler disk
   validator, local-move generator, and depth-first traversal.  It reproduced
   exactly 9,590 states with strata `14/504/9,072`, all 72,282 directed
   occurrences with split `53,466/9,408/9,408`, literal inverse endpoints, and
   exact-move split `6,776/824/824`.  No production validator, move enumerator,
   or BFS was used in that reconstruction.
2. **Independent semantics and lift classification — accepted.**  A direct
   four-coefficient representation in the basis `(1,a,b,ab)` reproduced 84
   equal-`Phi` carriers, 1,190 zero-scaffold carriers, raw and semantic lift
   vectors `(1,0,0,0,1)`, and a singleton edgewise-exact `T0` component.
3. **Shortest path and debt — accepted.**  A separately implemented BFS over
   the complete move list found a unique shortest move-occurrence path of
   length three, with base route `(0,1,3,9)`, three flips, coefficient debt
   vectors `(0,0,0,0)`, `(1,0,-1,0)`, `(1,-1,0,0)`, `(0,0,0,0)`, and exact
   coefficient-`l1` height two.
4. **Work-53 comparison — accepted.**  The occurrence vector has zero scalar
   differential and is reconstructed by the displayed raw syzygy basis; its
   graph boundary remains `T9-T0`, its essential six-generator/Koszul
   coordinate is zero, and no graph cycle or polygraphic filler is inferred.
   Experiment 68 independently reconfirms the full resolution used here.
5. **Malformed exact-scope gates — fixed.**  The original public raw validator
   accepted Boolean/float labels, Boolean vertices, and duplicate labels, and
   forged move/path verifiers could escape exceptions.  Raw carrier
   recognition now canonicalizes and fails closed, all exact scalar types are
   enforced, move/path verification is fail-closed, traversal/filter inputs
   are validated, and `GadgetUniverse` checks unique states/moves, exact replay,
   internal endpoints, and a complete source-correct adjacency partition.

No discrepancy was found in the bounded obstruction, the exact/balanced path
distinction, or the Work-53 theorem boundary.

## 9. Exact nonclaims

This stage does not classify:

- more than two auxiliary vertices or more than eight faces;
- auxiliary labels outside `{-1,0,1}`;
- signed face complexes, weighted semantic macrofaces, correction complexes,
  arbitrary PL embeddings, or three-dimensional carrier gadgets;
- paths using undeclared move kinds;
- finite geometric generation outside this grammar; or
- any polygraphic higher-cell lift.

The result is useful precisely because the obstruction is fully certified at
the declared finite scope and the surviving balanced path is classified
separately.
