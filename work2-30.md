# Work 2-30 — Bounded grid completion and an integral polygon-syzygy basis

Status: complete.  Twenty-ninth implementation chunk of the lineage-2
charter (`work2-1.md` path P6 continuation; `work2-29.md` §9 named this
exact next cut: resolve the 36 grid misses at automorphism-quotiented
residual depth three, classify their full descent orbits, enumerate the
smallest polygon higher relations and recompute the exact class).  Scope
selected, executed, independently attacked, and logged here.  One ledger
row inserted (`homology.phi-bounded-completion`, now 135 records); every
prior ledger record and artifact entry is value-identical to `git HEAD`.

Date: 2026-08-21

Artifacts:

- `apoly/phi_bounded_completion.py` — source-automorphism quotient,
  residual-depth-three search, complete first-stratum witnesses, descent
  controls, path-filling cycles, prism census, integral unit-pivot kernel
  completion, and sealed summary;
- `experiments/exp229_phi_bounded_completion.py` — deterministic fail-fast
  experiment (§A–§E);
- `experiments/review229_probe.py` — independent read-only attack (§7);
- `work2-30.md` (this log);
- `theorem-ledger.json` — strictly additive bounded-completion result.

---

## 0. Scope and verdict

Work 2-29 left exactly 36 grid root pairs unresolved at residual depth two
in its closed one-ring, and its sparse complex had `b2=756` because only
four old cubes were present.  This work executes both parts of the named
completion scope.

The 36 pairs form six complete orbits of size six under the
label-preserving automorphism group of the canonical grid source (three
inert and three letter-policy orbits).  Every orbit representative first
resolves at residual branch depths `(2,3)`, with eight retained quotient
witnesses.  Hence all 36 inputs resolve at this declared bound:

```text
input grid pairs                                      36
source-automorphism pair orbits                        6  (size 6 each)
first residual depth profile                         2+3
minimal witnesses per representative                   8
representative / weighted witnesses                48 / 288
remaining bounded misses                               0
```

No support enlargement is hidden here.  For every miss the Work-2-29
closed one-ring already contains all nine source vertices, so a declared
two-ring adds zero old vertices.

The 48 representative witnesses glue to 36 global polygon relations.  All
36 have representative-dependent curvature; none is orientable singleton
or branch-fixed.  They remain descent controls and no new free 2-cell is
adjoined.

The higher-relation result is:

```text
stable long polygons                                1,869
exact directed-path vertices                        1,900
path-graph components                                 680
path-graph fundamental cycles                         649
triangle filling presentations                        726
two-polygon / three-square prism matches                 0

rank partial_2                                      1,387
full integral kernel rank                              760
old cubes retained                                       4
new integral kernel relations                          756
```

The 649 graph cycles are the smallest direct overlapping-fillings family.
A deterministic integral unit-pivot elimination completes them to a basis
of the whole measured `partial_2` kernel.  The resulting free complex has
Betti ranks `(2,141,0,0)`.  Its unchanged curvature cochain remains an
integral edge coboundary.  Thus this bounded P6 branch stabilizes with zero
class and is closed at its declared stopping rule.

## 1. Automorphism-quotiented depth-three search

The constructor starts from exactly the 36 serialized Work-2-29 misses.
It independently transports each unordered root pair through every complete
source automorphism and obtains three inert plus three letter-policy orbits,
all of multiplicity six.  An explicit automorphism tuple maps each selected
representative to every recorded member.

Each branch state consists of:

- the exact canonical labelled carrier;
- the automorphism orbit of its still-uncovered opposite root support;
- the previous quotient node, needed for adjacent-backtrack exclusion; and
- every distinct directed quotient-edge path, transition anomaly, and move
  certificate sequence reaching that state.

Legal move menus are shared by canonical carrier and policy.  Outstanding
support is transported after each move and then quotiented by the complete
target automorphism group.  Source returns and adjacent quotient-node
backtracks are rejected.  Curvature coefficients do not participate in the
state key, endpoint intersection, or depth ordering; anomalies are carried
only so every retained witness can later be measured.

For all six representatives the first common endpoint stratum has ordered
score

```text
(sum residual depths, maximum residual depth) = (5,3),
```

and contains eight witnesses.  Every path has a directed edge chain of the
recorded length and one sealed move-certificate digest per edge.

## 2. Descent and curvature controls

Each retained polygon includes the two canonical root edges and the
residual quotient paths.  The relation constructor closes it under every
source-order correction difference from the complete Work-2-27 inventory,
uses every transition anomaly retained by the quotient search, and orients
the two branch paths by the same deterministic convention as Work 2-29.

