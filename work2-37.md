# Work 2-37 — Oriented completion and the first birth-aware diamond

Status: complete.  Thirty-sixth implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6** and **P12(v)**; execution of the
recommendation in `work2-36.md` §8).  The 315 surviving rooted first-homology
classes now have explicit graph-cycle representatives and literally dual
cocycles.  The presentation was enlarged by every immediate root inverse,
backtrack and whiskered inverse/other cell, and the first birth-supported
forward/forward schema was searched and closed over its complete stellar
orbit.  No global theorem is claimed: the oriented enlargement still has
`H1` rank 315, and one closed immediate-descendant orbit is not an inductive
reduction for arbitrary later descendants.

Date: 2026-08-22

Artifacts:

- `apoly/graded_oriented_completion.py` — explicit rooted `H1` cycles and
  dual cocycles, oriented chain extension, complete birth-aware local search
  and semantic-orbit replay;
- `apoly/graded_rooted_coherence.py` — value-preserving private diagnostic
  hook exposing the exact structural edge coordinates and deterministic
  spanning forest to the downstream calculation;
- `experiments/exp236_graded_oriented_completion.py` — 30 deterministic
  fail-fast regression gates;
- `experiments/review236_probe.py` — independent oriented census, rank
  reconstruction, local search and 1,728-presentation template replay;
- `work2-37.md` (this log);
- `theorem-ledger.json` — one additive computed row,
  `homology.graded-oriented-completion` (142 records total).

The complete certificate digest is
`af78bc0a0dd2c6803ca10bd76aba4aece0c6ad6c7d1b73bdc771a630964e00c0`.
Its reconstructed rooted-complex, `H1`-diagnosis, oriented-completion and
birth-join component digests are respectively
`66c350c6e0455281bd6cd6046f813a1a44bb46078840adcd6fd9cdaecd994584`,
`8cb625c7f79d793964108b26e1c9a22ea56e5a7c31c0566c563c621d145bae80`,
`9e631a53bae9c35a0295881a11e7d721126f48efedb5832cb652d7242c303005`
and `c9c2624634506a933b9ef9f2c2a89f9c16cf6350a66a84228228c18c38f2a5ff`.

---

## 0. Executed scope and verdict

This work executes every item recommended by Work 2-36, with a sharp mixed
verdict.

1. A deterministic spanning tree of the complete 60,922-vertex structural
   graph was selected.  Projecting all polygon boundaries to the 81,882
   chord coordinates gives 81,567 pivots and 315 free chords.  Each free
   chord was expanded through its unique tree path to a literal graph cycle.
2. Triangular back-substitution assigns every chord a 315-bit evaluation
   vector.  Reading its columns produces 315 explicit edge-coordinate
   cocycles.  All 90,846 polygon boundaries evaluate to zero simultaneously,
   and their pairing with the 315 fundamental cycles is the identity.
3. All 315 immediate inverse edges, 315 inverse/root backtrack cells and
   108,252 whiskered inverse/other cells were added.  The full oriented graph
   and boundary ranks were recomputed, including the 864 other moves absent
   from the earlier root-forward edge inventory.
4. The recorded birth-supported peak was searched without using `Phi_M` as
   an endpoint selector.  Its first exact-support meeting has residual-depth
   score `(sum,max)=(3,2)`.  One selected `(1,2)` template closes for every
   stellar root label, every birth-adjacent child face and both local edge
   orientations: 1,728/1,728 presentations.

The two Work-2-36 obstructions therefore separate cleanly.  The concrete
descendant schema was a bounded transport escape, not a nonconfluence
witness, and it now has a uniform local diamond.  Conversely, adding all
inverse/backtrack structure does **not** kill any of the 315 rooted homology
classes.  They are now explicit witnesses that the present 2-cell family is
still incomplete.

The finite boundary is:

```text
one named labelled 3x3 torus over F_2
the complete Work-2-36 semantic root-forward complex
one inverse edge and one backtrack cell for each of 315 root moves
all 108,252 immediate-descendant whiskered inverse/other cells
the recorded birth-supported label pair 0000/0001
exact old support (0,1,9), residual depth at most two
all 288 stellar descendants x three child faces x two edge orientations
birth permutations only in endpoint provenance; every old id fixed
```

## 1. Explicit diagnosis of the 315 rooted classes

### 1.1 Deterministic edge coordinates

