# Work 2-36 — Assembled graded rooted coherence and descendant schemas

Status: complete.  Thirty-fifth implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6** and **P12(v)**; execution of the
recommendation in `work2-35.md` §9).  The three labelled semantic
root-forward polygon sectors were assembled by structural replay, their full
`F_2` boundary and higher kernel were measured, and every inverse/other
schema on all immediate descendants was independently recounted.  One
additive ledger row was inserted (`homology.graded-rooted-coherence`, now 141
records).  No global theorem is claimed: the assembled complex has measured
`H1` rank 315 and a concrete birth-supported descendant schema escapes direct
transport from the rooted cells.

Date: 2026-08-22

Artifacts:

- `apoly/graded_rooted_coherence.py` — structural semantic assembly,
  complete `F_2` boundary/kernel reduction, explicit kernel-basis 3-cells,
  complete immediate-descendant inverse/other audit, escaping schema and
  sealed summary;
- `experiments/exp235_graded_rooted_coherence.py` — 28 deterministic
  fail-fast regression gates and explicit escape replay;
- `experiments/review235_probe.py` — independent complete descendant recount
  (seven findings, §6);
- `apoly/graded_overlap_diamonds.py` — value-preserving precomputed action
  table for the exact 108-element automorphism quotient;
- `apoly/graded_arithmetic_squares.py`,
  `apoly/graded_overlap_diamonds.py`, and
  `apoly/graded_long_resolutions.py` — optional downstream construction
  hooks that allow already-published interaction streams to be supplied and
  pinned without a duplicate replay;
- `work2-36.md` (this log);
- `theorem-ledger.json` — append-only artifact mapping and computed row.

The complete certificate digest is
`97758710f7fb3f817b6568eb030ae33af1dc0fb87af09657987b9fd329531ea0`.

---

## 0. Executed scope and verdict

This work executes the four items recommended by Work 2-35, with one
necessary negative conclusion.

1. All **semantic**, not merely orbit-representative, Work-2-33 squares,
   Work-2-34 diamonds and Work-2-35 long polygons are replayed into one
   labelled root-forward path complex.
2. The complete polygon boundary is eliminated over `F_2`.  Every kernel
   row is retained as an explicit set of replayed polygon indices and is
   adjoined as a 3-cell.  The selected basis is classified by support and by
   triangle/prism/cube shape.
3. Every legal move on all 315 immediate descendants is constructed.  The
   unique move returning exactly to the labelled root is paired with every
   other move, quotiented by labelled local provenance, and replayed through
   the inverse/root backtrack.
4. The audit does **not** provide a finite descendant reduction.  A first
   birth-supported forward/forward schema has a ten-vertex source and is not
   a transport of any assembled nine-vertex-source root cell.  It is
   published as the next bounded obligation.

The finite boundary is:

```text
one named labelled 3x3 torus over F_2
315 forward root descriptors
all 12,384 semantic disjoint squares
all 34,398 semantic shallow diamonds
all 44,064 semantic long polygons
all inverse/other pairs on the 315 immediate descendants
birth permutations only in carrier provenance keys; old ids fixed
```

The principal outcome is deliberately mixed.  The measured 2-boundary
kernel is completely filled by 9,279 independent 3-cells, but the rooted
complex still has `H1 = 315`.  Moreover, the descendant audit closes every
mixed inverse schema but exposes a same-orientation schema outside direct
root transport.  These are precise advances toward a global theory, not a
global theory.

## 1. Replay-based assembly of all three sectors

### 1.1 Semantic input, not orbit representatives

The polygon inventory is exactly:

| sector | polygon rows |
|---|---:|
| Work 2-33 disjoint squares | 12,384 |
| Work 2-34 shallow diamonds | 34,398 |
| Work 2-35 long polygons | 44,064 |
| **total** | **90,846** |

These rows cover the same 49,455 unordered forward-root pairs: 12,384
disjoint pairs, 33,966 shallow-resolved overlapping pairs, and the remaining
3,105 long-resolved pairs.  Multiple admitted presentations remain distinct
2-cells; none is silently selected away.