The 288 weighted presentations glue as follows:

```text
global polygon relation orbits                         36
orientable singleton coefficient orbits                 0
orientable varying coefficient orbits                  36
branch-reversal-fixed orbits                            0

varying orbit sizes                         size 2: 12, size 3: 24
presentation multiplicity                    6: 24, 12: 12
```

The complete value-orbit profile, in units of `2*alpha*beta`, is:

```text
(-3,-2,-1): 1       (-2,-1,0): 10       (-1,0,1): 1
(-1,1):      1       (0,1,2):  10        (0,2):    10
(1,2,3):     2       (1,3):      1
```

No value is selected from any of these sets.  This is why the free
`C0`, `C1`, and `C2` data entering higher completion is value-identical to
Work 2-29: `(969,2495,2147)` with obstruction support 146.

## 3. Small higher relations

Every stable long polygon is regarded as a directed edge between its exact
left and right path presentations.  A deterministic breadth-first spanning
forest gives one signed fundamental cycle for each non-tree polygon.  Path
presentations cancel before their edge chains are accumulated, so every row
is an integral `partial_2` relation by construction.

The exact path multigraph has 1,900 vertices, 1,869 edges, and 680
components, hence cycle rank 649.  It has no parallel two-cycle and 726
triangle presentations.  The selected forest-basis support profile is:

```text
support       3     4    5   6
relations   343   300    4   2
```

The separate smallest prism census tests every signed combination of two
distinct long polygons and three of the 66 flat square cells.  No exact
five-face boundary cancellation occurs.  This is a zero census for that
declared family, not a claim that no larger commuting prism exists.

## 4. Full integral kernel completion and exact class

The 649 path cycles do not span the entire measured kernel: Work 2-29's
rank data demands 760 independent relations including its four cubes.  The
constructor therefore performs deterministic sparse elimination directly
over `Z`.  Each 2-cell starts with its own unit coordinate; all boundary
eliminations use integral row additions and sign changes, and every new
image pivot is required to be `+/-1`.  It obtains:

```text
unit image pivots / rank partial_2                  1,387
dependent integral kernel rows                        760
maximum kernel coefficient                              2
```

All four predecessor cube rows occur in this basis up to normalized sign.
They remain the first four `C3` generators; the other 756 basis rows are
adjoined, and every one touches at least one long polygon.  Their support
profile is:

```text
support   2   3    4   5   6   7   8   9  10  11  12  13  14  19  23
rows     31 350  243  45  37  13  12   7   5   2   3   2   4   1   1
```

No rational denominator clearing is used.  The elimination gives an
integral kernel basis and directly certifies exact `rank(partial_3)=760`.
The completed complex is:

```text
                    generators       boundary rank
C0 (nodes)                 969               -
C1 (edge orbits)         2,495             967  (partial_1)
C2 (old + polygons)      2,147           1,387  (partial_2)
C3 (full kernel basis)     760             760  (partial_3)

rational Betti ranks b0..b3 = (2, 141, 0, 0)
```

The `partial_2` matrix and obstruction are exactly unchanged from Work
2-29, so its exact Smith data, determinant-one minor, and explicit integral
edge primitive remain applicable: all 1,387 nonzero Smith entries are
units, primitive support is 260, maximum absolute coefficient is 2, and
`l1=497`.  The new work directly evaluates the obstruction on all 760
kernel rows and obtains zero.  Thus the completed cochain is closed and is
still an integral coboundary.

## 5. Process log and decisions

1. **Symmetry quotient is complete.**  Six representatives cover all 36
   pairs with explicit complete-automorphism witnesses; multiplicity is
   retained in all presentation counts.
2. **Depth and support remain separate.**  This cut increases residual depth
   to three but does not claim a two-ring enlargement; the one-ring already
   exhausts each source.
3. **Every first-depth witness is retained.**  Eight witnesses per orbit,
   not one lexicographic choice, enter descent measurement.
4. **Varying means control.**  All 36 new relations vary, so none is freely
   adjoined and no coefficient is chosen.
5. **Small geometric syzygies precede algebraic completion.**  The 649 path
   cycles and zero five-face-prism census are serialized separately from
   the full integral kernel basis.
6. **Integral basis, not rational nullspace.**  Unit pivots and unimodular
   row operations construct all 760 kernel rows; coefficients never exceed
   two.
