# Work 49 — exact persistent rewrite fibers

Status: complete and independently adversarially reviewed; all review findings
are fixed; `exp64` passes `50/50` and predecessor `exp59` passes `53/53`.

This work executes the bounded persistence stage of `audit-3.md`.  It replaces
the single Work-44 complex by the nested finite tower

```text
U_(4,3)  ->  U_(5,3)  ->  U_(5,4)
```

in the exact `x`-evaluation fiber of the same AC-canonical grammar and the
same four oriented rewrite laws.  Vertices, edges, and branching disks receive
enumeration-independent occurrence keys.  Every old disk is retained with its
old rewrite paths when the bound grows, so the comparison is a literal
cellular inclusion rather than an identification by endpoints or boundaries.

The implementation is [apoly/rewrite_tower.py](apoly/rewrite_tower.py).  Its
deterministic acceptance experiment is
[experiments/exp64_rewrite_tower.py](experiments/exp64_rewrite_tower.py).

> **Bounded persistence theorem.**  For the complete induced `x` fibers in
> `U_(4,3)`, `U_(5,3)`, and `U_(5,4)`, retain every internal occurrence-typed
> edge and one genuine parallel-path disk for every unordered internal
> branching.  Choose the Work-44 nearest joins for newly born disks and retain
> every earlier disk literally at later stages.  Then the stable-key cellular
> inclusions are chain maps over `Z`,
>
> ```text
> H1:  0       -> 0         -> 0,
> H2:  Z^21    -> Z^236     -> Z^339.
> ```
>
> Both `H2` maps are primitive injections.  Their cokernels are free of ranks
> 215 and 103.  Thus over every field the bounded barcode has 21 classes born
> at `U_(4,3)`, 215 at `U_(5,3)`, and 103 at `U_(5,4)`, all persisting through
> the final declared bound.  All 21 Work-44 representatives survive.

This is an exact theorem about three named finite 2-complexes.  No 3-cells are
added.  It is not unrestricted connectivity, termination, confluence,
contractibility, pseudonaturality, global coherence, or finite derivation
type.

---

## 1. Frozen finite objects

The syntax and laws are exactly those of Work 44:

```text
VAR(x) | CONST(0) | CONST(1)
ADD(t_1,...,t_r) | MUL(t_1,...,t_r),  r >= 2,
```

with flattened, sorted variadic `ADD` and `MUL`, and

```text
ADD(...,0,...)        -> ADD(...)
MUL(...,1,...)        -> MUL(...)
MUL(...,0,...)        -> 0
MUL(...,ADD(t_i),...) -> ADD_i MUL(...,t_i,...).
```

The two coordinates in `U_(l,c)` independently bound leaves by `l` and
constructor nodes by `c`.  Every universe is enumerated by exact bidegree and
then filtered by exact circuit evaluation equal to `x`; it is not a forward
closure from a seed.

Experiment 64 promotes the Audit-3 reconnaissance counts to the following
reproduced finite census:

| bound | AC universe | `x` fiber | internal edges | exits | 2-cells |
|---|---:|---:|---:|---:|---:|
| `U_(4,3)` | 383 | 50 | 111 | 24 | 83 |
| `U_(5,3)` | 1,613 | 179 | 522 | 97 | 580 |
| `U_(5,4)` | 2,279 | 265 | 770 | 217 | 845 |

For every row, the experiment independently checks

```text
sum_v #redexes(v) = #internal edges + #exits
sum_v binomial(outdegree(v),2) = #branching disks.
```

Every stored left and right path is replayed from the branching source to its
recorded common target.  There are no unresolved internal branchings.

---

## 2. Stable occurrence keys

Numeric vertex and edge ids depend on enumeration.  They are never used as
persistent identities.  The keys are:

```text
vertex:
  AC-canonical term

edge:
  (source term, target term, rule, constructor path, operand slot)

2-cell:
  (source term, unordered pair of full outgoing edge keys, overlap kind).
```

The 2-cell key deliberately excludes the chosen join path.  It says which
branching the disk witnesses; the left/right paths remain explicit data of the
chosen disk.

As an independent numbering control, Experiment 64 reverses the vertex order
at every bound and re-scans every redex.  Numeric source/target ids change, but
the exact vertex, edge, exit, branching, full ordered chosen-path, and signed
stable-boundary data agree at all three stages.  Thus neither an occurrence nor
a retained path is being recognized through a coincidental enumeration id.