The assembly contains 143,352 distinct rooted path specifications.  Each is
rebuilt through the guarded constructors from its root descriptor and exact
residual descriptors.  Every move certificate is replayed and its literal
source and target are compared to the adjacent carriers before the path is
admitted.

### 1.2 Structural equality boundary

Digests do not decide incidence.

- A vertex key contains the complete labelled carrier faces and labels,
  fixes every surviving old id, and minimizes over every permutation of its
  births.
- A directed edge key jointly normalizes its complete before carrier,
  complete after carrier, local move descriptor and measured defect under a
  single birth permutation.
- Only after these structural tuples have been compared and indexed are
  digests computed as reproducibility seals.

This distinction matters across sectors: paths reconstructed by different
predecessor modules share a vertex or edge only if the guarded carrier/action
data agree, not because their certificate hashes happen to agree.

The assembled graph is:

```text
distinct rooted paths                              143,352
labelled carrier vertices                           60,922
directed structural edges                          142,803
connected components                                     1
graph cycle rank                                    81,882
```

The replay-edge digest is
`3f5908e802f03c5e5a60bbcdc0fa9f33b1a95032787bbdcd416b6c317ed9ea4c`.

## 2. Complete polygon boundary and measured 3-cell completion

Every polygon path XOR has zero vertex incidence.  Deterministic bit-pivot
elimination on the complete 90,846-row boundary gives:

```text
polygon rows                                        90,846
distinct boundaries                                 90,846
duplicate boundaries                                     0
zero boundaries                                          0

rank(partial_2)                                     81,567
graph cycle rank                                    81,882
H1 rank                                                315
kernel(partial_2) rank                               9,279
```

The boundary stream digest is
`726500eb27f9753c91a3a40ba2a04240182add0d92af5fb04609b9f0815956c5`.

### 2.1 Explicit kernel basis

Elimination retains the polygon-coordinate combination for every dependent
row.  The current polygon index cannot be removed by earlier pivots, so the
9,279 dependency vectors have distinct leading coordinates and are
independent.  Each is checked to have zero replayed edge boundary and is
adjoined as one 3-cell.  Their support profile is:

| polygon support | 3 | 4 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| basis rows | 4,475 | 864 | 550 | 757 | 443 | 990 | 742 | 258 | 114 | 32 | 51 | 3 |

The selected deterministic basis has:

```text
three-polygon triangle relations                    4,475
two-polygon / three-square prism relations              0
six-square cube relations                               0
other four-or-more-face relations                   4,804
```

“Zero prism/cube” is a classification of this selected triangular
elimination basis.  It is not an exhaustive claim that no alternative
kernel vector admits such a presentation.

The kernel-basis digest is
`df18c9779735a70f5a3f77dccaacc4285652b4d7c0e4f44df3f8a2d1daa2a5a0`.
After the attachment:

```text
adjoined C3 generators / rank(partial_3)          9,279 / 9,279
postcompletion H2 rank                                      0
postcompletion H3 rank                                      0
postcompletion H1 rank                                    315
```

The 3-cells solve the measured relation-among-relations problem exactly.
They cannot change `H1`; the remaining 315-dimensional rooted path-cycle
quotient is therefore a genuine next obligation.

## 3. Complete immediate-descendant inverse/other audit

### 3.1 Move and inverse census

All 315 root moves are replayed, giving 288 stellar and 27 flip
descendants.  On each descendant the complete legal menu contains every
stellar move with all sixteen labels, every legal flip and every legal
removal:

| descendant move kind | occurrences |
|---|---:|
| `1-3` | 99,936 |
| `2-2` | 8,343 |
| `3-1` | 288 |
| **total** | **108,567** |

An inverse is identified extensionally: its complete labelled endpoint is
the root carrier.  There is exactly one per descendant:

```text
stellar-root inverses (3-1)                            288
flip-root inverses (2-2)                                27
total inverses                                         315
descendants with two inverses / pure inverse pairs       0
```

### 3.2 All mixed schemas close by declared backtracks

Pairing the unique inverse with every other move gives 108,252
inverse/other schemas.  Their kind profile is:

| inverse / other | schemas |
|---|---:|
| `3-1 / 1-3` | 92,160 |
| `3-1 / 2-2` | 7,776 |
| `2-2 / 1-3` | 7,776 |
| `2-2 / 2-2` | 540 |

