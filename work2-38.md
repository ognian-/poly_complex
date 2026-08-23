# Work 2-38 — Dual-guided normalization and the two-birth orbit

Status: complete.  Thirty-seventh implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6** and **P12(v)**; execution of the
recommendation in `work2-37.md` §7).  Every Work-2-37 birth-aware boundary
was evaluated against the 315 explicit rooted dual cocycles, a deterministic
maximal independent replay-backed family was attached, and the complete
declared two-birth descendant orbit was reconstructed.  No global theorem is
claimed: the candidate family spans only 16 of the 315 old quotient
directions, leaves 299 explicit survivors, and introduces exactly as many
new graph cycles as independent boundaries; total expanded `H1` therefore
remains rank 315, while the recursive template has only been checked through
two birth generations.

Date: 2026-08-23

Artifacts:

- `apoly/graded_dual_normalization.py` — structural candidate reconstruction,
  complete dual evaluation, deterministic basis selection, enlarged chain
  calculation, explicit survivor and two-birth orbit certificate;
- `experiments/exp237_graded_dual_normalization.py` — deterministic fail-fast
  regression gates;
- `experiments/review237_probe.py` — independent structural-boundary,
  normalization-rank and two-birth replay audit;
- `work2-38.md` (this log);
- `theorem-ledger.json` — one additive computed row,
  `homology.graded-dual-normalization` (143 records total).

The complete certificate digest is
`13972cc9328e3e36b8794b1e51607163e2781c86319d6e4364f13afbe6bdb3fc`.

---

## 0. Executed scope and verdict

This work executes all four items recommended by Work 2-37 while preserving
two ranks that must not be conflated.

1. All 90,846 existing root-forward polygon boundaries were retained as
   zero-evaluation controls.  All 1,728 oriented presentations of the 864
   first birth-aware schemas were rebuilt as literal structural edge cycles
   and evaluated against all 315 Work-2-37 dual cocycles.
2. Deterministic `F_2` elimination selected a minimum-cardinality basis for
   the measured candidate evaluation span.  A first surviving rooted class
   and a dual combination annihilating every candidate were retained if the
   span was proper.
3. Only those independent candidate cells were attached.  Their actual new
   path edges and carrier vertices were unioned with the complete immediate
   oriented skeleton before recomputing graph-cycle rank, boundary rank,
   `H1`, the 2-boundary kernel and necessary 3-cells.
4. The Work-2-37 template was shifted to a source already containing two
   births.  A fresh provenance-only depth-two search selected it again, and
   all 10,368 semantic presentations on all 1,728 two-birth sources replayed.

The result separates **old-quotient rank killed** from **total finite-cut H1
after adding new paths**.  A candidate 2-cell can evaluate nontrivially on an
old class yet introduce graph cycles through the path edges needed to state
its boundary.  The complete chain calculation below measures both effects.

The finite boundary is:

```text
one named labelled 3x3 torus over F_2
the complete Work-2-37 immediate oriented skeleton and 2/3-cells
all 864 first-birth geometric schemas x two edge orientations
the fixed divergent labels 0000/0001
only a deterministic independent candidate subfamily attached
all 288 stellar roots x three first child faces x two source labels
    x three second child faces x two local edge orientations
residual depth at most two; exact selected-face support
source returns and adjacent provenance backtracks excluded
old ids and pre-existing births fixed by local endpoint maps
```

## 1. Complete first-birth candidate inventory

### 1.1 Structural boundaries before evaluation

The Work-2-37 template has branch residual depths `(1,2)`.  Including the
two divergent initial moves, its boundary contains five directed structural
edges.  Both branches are rebuilt from guarded arithmetic constructors.  The
common endpoint is compared by complete labelled carrier structure modulo
birth numbering; the endpoint map fixes the ten source vertices and swaps
the two later births.

Transport over every stellar root, each of its three child faces and both
orientations gives:

