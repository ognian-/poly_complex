# Work 2-44 — Certified Tietze collapse and finite simple connectivity

Status: complete.  Forty-third implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6** and **P12(v)**; execution of the
recommendation in `work2-43.md` §9).  The complete 199,728-relator signed
maximal-tree presentation of the completed finite named torus is now
materialized.  Its oriented enlargement machine-collapses to the rooted
core, and a replayable elementary Tietze trace then eliminates all 81,882
rooted generators.  Thus the completed finite named-torus two-complex has
trivial fundamental group and is simply connected.  The seven-schema
relative derivation and arbitrary-descendant reduction remain open, so no
global theorem is claimed.

Date: 2026-08-24

Artifacts:

- `apoly/graded_tietze_reduction.py` — complete oriented word stream,
  signed inverse/leaf collapse, replayable rooted Tietze reduction,
  abelianization and finite-target audits;
- `experiments/exp243_graded_tietze_reduction.py` — 86 fail-fast regression
  gates;
- `experiments/review243_probe.py` — independent presentation arithmetic
  and theorem-boundary probe;
- `work2-44.md` (this log);
- `theorem-ledger.json` — additive proved row
  `topology.graded-tietze-simple-connectivity` (149 records total).

The complete certificate digest is
`461a7a0bbaa7962b805ad74ff69376916684b8ae66558895d438dbdb11e83254`.

---

## 0. Executed scope and verdict

This work executes the nonabelian part of the next scope proposed in Work
2-43.

1. It reconstructs every signed maximal-tree word in the full oriented
   presentation: old polygons, inverse backtracks, whiskered mixed cells,
   and the Work-2-41/42/43 completion cells.
2. It checks every whiskered branch structurally, including carriers,
   endpoints, directed edge keys and defects.
3. It adjoins the 864 new leaf edges to the rooted tree and treats all 315
   inverse edges as new chord generators.
4. It eliminates each inverse generator using its exact signed backtrack
   word and replays that substitution through all 108,252 whiskered words.
5. It simplifies the rooted presentation only with current singleton words
   and current length-two words on two distinct generators.  Every pivot is
   retained in a deterministic trace and replayed from scratch.
6. It computes the consequences for integral and prime-field
   abelianization and checks the bounded targets `S3`, `D8`, `Q8` and `A4`.

The decisive result is

```text
oriented generators / relators                       82,197 / 199,728
oriented inverse-generator eliminations                          315
rooted generators / relators                         81,882 / 91,161
rooted singleton / two-generator pivots              61,779 / 20,103
surviving rooted generators / relators                         0 / 0
finite named-torus fundamental group                         trivial
finite named-torus simple connectivity                         proved
```

This resolves the nonabelian uncertainty left by Work 2-43 for the finite
named-torus completion.  It does not turn the finite calculation into a
local or global coherence theorem.

## 1. Complete oriented signed presentation

### 1.1 Graph and maximal tree

The exact Work-2-37 oriented skeleton is rebuilt from the current
constructors:

```text
vertices                                                     61,786
edges                                                        143,982
components                                                        1
extended maximal-tree edges                                  61,785
rooted chord generators                                      81,882
new inverse chord generators                                    315
oriented graph-cycle generators                              82,197
new leaf edge/vertex pairs                                       864
```

The extended tree is the old rooted tree plus all 864 distinct new-other
leaf edges.  Every inverse edge lies outside it.  Consequently the rooted
generator numbers `1,...,81882` remain unchanged and inverse generator `i`
has number `81882+i`.

Only 37 of the 315 old forward root edges lie in the deterministic rooted
tree.  This corrects an over-strong provisional guard in the first cold
pass: an inverse/backtrack Tietze pair need not be a singleton word.  It
only needs its private inverse generator to occur exactly once.

### 1.2 Every two-cell word

The full two-cell census is now a literal signed-word stream:

```text
old polygon relators                                         90,846
inverse/root backtrack relators                                 315
whiskered inverse/root/other relators                       108,252
Work-2-41 / 42 / 43 relators                           267 / 37 / 11
total relators                                              199,728
```

The rooted and oriented-only profiles are

```text
family                    length 1       length 2
rooted retained              1,178         12,769
backtrack                       37            278
whiskered                   12,644         95,608
```

The complete cyclically reduced profile is

```text
word length          1         2         3         4         5       6
relators         13,859   108,655    42,510    19,986    13,463   1,255
```

It exhausts all 199,728 cells.  No word is empty before the corresponding
Tietze substitution, and the maximum length remains six.

Every one of the 108,252 mixed cells is rebuilt from the direct other edge
and the inverse/root/replayed-other detour.  The replayed endpoint, edge and
four-bit defect equal the direct data exactly.  Hence the common other tail
cancels as a word, not merely after abelianization.

The complete oriented word-stream digest is
`d7eab06a20f4e53091dc6c86e94a8079cc76d965171945ef68a6036b0b3e392e`;
the oriented audit digest is
`cc42265c774b4129c640be21e84943369b02bce4b912ec8297b795f5c969694d`.