---

## 3. Literal persistence of genuine disks

A larger rewrite graph can offer new common descendants and new join paths.
Recomputing a shortest join does not by itself prove that the resulting disk
is the old disk.  The tower therefore uses the following direct construction.

1. Build all branchings at the larger bound.
2. If a branching key occurred earlier, translate every edge of its earlier
   left/right paths through the stable edge inclusion and retain those paths.
3. Only a newly born branching receives a newly selected join.
4. Replay both translated paths and reject the stage if either endpoint
   changes.

The inherited/new disk counts are

| stage | inherited disks | new disks |
|---|---:|---:|
| `U_(4,3)` | 0 | 83 |
| `U_(5,3)` | 83 | 497 |
| `U_(5,4)` | 580 | 265 |

For these particular bounds, independently recomputing the nearest policy in
the larger graph happens to reproduce all inherited ordered paths: the two
changed-witness counts are `(0,0)`.  This is retained as an honest negative
result, not as a proof that shortest-path selection is stable for another
tower.  Literal copying and full-witness validation remain the definition of
the comparison maps.

This gives literal stable-key subcomplexes.  It does not identify two disks
because their endpoint pairs or cellular boundary vectors happen to agree.

---

## 4. Exact cellular comparison maps

Let `F_i` be the coordinate matrix sending every old `i`-cell to the cell with
the same stable key.  The adjacent matrix shapes are

| inclusion | `F0` | `F1` | `F2` |
|---|---:|---:|---:|
| `U_(4,3) -> U_(5,3)` | `179 x 50` | `522 x 111` | `580 x 83` |
| `U_(5,3) -> U_(5,4)` | `265 x 179` | `770 x 522` | `845 x 580` |

Every column is one positive coordinate vector.  The experiment constructs
the integral cellular matrices independently and verifies

```text
d1_large F1 = F0 d1_small,
d2_large F2 = F1 d2_small
```

for both adjacent maps and the direct first-to-third map.  It also verifies

```text
F_i^(4,3 -> 5,4)
  = F_i^(5,3 -> 5,4) F_i^(4,3 -> 5,3)
```

for `i=0,1,2`.  The signed occurrence boundary of every inherited disk is
literally unchanged after translation.  The comparison constructor also
requires the stronger full witness equality

```text
(branching key, oriented first/second occurrences,
 ordered left/right occurrence paths, common-target term),
```

so equality of an aggregate boundary vector cannot masquerade as literal
persistence of a different chosen disk.

The chain ranks are:

| bound | `rank d1` | `rank d2` |
|---|---:|---:|
| `U_(4,3)` | 49 | 62 |
| `U_(5,3)` | 178 | 344 |
| `U_(5,4)` | 264 | 506 |

All three products `d1 d2` vanish exactly over `Z`.

---

## 5. Old exits that become internal

An exit is keyed exactly as the occurrence edge it will become if its target
enters a later fiber.  Thus promotion is checked by full source, target, rule,
constructor path, and slot—not by evaluation or endpoints alone.

From the 24 `U_(4,3)` exits:

- 18 become internal edges in `U_(5,3)`;
- six remain explicit exits.

Increasing only the constructor bound from `U_(5,3)` to `U_(5,4)` absorbs none
of the 97 earlier exits; all 97 remain exits.  The larger stage also creates
new source objects and hence new exits, explaining its total of 217.

This accounting is part of the finite tower.  It does not imply that an exit
eventually becomes internal in an unbounded system.

---

## 6. Integral homology maps and persistence

Exact Smith calculations give

| bound | `H0` | `H1` | `H2` |
|---|---|---|---|
| `U_(4,3)` | `Z` | `0` | `Z^21` |
| `U_(5,3)` | `Z` | `0` | `Z^236` |
| `U_(5,4)` | `Z` | `0` | `Z^339` |

The experiment stores integral kernel bases of shapes `21 x 83` and
`236 x 580` for the source of each adjacent `H2` map.  Multiplication by `F2`
gives explicit target-cell vectors, and multiplication by the target `d2`
annihilates every image.  Selecting the inherited target coordinates recovers
the original basis matrix literally.  In particular, all 21 Work-44 cycles
remain independent at the final bound.