```text
geometric first-birth schemas                                  864
oriented candidate presentations                             1,728
boundary edge support per candidate                              5
distinct / duplicate / zero structural boundaries   1,728 / 0 / 0
identity / birth-permuting endpoint maps              0 / 1,728
```

The structural boundary-stream digest is
`c2993e7c4c7e5a41faa06ea8357bbcb76c4930260cc51cfce4ff0d2193a2cb4c`.

### 1.2 Dual evaluation convention

The 315 Work-2-37 cocycles are read in their sealed sorted-edge coordinate
order.  They already annihilate all 90,846 root-forward polygons.  They are
extended to the immediate oriented graph by copying each root-edge value to
its inverse and assigning zero to each new leaf edge.  This annihilates every
backtrack and whiskered inverse/other cell.

For deeper edges appearing for the first time in a birth-aware path, the
extension uses value zero.  This is a declared gauge extension: those edges
occur in none of the older 2-cell boundaries.  Every candidate evaluation is
then the XOR of the 315-bit values on its five structural boundary edges.

`Phi_M`, total defect and digests never select a meeting or evaluation;
graded equality is checked only after structural replay.

## 2. Dual rank and selected normalization family

### 2.1 Complete evaluation census

The candidate evaluation result is:

```text
zero / nonzero candidate evaluations                   288 / 1,440
distinct 315-bit evaluation vectors                            17
evaluation support profile                         0:288, 2:1,440
evaluation-vector multiplicity profile      90:16 vectors, 288:1 vector
orientation-equal / orientation-different schemas       864 / 0
rank of candidate evaluation span                         16 / 315
old quotient survivor rank                                    299
```

Ranks after quotienting by labelled provenance are:

```text
per root label                           0000:0; each other label:16
per root face                     two faces:0; remaining 16 faces:1
per stellar root descriptor                       rank 0:48, rank 1:240
```

The complete evaluation stream digest is
`d8b128519adfec45e89c12dc453be9897c44d4192de68abab70c41cea2a719f1`.

### 2.2 Minimum independent family and explicit survivor

Rows are processed in semantic order `(root index, child edge,
orientation)`.  Highest-bit elimination selects exactly one row per new
pivot.  Because every spanning family of a rank-`r` vector space has at
least `r` elements, this is a minimum-cardinality replayable basis of the
measured evaluation span.

```text
selected cells / selected evaluation rank                    16 / 16
selected candidate indices          198, 294, 390, 486, 582, 678, 774,
                                    870, 966, 1062, 1158, 1254, 1350,
                                    1446, 1542, 1638
selected-evaluation digest
  8ce9eca9080438c855f88a00f46bf1b72f108e235be8ab5006307d1b264b2f6c
full F_2^315 span                                             false
```

If the span is proper, the first nonpivot Work-2-37 basis class supplies an
explicit quotient survivor.  Triangular nullspace solving also constructs a
combination of the 315 dual cocycles that annihilates every candidate and
pairs nontrivially with that survivor:

```text
first survivor class index                                      0
first survivor class digest
  3f9dfefa00d4db9db642d09f20b3fd5bd8501e5750e6a52005a992faf23086ea
annihilating dual-index support                                (0,)
annihilator digest
  d0bca111f8628137adc4c16f123496dcdd1d590d06cb5d9acd68b39fe656fb97
```

This is evidence about the complete declared first-birth family, not an
obstruction to other possible normalization cells.

## 3. Chain complex after attaching the selected cells

### 3.1 The path-skeleton cost is measured explicitly

The selected cells cannot be attached using only aggregate evaluation
vectors.  Every retained branch is replayed and all of its structural edges
and vertices are adjoined to the Work-2-37 oriented graph.

```text
old oriented V / E / graph-cycle rank          61,786 / 143,982 / 82,197
selected new vertices / edges                              32 / 48
expanded V / E                                  61,818 / 144,030
expanded graph-cycle rank                                  82,213
graph-cycle increment                                          16
```

The expanded structural-edge digest is
`88d8a8e63bedb620c4fe675ef24e072f96f0120f9ea61d07daa1e6e0da5580f5`.