Work 2-36 established the assembled graph and boundary ranks but did not
retain a basis for the quotient `ker(partial_1)/im(partial_2)`.  This work
replays the same 143,352 rooted paths and uses the same structural equality:
complete labelled carriers fix old ids and quotient only birth numbering;
directed actions jointly normalize before/after carrier, descriptor and
defect.  Certificate digests remain seals and never incidence keys.

Processing the sorted structural edges with union/find selects 60,921 tree
edges.  The remaining 81,882 chords are a basis of the graph cycle space.
Every polygon is a cycle, so restriction to chord coordinates is injective
on the graph cycle space and preserves the measured polygon rank:

```text
graph vertices                                           60,922
tree edges                                               60,921
chord / graph-cycle coordinates                          81,882
polygon chord pivots                                     81,567
free chord coordinates / H1 classes                         315
```

The chord-boundary digest is
`fd715ea03e8e9cfef95675f3ef935fb2a4719164a62e68d996639e4c035ee695`
and the exact edge coordinate digest remains
`3f5908e802f03c5e5a60bbcdc0fa9f33b1a95032787bbdcd416b6c317ed9ea4c`.

### 1.2 Literal cycles and dual cocycles

For every free chord, its endpoints are joined along the unique tree path;
the chord plus that path is retained as an explicit sorted tuple of edge
indices.  For duals, each free coordinate is assigned one standard basis
bit.  Pivot coordinates are solved in ascending order from the triangular
polygon equations.  Thus every chord carries a 315-bit vector, and the
support of bit `j` is the explicit cocycle dual to cycle `j`.

The cycle support profile is:

```text
cycle edges    2    4    6
classes       12  267   36
```

The dual-cocycle support profile is:

```text
dual edges   20  24  349 353 355 356 358 359 360 362 363 381 395 397
classes       4  32   16  32  16  16  32  32  32  48  32   1   1   1

dual edges  413 451 453 487 519 553 587 589 591 603 1365 6371
classes       1   1   1   1   1   2   6   3   1   1    1    1
```

All 90,846 polygon rows evaluate to the zero 315-bit vector.  The pairing
matrix against the free-chord fundamental cycles is literally `I_315`, so
both families have rank 315.  The sealed explicit-basis digest is
`288d8093bc6353a8d5d6f5361f74ea83d301af0c759c847d137226162e6f7913`.

### 1.3 The numerical coincidence with 315 root moves is false structure

The requested quotient by root kind, descriptor support and exact labelled
root provenance gives:

```text
root-edge count per selected cycle       0:12, 2:303
root-kind signatures                     empty:12; stellar/flip:288; flip/flip:15
distinct descriptor-support counts       0:12, 2:303
distinct exact root signatures           304
root descriptors occurring in signatures 304 / 315
cycles containing exactly one root edge  0
cycles with even root incidence          315 / 315
```

Consequently `canonical_one_per_root_descriptor = false`.  This
is not merely a failed naming convention: every graph cycle has even
incidence at the common root vertex, so no literal cycle can contain exactly
one of its 315 outgoing root edges.  The equality `dim H1 = 315` therefore
does not canonically identify the selected classes with the 315 forward
descriptors.

In this deterministic basis, the 303 root-bearing cycles split into 288
stellar/flip comparisons and 15 flip/flip comparisons; the remaining 12
cycles are root-free and have length two.  That profile suggests where
missing comparison cells may live, but it is not promoted to an invariant
classification: a different spanning tree can change the representatives.
The rank of the dual evaluation vectors, rather than these basis-family
names, is the basis-independent test of whether proposed new boundaries
reduce the measured quotient.

## 2. Complete immediate oriented enlargement

### 2.1 New edges and vertices

Every immediate descendant has exactly one inverse.  All 315 inverse edges
are structurally new.  Of the 108,252 noninverse other-move occurrences,
107,388 already occur as residual edges of Work-2-33/34/35 paths.  Exactly
864 are new: on each of the 288 stellar descendants, the three child faces
carry the same stellar label as the root move.  These are the repeated
self-labelled refinements that cannot arise from a pair of *distinct* root
descriptors.  Their 864 endpoints and 864 directed edges are all distinct,
so they attach as leaves and add no graph cycles.

```text
old V / E / graph-cycle rank                 60,922 / 142,803 / 81,882
new inverse edges                                                   315
old / new other-edge occurrences                       107,388 / 864
distinct new other edges / vertices                         864 / 864
expanded V / E / components                       61,786 / 143,982 / 1
expanded graph-cycle rank                                      82,197
```