There are no 3-cells in these complexes, so

```text
H2(X) = ker(d2 : C2 -> C1).
```

The induced `H2` maps are injective because `F2` and `F1` are coordinate
inclusions and

```text
d2_large F2 = F1 d2_small.
```

They are primitive for a similarly concrete reason.  Let `A` be the old-cell
coordinate direct summand of the larger `C2`.  Then

```text
ker(d2_large) intersect A = F2(ker(d2_small)).
```

Therefore the quotient of the larger kernel by the old kernel embeds in the
free group `C2_large/A`; it has no torsion.  Equivalently, every nonzero Smith
factor of each inclusion is one.  The exact integral cokernels are

```text
coker(H2_(4,3) -> H2_(5,3)) = Z^215,
coker(H2_(5,3) -> H2_(5,4)) = Z^103.
```

After extension to any field, the interval summary through the final declared
stage is

| birth | final stage | multiplicity |
|---|---|---:|
| `U_(4,3)` | `U_(5,4)` | 21 |
| `U_(5,3)` | `U_(5,4)` | 215 |
| `U_(5,4)` | `U_(5,4)` | 103 |

There are no `H1` bars.  “No death” means only no death inside these three
2-dimensional stages; Work 50 is precisely where genuine 3-cell boundaries
may be considered.

---

## 7. Two valid join choices

The primary tower gives every new branching the Work-44 nearest deterministic
common descendant.  A second complete tower instead joins both branches at
the unique normal object `x`.  It also inherits all earlier chosen disks
literally.

Both policies have the same stable branching keys, and every path in both is
replayed.  They genuinely differ in their chosen signed boundaries:

| bound | disks | different chosen boundaries |
|---|---:|---:|
| `U_(4,3)` | 83 | 81 |
| `U_(5,3)` | 580 | 578 |
| `U_(5,4)` | 845 | 843 |

Nevertheless both choices give the same stagewise `H1/H2` ranks, inherited
cell counts, and exact cellular chain maps.  This comparison shows that the
census is not silently tied to one enumeration or one join path.  It does not
declare the two individual disks equal or supply 3-dimensional comparisons
between them.

---

## 8. Endpoint and deduplication negative controls

Endpoint-only identity destroys occurrence data before persistence is formed:

| bound | typed edges | endpoint pairs | genuine disks | endpoint-only disks |
|---|---:|---:|---:|---:|
| `U_(4,3)` | 111 | 81 | 83 | 62 |
| `U_(5,3)` | 522 | 362 | 580 | 362 |
| `U_(5,4)` | 770 | 559 | 845 | 559 |

Thus it deletes 30, 160, and 211 typed edges and 21, 218, and 286 genuine
branching disks respectively.  Numeric occurrence labels also change under
the reversed enumeration, while full stable occurrence keys do not.

For the selected nearest-join tower, signed cellular-boundary deduplication
happens not to merge any disk: the boundary-class counts are exactly
83, 580, and 845.  This is retained as an honest negative result, not as
permission to use boundary vectors as cell identities in another fiber.

---

## 9. Deterministic check inventory

Experiment 64 runs 50 fail-fast assertions:

```text
A  bounded census, redex/branching recount, path replay                 8
B  reversed enumeration and stable occurrence identity                 3
C  integral cellular inclusions, functoriality, exit promotion         10
D  exact H1/H2 module, representatives, Smith/barcode data              9
E  independent normal-form join policy                                  5
F  endpoint/boundary/occurrence negative controls                       4
G  malformed bounds/ids, disks, and cross-policy-parent rejection      11
                                                                      --
                                                                      50
```

Reproduction:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work49-pycache \
python -m py_compile apoly/rewrite_tower.py \
  experiments/exp64_rewrite_tower.py
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work49-pycache \
python -u experiments/exp64_rewrite_tower.py
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work49-pycache \
python experiments/exp59_rewrite_fiber.py
```

Observed result:

```text
ALL 50 WORK-49 ASSERTIONS PASSED
ALL 53 WORK-44 ASSERTIONS PASSED
```

---

## 10. Proposed ledger disposition

The existing stable identifier `rewrite.persistent-higher-cells` deliberately
spans Works 49 and 50.  Work 49 should not close it before the occurrence-level
3-cell stage.  The proposed machine/human update is:

```text
status: open
evidence added:
  apoly/rewrite_tower.py
  experiments/exp64_rewrite_tower.py
  work-49.md