### 3.2 Boundary and homology ranks

The selected evaluation vectors are independent modulo the old boundary
space, so every retained 2-cell raises `rank(partial_2)` by one.  The exact
chain ranks are:

```text
old / selected / total C2 rows              199,413 / 16 / 199,429
old / new rank(partial_2)                       81,882 / 81,898
old-quotient survivor rank                                  299
expanded graph-cycle rank                                82,213
expanded H1 rank                                          315
kernel(partial_2) rank                                117,531
```

The selected-boundary digest is
`d847507fb343c76e716384b7288cd58176c12ab331c7044496477551be2c786a`.

### 3.3 Higher relations

Because only an independent evaluation basis is attached, the new cells add
no dependency modulo the old boundary space.  The higher accounting is:

```text
old / new / total C3 generators             117,531 / 0 / 117,531
rank(partial_3)                                         117,531
postcompletion H2 / H3                                  0 / 0
```

Higher cells still cannot change `H1`.

## 4. Complete two-birth descendant test

### 4.1 Representative search

Start with the Work-2-37 representative root refinement and its 0000 branch,
so the new source has eleven vertices and two births, 9 and 10.  On child
face `(0,1,10)`, compare fresh stellar labels 0000 and 0001.  A complete
provenance-only search with exact support `(0,1,10)` gives:

```text
branch path counts by residual depth                 1, 48, 3,936 each
first (sum depth,max depth) score                              (3,2)
minimal depth-pair strata                           (1,2):3, (2,1):3
minimal endpoint strata / raw path pairs                       6 / 12
```

The selected template is exactly Work 2-37 shifted by one birth generation:

```text
A residuals: 1-3 on (0,1,11), label 0001
B residuals: 1-3 on (0,10,11), label 0000; 2-2 on (10,11)
```

Thus `recursively_shifted_template = true`; this was measured by fresh
search, not assumed.  The search digest is
`3a1e18b63052e35e7fbec6a305c994d4b694c78a8596affcbb45bd038aca1fcf`.

### 4.2 Full labelled two-birth orbit

The complete orbit contains:

```text
stellar root descendants                                     288
first child faces per root                                      3
source labels per first face (0000,0001)                         2
distinct two-birth sources                       288 x 3 x 2 = 1,728
second child faces per source                                    3
geometric second-generation schemas                1,728 x 3 = 5,184
local edge orientations per schema                                2
oriented presentations                            5,184 x 2 = 10,368
closed / failed presentations                         10,368 / 0
identity / birth-permuting endpoint maps               0 / 10,368
root-label profile                              all 16 labels x 648
source-label profile                           0000:5,184, 0001:5,184
```

Every endpoint map fixes all eleven source vertices and swaps the two new
births.  Every final `Phi_M` equality is replayed.  The orbit digest is
`93204af8ab4e7cc4e27388c325783b27e9e7d08c1203d023eb0f08fef3adbfcd`;
the complete two-birth audit digest is
`340eebdf26db327861ae6b7339d3843ffdc21a3c7625abb4e134f2a517838766`.

This is strong evidence for a birth-relative recursive template.  It is not
an induction: only generations one and two, one label pair and the declared
depth/support cut have been exhaustively checked.

## 5. What this says about a global theorem

Four points sharpen the route toward a global theorem.

First, the present stellar child-face orbit sees a very small quotient.  Its
1,728 boundaries give only sixteen nonzero weight-two evaluation vectors,
each repeated ninety times.  The 288 zero evaluations are the 48 rank-zero
root descriptors: those with root label 0000 or with one of the two
rank-zero root faces.  Reversing the local edge orientation never changes an
evaluation.  Per-face rank is at most one and per-root-descriptor rank is at
most one.  Thus this family detects sixteen label/face directions rather
than the 315 rooted directions suggested by its raw presentation count.