## 2. Exact oriented-to-rooted Tietze collapse

Let `r_i` be the rooted maximal-tree word of forward root edge `i` and let
`a_i` be its new inverse generator.  The backtrack relator is exactly

```text
r_i a_i.
```

For 37 roots, `r_i` is empty and this is a singleton.  For the other 278,
`r_i` is one rooted chord letter and the backtrack has length two.  In all
315 cases `a_i` occurs exactly once, so the elementary Tietze substitution
is

```text
a_i  ->  r_i^(-1).
```

A whiskered word is the inverse (up to the cancelled common tail) of its
matching backtrack word.  All 108,252 contain exactly one matching inverse
generator.  Substituting `a_i -> r_i^(-1)` makes every one freely and
cyclically trivial:

```text
inverse generators eliminated                                  315
backtrack pivot relators removed                                315
whiskered words trivial after substitution                  108,252
new leaf edge/vertex collapses                                  864
retained rooted generators / relators                  81,882 / 91,161
```

This is now a machine-replayed collapse of the complete word presentation,
not the inherited structural argument used in Work 2-43.

The exact collapse-trace digest is
`cb86006a104f36659c978480527f9377297347595f95db90b707f41f97d4a8a1`.

## 3. Replayable rooted Tietze reduction

### 3.1 Admissible elementary pivots

The rooted simplifier uses only two operations.

- A current singleton word `x` or `x^-1` eliminates `x` by `x -> 1`.
- A current two-letter word on distinct generators eliminates one generator
  as the signed inverse of the other.

A word `x x` is not treated as an identification, and no longer relation is
used as a pivot.  All nonpivot relators are only substituted, freely reduced
and cyclically reduced.

The deterministic initial priority follows the Work-2-43 recommendation:

```text
old singleton words                                             900
new singleton words                         Work41 267 + Work43 11 = 278
old length-two words                                          12,732
new length-two words                             Work42            37
```

The algorithm then scans the remaining current words to a fixed point.  For
each successful pivot it records the original relation category and id,
the complete current signed word, pivot kind, eliminated generator,
retained generator, replacement sign and round.  A fresh signed union-find
replays all entries and independently reconstructs the final presentation.

### 3.2 Complete elimination

The result is unexpectedly exact:

```text
singleton pivots                                             61,779
signed two-generator pivots                                  20,103
total generator eliminations                                 81,882
fixed-point scans                                                 3

pivots from old polygons                                     81,567
pivots from Work-2-41                                           267
pivots from Work-2-42                                            37
pivots from Work-2-43                                            11

original generators mapping to identity                      81,882
surviving generators                                              0
pivot relators                                                81,882
nonpivot relators reducing to empty                            9,279
surviving relators                                                 0
```

The arithmetic closes in two independent ways:

```text
61,779 + 20,103 = 81,882
81,567 + 267 + 37 + 11 = 81,882
81,882 + 9,279 = 91,161
81,567 + 9,279 = 90,846
```

Thus every completion relator supplies a pivot, while the old polygons
split into 81,567 pivots and 9,279 words that become trivial after the
substitutions.  The latter is exactly the old polygon boundary-kernel count
from Work 2-36/37.  This alignment was measured, not prescribed.

The rooted trace digest is
`2593696d6e7802faae8e102ddd2ef2609647fea26d251372b3a96075779ee769`;
the empty reduced-presentation digest is
`4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`;
the complete rooted-reduction audit digest is
`d6eccc8a853226d6eee46273389669261a23efc5ee1354615c213b7a27c6b2a7`.

## 4. Integral, prime-field and finite-target consequences

The endpoint is the empty presentation, so no large Smith calculation is
needed.  The Tietze operations are integral free-group substitutions, hence
the group and its integral abelianization are trivial.  In particular:

```text
coefficient field/ring          H1 dimension or invariants
Z                               free rank 0, no torsion invariants
F2                              0
F3                              0
F5                              0
F7                              0
```

The abelianization audit digest is
`aa64480bbd801e116ac1ca9b85c4dca1f56be86c09c285216f8eeca5692223a2`.

The proposed small-target screen is now logically redundant but retained as
a regression.  Because zero source generators survive, exhaustive
enumeration has one assignment and one homomorphism for each target:

```text
target       order       assignments       homomorphisms
S3             6             1                  1
D8             8             1                  1
Q8             8             1                  1
A4            12             1                  1
```

Each is the trivial homomorphism.  The finite-target audit digest is
`af69329dcda4ccfbf6aa84c40132d3be2fe700434d2a2d641cb8e7dc43cc870c`.

## 5. Finite simple-connectivity theorem

The completed oriented graph is connected.  Contracting its extended
maximal tree gives the 82,197-generator presentation above.  The exact
inverse/backtrack and leaf Tietze moves reduce it to the rooted core.  The
replayable rooted trace then reduces that core to the empty presentation.
Tietze transformations preserve the presented group, so