permitted wording:
  the named bounded 2-complex tower and its primitive integral H2
  persistence maps are computed exactly; occurrence-level natural
  3-cell classification remains open for Work 50
forbidden wording:
  bounded primitive H2 persistence proves global coherence, FDT,
  contractibility, or supplies the missing 3-cells
```

This preserves the quantifier of the frozen record rather than redefining it
around the completed half of the program.

---

## 11. Independent adversarial review

The independent review was performed after the initial `38/38` implementation
gate.  It found two acceptance-surface defects; neither changed the finite
census or homology result.

1. **Literal-cell validation was weaker than the construction.**  The builder
   really did copy both old paths occurrence-by-occurrence, but the public
   comparison and regression only demanded the same branching key and signed
   cellular boundary.  A different path with the same aggregate boundary
   could therefore have passed that particular acceptance check.  The new
   `stable_cell_witness` includes the oriented first/second occurrences, both
   ordered stable-edge paths, and the common-target term.  Every adjacent and
   composite comparison now rejects a witness change, and reversed enumeration
   checks the same full data.

2. **Malformed public inputs were not fail-closed.**  A one-coordinate bound
   leaked `IndexError`, Boolean coordinates could be coerced as integers, a
   truthy string enabled H2 retention, negative/Boolean edge ids could alias
   Python indices, and a parent built under one join policy could be labeled as
   a child of the other policy.  Bounds, policy names, Boolean switches, stable
   edge/exit ownership, vertex orders, parent nesting, parent-policy agreement,
   and disk/path incidence are now validated before expensive enumeration.
   Eleven negative controls freeze these rejections.

The review then recomputed, rather than inferred, the two induced integral H2
matrices.  For each target it formed an independent integral basis of
`ker(d2_target)`, solved for the included source cycles in that basis, and ran
Smith normal form.  The coordinate matrices had shapes

```text
236 x 21,    339 x 236,
```

every coordinate was integral, and their nonzero Smith diagonals were
respectively 21 and 236 copies of `1`.  This independently confirms the
coordinate-intersection proof of primitive injectivity and the torsion-free
cokernels `Z^215` and `Z^103`.

The reversed order at all three bounds preserves full stable witnesses.  Four
additional seeded permutations of `U_(4,3)` gave the same result.  All 21 old
cycle representatives remain explicit independent cycles at the final bound;
the 18 promoted and six retained first-stage exits are classified by full
occurrence keys.  Source inspection and the `C3=(0,0,0)` control confirm that
no kernel vector is installed as a 3-cell and no coherence, contraction, or
FDT conclusion is smuggled into the result.

As a separate enumeration control, the slower binary-grafting closure from
`apoly.polygraph` independently returned 1,613 classes for `U_(5,3)` and 2,279
for `U_(5,4)`, agreeing with the direct exact-bidegree enumerator.  This
one-off review computation is intentionally not added to every Exp64 run
(approximately 32 and 74 seconds respectively); the frozen stage counts and
the reversed-order re-scan remain in the fail-fast gate.

Final review runs:

```text
exp64: 50/50 PASS
exp59: 53/53 PASS
py_compile: PASS
git diff --check: PASS
```

Disposition: cleared for integration as the exact bounded Work-49 persistence
result.  The combined ledger record remains `open`, exactly as stated in §10,
until Work 50 supplies and reviews genuine natural occurrence-level 3-cells.

---

## 12. Exact nonclaims and Work-50 handoff

Work 49 proves only the declared finite tower.  In particular:

- a bounded tower is not an unrestricted evaluation-fiber classification;
- finite acyclicity is not global termination;
- internal branching joins are not an AC critical-unifier completeness proof;
- zero `H1` is not a nonabelian or contractibility theorem at the larger bounds;
- persistent `H2` classes are identities among selected relations, not
  automatically natural 3-cells;
- two valid join policies with the same ranks are not canonically equivalent;
- primitive inclusions through `U_(5,4)` do not imply eventual stability;
- no local-system classification, pseudonaturality, global coherence, or FDT
  result is claimed.

Work 50 may consume the retained occurrence paths and the explicit 21 old
cycle representatives.  It must build genuine spherical occurrence diagrams
before calling any filler a 3-cell.