The local schema key records the source link faces, payload-labelled old
vertices, the root-created birth provenance and both descriptors.  All
108,252 keys are distinct in this labelled quotient.  For every row the
constructor replays

```text
descendant --inverse--> root --root move--> descendant --other--> endpoint
```

and compares the full endpoint carrier and defect with the direct `other`
branch.  Every row agrees:

```text
mixed schemas / successful backtrack replays      108,252 / 108,252
unresolved mixed schemas                                         0
first-residual-supported mixed schemas                      107,388
backtrack-only mixed schemas                                     864
```

The schema stream digest is
`d82d890a9836ca34991f16bb7121265a1b1f088c71defbc7ba3c38ad5b7c3af1`.

This result is useful but formal in an important sense: once an exact root
inverse exists, inverse/root is the declared backtrack.  It does not reduce
same-orientation moves whose local supports use a newly born vertex.

### 3.3 First escaping schema

The lexicographically first explicit escape is:

```text
root move       1-3 on old face (0,1,3), fresh label 0000
descendant      ten vertices, with root birth 9
left move       1-3 on face (0,1,9), fresh label 0000
right move      1-3 on face (0,1,9), fresh label 0001
```

Both moves pass the public guard and have distinct labelled endpoints.  The
schema source has ten vertices and uses the root birth in its support;
every assembled Work-2-33/34/35 2-cell has the nine-vertex root as source.
It therefore cannot be a direct labelled transport of an assembled rooted
cell.  Its digest is
`d24d6806ddeab8514d6fae32b6c85e86af57c33530788369019f3295086983ec`.

This is not a nonconfluence certificate.  It is the first schema for which a
whiskered descendant cell, a new local template, or a finite transport
lemma is still required.

## 4. What this says about a global theorem

This work makes the global gap substantially more precise.

1. **Root joins are not the remaining issue.**  All 49,455 forward-root
   pairs already join, and their complete semantic 2-cell assembly is now
   explicit.
2. **Cross-sector higher relations are finite and completely measured in
   this cut.**  The 9,279-dimensional kernel is no longer an unspecified
   “possible coherence problem”; an explicit independent 3-cell basis fills
   it.
3. **Rooted simple connectivity fails for the current presentation.**  The
   measured rank `H1 = 315` is exact.  Its equality with the number of root
   descriptors is suggestive, but this work does not identify a canonical
   one-class-per-move basis and does not infer that backtracks will kill it.
4. **Mixed orientation is controlled at depth one.**  Every inverse/other
   peak on an immediate descendant is a literal declared-backtrack replay.
5. **Same-orientation birth support is the first transport gap.**  The
   ten-vertex escape shows why root critical-pair completeness alone cannot
   imply a descendant theorem.

Accordingly the only safe theorem statement is conditional:

> If every reachable-carrier critical schema transports to the assembled
> rooted cells and declared backtracks, then the measured graded arithmetic
> action has a coherent groupoid presentation.

The antecedent is not proved.  In addition, the present root-forward
presentation has nonzero `H1`.  No global coherent-groupoid, confluence,
completion or normal-form theorem follows.

## 5. Performance and implementation decisions

1. **The semantic assembly was executed cold.**  The complete certificate
   run took 4,851.35 seconds on the shared host and peaked near 4.4 GiB while
   retaining full structural equality witnesses.
2. **The Work-2-34 quotient was made value-preservingly finite-action
   indexed.**  The 108 automorphisms' actions on all 315 descriptors are
   precomputed once.  The resulting Work-2-34 digest remains exactly
   `423e...0adf`; no orbit, member or transport changed.
3. **Published interaction streams were pinned, not needlessly rerun.**  The
   Work-2-33/34/35 interaction counts, type profiles and digests were supplied
   to optional downstream construction hooks.  The resulting complete parent
   certificate digests were required to equal their published values.  The
   new work rebuilds every predecessor polygon/path needed for incidence; it
   does not claim to have re-enumerated the already-audited 65.4 million
   homological interactions in this run.
4. **Structural keys precede seals.**  Full tuples decide equality.  The
   replay-edge, boundary, kernel, descendant and final digests are computed
   only afterward.