7. **Predecessor exact data is reused only because its input is identical.**
   A redundant second Smith pass over the unchanged 2-boundary hit PARI's
   1 GiB stack limit during development.  The implementation instead
   checks the unit-pivot rank against Work 2-29's exact rank, reuses its
   unchanged Smith/minor/primitive certificate, and computes the new
   `partial_3` rank and all closure values directly.
8. **D1** — ledger id `homology.phi-bounded-completion`; insertion is
   strictly additive (all 134 prior records/artifact entries compare
   value-identically with `git HEAD`).
9. **D2** — Experiment 229 passes all 41 fail-fast gates; deterministic
   digest is
   `e2a8d7959555287b8e33764b34f50d8e8f669b0946ec8e23a18695f704b7ad06`.
10. **D3** — the independent review passes all six findings.
11. **D4** — static imports, pyflakes, tamper/re-seal, chain products, two
    independent prime ranks, and deterministic serialization pass.

## 6. Exact experiment gates

Experiment 229 checks the complete 36-to-six automorphism quotient, one-ring
exhaustion, residual `(2,3)` minimality, all 48/288 witnesses, directed
paths and certificate shapes; the exact 0/36/0 relation descent split and
complete value-orbit sizes; all 649 path cycles and their direct boundaries,
the five-face prism census, the 1,387/760 unit-pivot basis, preservation of
the four cubes, both chain identities, exact ranks and Betti numbers,
closure, unchanged Smith saturation and integral primitive, field tampering,
a re-sealed forgery, source boundaries, pyflakes and deterministic seals.

## 7. Independent review record (read-only attack)

`experiments/review229_probe.py`, six findings, all recorded:

| id | finding | disposition |
|---|---|---|
| R1 | independently transports all 36 pairs and recovers six source-automorphism orbits of size six | recorded |
| R2 | independently re-intersects the retained representative witness strata and recounts 48/288 `(2,3)` meetings | recorded |
| R3 | independently reclassifies all coefficient sets and recovers the 0 singleton / 36 varying / 0 fixed split | recorded |
| R4 | independently rebuilds the exact path graph, obtains cycle rank 649, and checks every graph/kernel boundary directly | recorded |
| R5 | two independent prime-field eliminations reproduce ranks 1,387 and 760; graph components reproduce rank `partial_1=967` | recorded |
| R6 | independently checks all 3-cell evaluations, the integral zero-class verdict, re-sealed forgery rejection, and search-source boundaries | recorded |

Disposition: no module-side defect found; the bounded P6 completion has no
remaining input miss, no new descended 2-cell, no measured `H2`, and no
nonzero class.

## 8. Nonclaims

This is exhaustive only for the 36 frozen Work-2-29 grid inputs, their
closed one-ring, residual depth at most three, the complete source and
intermediate quotient actions used here, exact path-filling cycles, the
two-polygon/three-square prism family, and the measured finite integral
kernel.  It is not a universal Pachner/Squier completion, a classification
of all pentagons, hexagons or larger prisms, an asymptotic depth bound, or a
confluence theorem.

The 36 varying coefficient orbits receive no chosen scalar.  The integral
kernel basis is a full basis of this finite matrix kernel, not a geometric
classification of all its rows.  Vanishing `b2` belongs to the completed
finite free complex only.  The zero class does not retract Work 2-27's local
representative-groupoid obstructions.

No move invariance or repair of `Phi`; every measured coefficient remains
in the even, F2-invisible direction.  No Z labels on non-orientable
carriers; no state sums (W43), `K^vee` (P9), covers (P3), arithmetic-move
combination (P12), `Phi` recovery (W58), succinctness (W91), or dimension-3
claim; constructor stance throughout.

## 9. Recommended next scope (charter §9 ordering)

Close this bounded P6 coherence branch at its declared stopping rule and
return to P4's deferred prerequisite:

1. Implement the `F2` chain rewrite system on the frozen torus fixture with
   rules `Z -> Z + partial F`, literal symmetric-difference cancellation,
   and explicit cycle/boundary typing.
2. Enumerate every local peak of face-boundary rewrites and check confluence
   modulo boundaries, recording normal-form classes against the four
   computed elements of `H1(T2;F2)`.
3. Preserve explicit rewrite witnesses rather than identifying classes only
   by a rank calculation, and independently replay every witness.
4. Only after this fixture is certified, formulate the combined
   homological/arithmetic move interface required before P12.  Do not extend
   P6 search depth again without a new declared mathematical question and
   stopping rule.

No open obligation registered.