Second, the proper span is constructive rather than a dimension count.  The
first Work-2-37 class, index 0, survives, and dual cocycle 0 by itself
annihilates all 1,728 candidates while pairing nontrivially with that class.
The remaining 299-dimensional quotient must therefore be analyzed and
targeted by genuinely different cell families.

Third, killing sixteen directions of the old quotient did not lower total
finite-cut `H1`: the paths needed to state the sixteen selected cells add 32
vertices, 48 edges and hence sixteen graph cycles.  Boundary rank and graph
cycle rank both rise by sixteen, leaving `H1=315`.  This is a measured
**rank relocation**, not a homological completion.  Future cells must be
cycle-neutral or include companion contractions for their new path skeleton.

Fourth, the same local residual template is selected by a fresh search one
birth generation later and closes over the complete declared second-
generation orbit.  This makes a link-relative inductive lemma plausible.
It does not yet prove such a lemma, cover other label pairs or connect that
local recursion to the 299 surviving dual directions.

There is no global coherent-groupoid, confluence, termination, normal-form
or Church-Rosser theorem.

## 6. Verification

### 6.1 Cold certificate

The full constructor was run cold.  It reconstructed the pinned semantic
parents, the complete structural graph and all 315 Work-2-37 duals; rebuilt
the immediate oriented skeleton; evaluated all 1,728 candidates; attached
the independent family; and replayed all 10,368 two-birth presentations.
Runtime was `4,509.317` seconds.  Resident memory was externally sampled at
`8,541,244 KiB` (about 8.15 GiB) during the retained structural-coordinate
phase; this is not a
measured maximum.

### 6.2 Fail-fast experiment

```text
$ python experiments/exp237_graded_dual_normalization.py
PASS: 34 graded dual-normalization gates
```

### 6.3 Independent review

`experiments/review237_probe.py` does not call the Work-2-38 certificate.  It
independently reconstructs every five-edge candidate boundary, checks the
published normalization rank identities and reruns the representative and
complete two-birth orbit.

```text
$ python experiments/review237_probe.py
PASS: 12 independent findings
```

## 7. Scope boundary

This certificate does not claim:

- that the first-birth candidate family exhausts possible normalization
  cells or globally obstructs completion;
- that killing directions in the old quotient automatically kills total
  `H1` after adjoining the paths used by those cells;
- an inductive descendant-reduction theorem from two checked generations;
- coverage of other fresh-label pairs, arbitrary supports or unbounded
  residual depth;
- confluence, termination, a normal form, Church-Rosser or global coherent
  completion;
- any result beyond `F_2` and the named labelled 3x3 torus;
- invariance or repair of `Phi_M`;
- merger with the separate integral lineage, or extension to other
  manifolds, covers, embeddings, dimension three, recovery or succinctness.

## 8. Recommended next scope

Execute a **survivor-directed, cycle-neutral normalization search**.

1. Express the 299-dimensional survivor quotient and its annihilating duals
   in root-incidence coordinates, then quotient the supports by the 108 torus
   automorphisms.  This should identify which sectors are rootless,
   flip-supported, stellar/flip or missed zero-label stellar sectors.
2. Enumerate the smallest structurally new peak families in those sectors,
   beginning with flip-supported forward/forward descendants and alternative
   fresh-label pairs.  Evaluate candidates directly against the reduced 299
   duals and select only measured independent gains.
3. Track `Delta rank(partial_2)` against `Delta(E-V+components)` during
   selection.  Prefer boundaries already in the expanded skeleton; otherwise
   construct replay-backed companion contractions for introduced path cycles.
   The acceptance criterion is a strict decrease in total expanded `H1`, not
   merely old-quotient rank.
4. In parallel with that finite search, formulate the observed shifted
   birth template as a link-relative statement and test generation three and
   all fresh-label pairs.  Promote it to induction only after the guarded
   move menus and endpoint maps are shown to transport uniformly.

A global theorem remains conditional on total expanded `H1` reaching zero,
cycle-neutral higher attachments, and an inductive descendant-orbit closure;
none follows from the present sixteen-dimensional success alone.