5. **Higher cells are algebraic replay-backed cells.**  Each row names exact
   replayed polygons and cancels at edge level.  No geometric 3-ball or
   universal polytope interpretation is invented.
6. **Basis family labels are not basis-independent claims.**  Triangle,
   prism and cube counts describe the selected deterministic kernel basis.

The rooted-complex and descendant-audit digests are respectively

```text
66c350c6e0455281bd6cd6046f813a1a44bb46078840adcd6fd9cdaecd994584
7aa5e3cad6c26afce9a6736f3a73a435810a0b0409cd421cf1f8abd17387e393
```

## 6. Verification and independent review

`experiments/exp235_graded_rooted_coherence.py` passed 28 fail-fast gates:

- all three predecessor digests and all semantic sector counts;
- graph, rank, nullity, `H1` and kernel arithmetic;
- the complete kernel-support census and selected family classification;
- exact `C3`, postcompletion `H2` and `H3` accounting;
- independent public replay of both branches of the escaping schema;
- a source inspection that the directed-edge equality constructor does not
  use certificate digests.

`experiments/review235_probe.py` does not call the full rooted certificate.
It independently rebuilt every immediate descendant and reported:

| review finding | result |
|---|---|
| R1 | all 315 immediate descendants rebuilt |
| R2 | all 108,567 oriented moves and their kind profile reproduced |
| R3 | exactly one root inverse per descendant reproduced |
| R4 | all 108,252 inverse/other backtrack replays succeeded |
| R5 | all 108,252 labelled local schema keys were distinct |
| R6 | the complete mixed-kind profile matched |
| R7 | the first birth-supported forward/forward escape reproduced |

The review passed all seven findings.

Static checks performed after editing include Python byte compilation, JSON
parse/uniqueness checks, experiment/review execution and whitespace checks.

## 7. Nonclaims

- `H1 = 315` belongs to this finite directed root-forward presentation.  It
  is neither a universal obstruction nor a computation for the full
  reachable groupoid.
- The 9,279 kernel basis rows fill exactly this measured `partial_2` kernel.
  They do not classify every geometric higher relation or establish finite
  derivation type globally.
- Zero selected prism and cube rows is not an exhaustive no-prism/no-cube
  theorem; it is a property of the deterministic basis returned here.
- The inverse/other audit does not enumerate all forward/forward or arbitrary
  deeper descendant peaks.
- The ten-vertex escaping schema is not nonconfluence evidence.  It records a
  failure of direct transport to the current root-cell family.
- There is no finite descendant reduction, global coherent completion,
  confluence, termination, normal form or Church-Rosser theorem.
- `Phi_M` remains non-invariant.  Its measured defect is transported; it is
  not repaired.
- This is the named torus over `F_2`; the separate integral Works 2-23--2-30
  are not merged or superseded.
- No other-manifold, cover, embedding, dimension-3, `Phi`-recovery or
  succinctness claim is made.

## 8. Recommended next scope

The next logical cut is the **rank-315 rooted-cycle diagnosis and first
birth-supported descendant completion**:

1. extract explicit `F_2` representatives and dual cocycles for the 315
   surviving rooted `H1` classes; quotient them by root move kind, support
   and labelled provenance, and test rather than assume whether they form
   one canonical class per forward root descriptor;
2. enlarge the presentation by the 315 inverse root edges, their declared
   backtrack 2-cells and the complete whiskered inverse/other cells measured
   here, then recompute `H1`, `kernel(partial_2)` and the necessary new
   3-cells;
3. enumerate the complete immediate-descendant orbit of the recorded
   birth-supported forward/forward link schema, search the smallest local
   join bound independently of `Phi_M`, and test whether one finite
   birth-aware template transports across all 288 stellar descendants;
4. formulate a finite descendant-reduction lemma only if the new oriented
   complex kills the 315 rooted classes and the birth-aware template closes
   its complete orbit; otherwise publish the first surviving homology class
   or descendant schema.

This scope attacks both measured obstructions directly.  Increasing the old
root residual depth again, or merely adding formal 3-cells to the already
completed kernel, would not address either `H1 = 315` or the ten-vertex
transport escape.