```text
pi_1(completed finite named-torus two-complex) = 1.
```

Therefore the completed finite named-torus two-complex is simply connected.
This is a genuinely nonabelian conclusion; it is not inferred from Work
2-43's vanishing `F_2` homology.

Combined with Work 2-43, the established finite facts are now

```text
finite named-torus F2 H1 = H2 = H3                         0
finite named-torus pi_1                                    1
finite named-torus simple connectivity                proved
```

Contractibility, integral higher homology and a global completion theorem
are not inferred from these statements.

## 6. What this teaches about a global theory

This is strongly encouraging for the *shape* of a global theory.

1. The nonabelian obstruction on the largest finite fixture disappears by
   elementary local-length pivots; no opaque group solver or heuristic
   quotient search is needed.
2. The 315 completion relations are not merely an `F_2` basis repair.  All
   267 Work-2-41, 37 Work-2-42 and eleven Work-2-43 relations participate
   as actual group-theoretic elimination pivots.
3. The exact equality between the 9,279 final trivial relations and the old
   polygon kernel suggests that the higher-cell bookkeeping and the group
   contraction are two shadows of one coherent collapse.
4. Every word needed for the finite contraction has length at most six
   before substitution, supporting the search for a bounded local schema
   theorem.

The result does not itself globalize.  The completion cells are still
selected through a deterministic named-torus basis, the seven Work-2-42
incidence schemas have not been derived from the symbolic link laws, and no
finite-support theorem reduces arbitrary descendants to the finite
registry.  Those are now the central—not nonabelian—obligations.

## 7. Verification

The final current-code cold run completed in
`4,884.711 s = 81 min 24.711 s` and returned certificate digest
`461a7a0bbaa7962b805ad74ff69376916684b8ae66558895d438dbdb11e83254`.

There were two cold passes.  The first rebuilt and streamed the complete
oriented presentation but rejected it under an over-strong provisional
guard requiring all backtrack words to be singletons.  The measured
`37/278` split showed the correct condition: the private inverse generator
occurs once in a length-one or length-two pivot.  The second pass replayed
the exact signed substitution and completed successfully.

Verification layers:

- `experiments/exp243_graded_tietze_reduction.py`: **PASS 86**;
- `experiments/review243_probe.py`: **PASS 7**, without importing the
  Work-2-44 module; independent seal
  `a47a578ff456a2c5fea386914418d7e6da20adb7e7fb07b3ecd5fa525d211c26`;
- predecessor `experiments/exp242_graded_rootless_unit_completion.py`:
  **PASS 81**;
- Python compilation, JSON parsing, unique-ledger-id checks and
  `git diff --check` are part of the final verification pass.

## 8. Scope limits

This work does **not** prove:

- that the Work-2-41/42/43 completion cells were already consequences of
  the old presentation;
- basis-independence, torus-automorphism closure or a canonical local
  presentation of those completion cells;
- generation of the seven Work-2-42 four-edge schemas modulo old polygons,
  the same-face birth link and the mixed pentagon;
- a finite arbitrary-descendant critical-schema reduction;
- a theorem for other carriers, manifolds, covers, embeddings or dimension
  three;
- contractibility or integral higher-homology acyclicity of the completed
  finite complex;
- global coherent completion, confluence, termination, a normal form or a
  Church-Rosser theorem;
- invariance or repair of `Phi_M`, merger with the integral lineage,
  recovery or succinctness.

The simple-connectivity theorem is for the explicitly completed finite
named-torus presentation only.

## 9. Recommended next scope

The next scope should now be an **exact relative-schema derivation and
finite-support locality theorem**.

1. Build one relative edge-coordinate complex containing the rooted old
   polygons, all finite same-face birth-link instances, all mixed-pentagon
   instances and guarded inverse/unit cells.  Preserve signed paths, exact
   carrier maps and defects rather than compare schema hashes.
2. For each of the seven Work-2-42 four-edge incidence schemas, solve for a
   literal coefficient witness modulo that relative boundary space.  Retain
   the complete chain witness or an explicit quotient obstruction.
3. Lift successful witnesses from deterministic named-torus rows to exact
   provenance- and label-preserving local schemas, then close the registry
   under the relevant local automorphisms.  This is the step that must
   remove the present basis dependence.
4. Form an arbitrary-descendant critical-pair taxonomy by bounded support:
   disjoint arithmetic squares, old overlaps/long resolutions, same-face
   birth links, mixed pentagons and guarded inverse/unit pairs.  Prove that
   exterior context factors as identity whiskering and that no new schema
   appears with depth.
5. If the taxonomy closes, state a finite local-presentation theorem first.
   Only then ask whether it supplies global confluence or coherent
   completion.  Keep that theorem logically separate from the finite torus
   simple-connectivity certificate proved here.

The nonabelian named-torus question is no longer the bottleneck.  The most
valuable target is now the missing bridge from the seven basis-selected
finite relations to a basis-free finite local schema calculus.