The expanded structural-edge digest is
`bf4cd53a6118894b045507d29a5c41b74a3331dac799ead97bc9beb07df7bd4f`.

### 2.2 Boundary rank and surviving H1

The inverse/root backtrack boundary consists of its unique new inverse edge
plus the corresponding old root edge.  The 315 such rows are independent of
one another and of the old boundary space.  In every whiskered mixed cell,
the direct other edge cancels its structurally identical replay after
inverse/root, leaving exactly its root backtrack boundary.  Hence all 108,252
mixed rows are parallel copies of the appropriate new backtrack row.

```text
old polygon cells                                        90,846
backtrack cells                                              315
whiskered inverse/other cells                            108,252
total C2 rows                                            199,413

distinct / duplicate / zero boundaries          91,161 / 108,252 / 0
rank(partial_2)                                          81,882
expanded graph-cycle rank                                82,197
H1 rank                                                     315
kernel(partial_2) rank                                  117,531
```

Thus adding a generator and a relation together for each inverse creates
315 graph cycles and fills those same 315 cycles; it cannot affect the old
quotient.  The explicit duals extend over each inverse by copying their value
on the corresponding root edge, and vanish on the new leaf edges.  The
inverse-support addition profile is `0:36, 1:278, 11:1`; all 315
extended duals remain valid and dual to the old representatives.

The backtrack-boundary digest is
`d723b554817b817d457c0b21aa45146044333de756ccb9c3e48e69d9490c1dee`;
the complete mixed-parallel relation digest is
`23baef73e9042d4fd55c20b3b6a8a0b2f597c1eb11f880a8e9b1bffc1bb09258`.

### 2.3 Necessary new 3-cells

The oriented kernel splits with an explicit independent basis:

- the 9,279 Work-2-36 relations among old polygon coordinates;
- for each of 108,252 mixed cells, the two-term relation consisting of that
  cell plus its matching backtrack cell.

Each new relation has a private mixed-cell coordinate, so the combined
117,531 rows are independent.  Attaching one 3-cell per row gives:

```text
C3 generators / rank(partial_3)                117,531 / 117,531
postcompletion H2 rank                                         0
postcompletion H3 rank                                         0
postcompletion H1 rank                                       315
```

The higher completion is exact for this enlarged finite presentation, but
3-cells cannot repair its first homology.

## 3. The first birth-supported descendant diamond

### 3.1 Complete local search independent of Phi selection

The representative is the Work-2-36 escape:

```text
root:       1-3 on (0,1,3), label 0000, creating birth 9
branch A:   1-3 on (0,1,9), label 0000, creating birth 10
branch B:   1-3 on (0,1,9), label 0001, creating birth 10
```

From each branch, the search enumerates all guarded residual paths of depths
zero, one and two whose old support is contained in `(0,1,9)`.  Source
returns and adjacent provenance-node backtracks are excluded exactly as in
Work 2-35.  Endpoint selection uses complete labelled carrier provenance
only; neither `Phi_M`, total defect nor a digest is a meeting selector.

```text
branch A path counts by residual depth                 1, 48, 3,936
branch B path counts by residual depth                 1, 48, 3,936
first (sum depth,max depth) score                              (3,2)
minimal depth-pair strata                           (1,2):3, (2,1):3
minimal endpoint strata / raw path pairs                       6 / 12
one-ring escalation used                                         no
```

The deterministic selected template is:

```text
A residuals: 1-3 on (0,1,10), label 0001
B residuals: 1-3 on (0,9,10), label 0000; 2-2 on (9,10)
```

Full replay then checks, rather than selects by, graded data.  Both branches
end at `Phi_M=(1,0,0,0)` and the endpoint map fixes vertices `0..9` while
swapping births 10 and 11:

```text
(0,1,2,3,4,5,6,7,8,9,11,10).
```

The representative search digest is
`794fa6b68902b63f4b1a9bc1548f9850729ea000d31b021cbaa172e0d91d6cc8`.

### 3.2 Complete stellar orbit

The 108 torus automorphisms transport the standard root face and selected
child edge to every stellar root face and each of its three child faces.
For each geometric schema both orientations of the child edge are retained;
the two presentations choose the two corresponding minimal endpoints.

```text
stellar immediate descendants                                  288
birth-adjacent geometric schemas                         288 x 3 = 864
oriented template presentations                          864 x 2 = 1,728
closed / failed presentations                              1,728 / 0
identity / birth-permuting endpoint maps                    0 / 1,728
root-label profile                              all 16 labels x 108
```

Every transported presentation is reconstructed with guarded move
certificates, complete labelled endpoint provenance, equal final `Phi_M` and
an explicit endpoint birth map.  The orbit digest is
`ea9c2c2900bf7d1fab3d10be3741a52190f3cd2dd229d7b6efff501b067bf971`.

This resolves the exact Work-2-36 escape and supplies a strong candidate
local birth-aware relation.  It does **not** prove that every later
descendant peak reduces to this orbit.

## 4. Verification

### 4.1 Cold certificate

The complete constructor was executed cold on the shared host.  It rebuilt
and pinned all Work-2-33/34/35 semantic parents, replayed the entire structural
assembly, extracted every explicit cycle/cocycle coordinate, replayed all
oriented cells and ran the full birth-template orbit.  Runtime was
`4,879.988` seconds.  The run was externally sampled near 8.5 GiB resident
during simultaneous retention of the structural graph, explicit duals and
expanded oriented edge sets; this is a sample, not a measured maximum.

### 4.2 Fail-fast experiment

```text
$ python experiments/exp236_graded_oriented_completion.py
PASS: 30 graded oriented-completion gates
```

### 4.3 Independent review

`experiments/review236_probe.py` does not call the Work-2-37 certificate.  It
independently:

1. rebuilds all 315 descendant menus, inverses and 108,252 mixed
   occurrences;
2. isolates the 864 distinct self-labelled child-face moves and endpoints;
3. recomputes the complete oriented graph/boundary/kernel rank algebra;
4. reruns the provenance-only depth-two representative search;
5. transports the selected template through all 1,728 presentations.

```text
$ python experiments/review236_probe.py
PASS: 10 independent findings
```

## 5. What this says about a global theorem

This work gives one positive structural insight and one definitive finite
negative result.

The positive insight is **template stability under new births**.  The first
root-transport escape is governed by a single exact-support diamond of
residual depths `(1,2)`, uniform over all root geometries, all sixteen labels
and both local orientations.  This is evidence that a global descendant
argument should use birth-relative link templates rather than keep enlarging
root-only residual depth.

The negative result is **backtracks do not solve rooted homology**.  The
complete immediate oriented groupoid structure leaves `H1=315`, witnessed by
315 explicit cycles and dual cocycles.  Any global coherent presentation
must therefore add genuinely new forward/forward or normalization 2-cells
whose boundaries pair nontrivially with these duals.  More inverse whiskers
and higher 3-cells alone cannot do so.

There is still no global theorem.  The current result is finite evidence on
one named torus, and the surviving duals give a concrete falsification screen
for the next proposed cell family.

## 6. Scope boundary

This certificate does not claim:

- that the explicit 315 classes obstruct every possible completion;
- that their deterministic basis is canonical independently of edge order;
- one homology class per forward root descriptor;
- a finite descendant-reduction lemma beyond the one enumerated birth orbit;
- confluence, termination, a normal form, Church-Rosser, or a global coherent
  groupoid presentation;
- any result beyond `F_2` and the named labelled 3x3 torus;
- invariance or repair of `Phi_M`;
- merger with the separate integral lineage, or extension to other
  manifolds, covers, embeddings, dimension three, recovery or succinctness.

## 7. Recommended next scope

The next logical cut is a **dual-guided rooted normalization layer plus a
second-generation birth test**:

1. evaluate every already-known and newly found birth-aware forward/forward
   boundary against the 315 explicit dual cocycles, quotient the nonzero
   evaluation vectors by root geometry/label provenance, and solve a minimum
   replayable set-cover/basis problem for cells whose evaluations span
   `F_2^315`;
2. attach only the selected replay-backed normalization cells, recompute
   `H1` and the enlarged 2-boundary kernel, and add explicit 3-cells for its
   new dependencies;
3. take the current `(1,2)` birth template one generation deeper: enumerate
   peaks whose source already contains two births, classify whether their
   local links transport to the same template or require finitely many new
   templates, and retain the first survivor if the bounded orbit does not
   close;
4. formulate a finite descendant-reduction lemma only if the normalization
   boundaries kill all 315 dual evaluations and the two-birth orbit closes.

This scope uses the new duals as an exact progress meter.  A candidate family
that evaluates trivially on their span cannot reduce the measured `H1`, no
matter how many higher relations it supplies.
