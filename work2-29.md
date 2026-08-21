# Work 2-29 — Minimal longer resolutions: 342 bounded polygons and an enlarged exact coboundary

Status: complete.  Twenty-eighth implementation chunk of the lineage-2
charter (`work2-1.md` path P6 continuation; `work2-28.md` §9 named this
exact next cut: attack the 378 unresolved overlapping root pairs by minimal
longer resolutions, close their representative/orientation orbits, and
recompute the sparse-complex class).  Scope selected, executed,
independently attacked, and logged here.  One ledger row inserted
(`homology.phi-long-resolutions`, now 134 records); every prior ledger record
and artifact entry is value-identical to `git HEAD`.

Date: 2026-08-21

Artifacts:

- `apoly/phi_long_resolutions.py` — bounded exact/one-ring search, complete
  minimal path-pair retention, representative/automorphism relation closure,
  orientation controls, sparse-complex augmentation, and sealed summary;
- `experiments/exp228_phi_long_resolutions.py` — deterministic fail-fast
  experiment (§A–§E);
- `experiments/review228_probe.py` — independent read-only attack (§7);
- `work2-29.md` (this log);
- `theorem-ledger.json` — strictly additive insertion of the bounded
  computed result.

---

## 0. Scope and verdict

Work 2-28 left 378 overlapping root pairs outside its exact-footprint
length-two diamonds.  This work takes exactly its recommended next finite
cut.  From the two first-move targets it searches both branches through at
most two further moves, matches exact canonical labelled-mesh endpoints,
and retains every path pair at the first common bidirectional depth.

The search verdict is:

```text
unresolved Work-2-28 input pairs                    378
  resolved in the exact opposite-support tier        20
  resolved only in the closed one-ring tier          322
  still unresolved at this declared bound             36

raw minimal path pairs                            20,212
common canonical endpoint orbits                   4,393
```

Every found meeting has residual branch depths `(2,2)`, hence total branch
length three including the root move and a six-edge polygonal boundary.
The 36 misses occur in the two grid rows (18 per policy).  They mean only
“not found at residual depth two in the closed one-ring,” never “no
resolution exists.”

After complete representative/canonicalization and orientation closure, the
20,212 presentations glue to 4,115 global polygon orbits:

```text
orientable singleton coefficient orbits            1,869
orientable varying coefficient controls               837
branch-reversal-fixed controls                       1,409
total                                                4,115
```

Only the 1,869 orientable singleton relations are adjoined.  The resulting
larger sparse complex still makes the full curvature cochain an **integral
edge coboundary**.  Thus no nontrivial P6 cohomological obstruction is
promoted.

## 1. Phi-blind bounded search

The search stage never evaluates `Phi`.  For each unresolved unordered root
pair `(A,B)`, it applies the two root moves and enumerates legal continuation
paths of residual depth at most two.  Endpoints are compared by the exact
canonical `(face_tuple, labels)` key.

Two support tiers remain disjoint in the report.

1. The **exact tier** permits, on each branch, only the surviving old support
   of the opposite root move.  Vertices born along that branch are permitted
   automatically.
2. Only after exact-tier failure, the **one-ring tier** permits old vertices
   in the closed source one-ring of the two root supports.  An accepted path
   must still collectively cover the surviving opposite support.

Returns to the source canonical key and adjacent canonical backtracks are
excluded.  Consequently a move followed by its inverse cannot masquerade as
a coherence relation.  The finite constructor holds 886 support-sensitive
frontiers and 2,864 guarded child menus; every retained step carries the
original move-certificate digest.

The carrier/policy census is:

```text
triangle, founding square, dT3-on-T2    0 input pairs (both policies)
octahedron-on-T2 inert                  1 exact + 53 one-ring
octahedron-on-T2 letter                 1 exact + 53 one-ring
grid-on-T2 inert                        9 exact + 108 one-ring + 18 misses
grid-on-T2 letter                       9 exact + 108 one-ring + 18 misses
```

The row path-pair totals are respectively 2,296, 2,076, 7,920, and 7,920.
All 11,680 distinct retained two-step branches replay legally to their
recorded canonical endpoints.

## 2. Minimality and completeness at the declared cut

For each tier the constructor groups accepted paths by canonical endpoint,
forms every cross-branch pair at a common key, orders candidates by

```text
(sum of residual branch depths, maximum residual branch depth),
```

and retains the complete first stratum.  There are no depth `(1,2)` or
`(1,1)` meetings in this cut: all 342 resolutions first occur at `(2,2)`.
The exact tier contributes 20 pairs with eight raw minimal path pairs each;
the much larger one-ring multiplicities are serialized as a complete
profile rather than collapsed to one chosen witness.

The independent probe rebuilds both support-tier frontiers, re-intersects
their endpoint maps, and obtains the same 20/322/36 classification, all
20,212 path pairs, and all 4,393 endpoint orbits.  It then replays each
distinct branch without trusting the stored endpoint field.

## 3. Polygon relations, curvature, and orientation descent

Each accepted path pair gives two directed three-edge quotient paths.  The
relation constructor includes:

- every source-order correction difference from the complete Work-2-27
  representative-state inventory;
- every independent automorphism of each canonical intermediate node;
- birth-transport extension after every continuation move;
- the transition anomaly of each quotient edge; and
- canonical branch-order orientation, with branch exchange negating the
  scalar.

This closure produces one branch-variant state per raw presentation in this
fixture (20,212 total) and 4,115 global relation keys.  No varying orbit is
assigned a selected coefficient.

The orientable singleton coefficient profile, in units of
`2*alpha*beta`, is:

```text
coefficient       -2    -1      0    +1    +2
relations          16    23   1,727    10    93
```

Thus 142 of the 1,869 new free relations carry nonzero curvature.  The 837
orientable varying controls split into 241 size-two and 596 size-three
coefficient orbits.

The first exhaustive pass exposed 1,409 relations whose two directed edge
sequences are identical after quotienting.  Branch exchange therefore fixes
the presentation while reversing orientation.  Their coefficient sets are
explicitly closed under `k -> -k`; they are retained as isotropy/descent
controls and never adjoined as free integral 2-cells.  This is required even
when a fixed orbit contains nonzero values: 1,309 fixed relations have the
singleton orbit `{0}`, while 100 have sign-closed size-three orbits.  These
1,409 keys account for 4,680 rooted presentations.  The orientable varying
sector is likewise retained only as a control.  All coefficients remain
integral multiples of the measured even-kernel generator
`2*alpha*beta`.

## 4. Enlarged sparse complex and exact class calculation

The 1,869 orientable singleton polygons are appended after all 278 Work-2-28
2-cells.  Existing four cubical 3-relations retain their indices and
boundaries; no unconstructed polygon syzygy is silently added.  Every new
polygon boundary is reconstructed as the signed difference of its two
directed paths.  Direct integral accumulation gives both chain identities.

The enlarged free complex is:

```text
                    generators       boundary rank
C0 (nodes)                 969               -
C1 (edge orbits)         2,495             967  (partial_1)
C2 (old + polygons)      2,147           1,387  (partial_2)
C3 (old cubes)               4               4  (partial_3)

rational Betti ranks b0..b3 = (2, 141, 756, 0)
```

The large `b2` is a rank statement for this deliberately relation-incomplete
sparse complex, not a claim that 756 classes survive in a full
Pachner/Squier complex.  The old cube evaluations remain zero, so the
augmented curvature is closed.  Exact rational rank, Smith saturation, a
full-rank minor, and a replayed integral edge primitive certify that the
augmented cochain lies in the integral image of `partial_2`.  Its class is
therefore zero on this finite complex.

The augmented coefficient profile is:

```text
coefficient       -2    -1      0    +1    +2
2-cells             18    23   2,001    10    95
nonzero support                                      146
```

All 1,387 nonzero Smith diagonal entries are units, and the selected
full-rank minor has determinant `+/-1`.  The explicit edge primitive has
support 260, maximum absolute coefficient 2, and `l1` norm 497.

## 5. Process log and decisions

1. **Support enlargement is explicit.**  Exact and one-ring outcomes are
   separately serialized; no one-ring witness is reported as exact.
2. **Minimal means all minimal witnesses.**  The constructor retains 20,212
   path pairs, not one lexicographic path per input pair or endpoint.
3. **Inverse cancellation is not coherence.**  Root returns and adjacent
   canonical backtracks are rejected before endpoint matching.
4. **Curvature is downstream of search.**  The BFS is `Phi`-blind; only
   certified minimal polygons enter representative curvature measurement.
5. **Orientation stabilizers are not free cells.**  All 1,409 fixed
   relations are sign-closed controls, including the nonzero sector.
6. **Varying values are not chosen.**  All 837 orientable varying polygon
   orbits remain complete descent-failure controls.
7. **Higher relations are not invented.**  The four predecessor cubes are
   preserved; the measured `b2=756` flags the missing polygon-syzygy scope.
8. **Integral exactness is not inferred from rational membership.**  Smith,
   minor, and explicit primitive checks decide the zero-class verdict.
9. **D1** — ledger id `homology.phi-long-resolutions`; insertion is strictly
   additive (all 133 prior records/artifact entries compare value-identically
   with `git HEAD`).
10. **D2** — Experiment 228 passes all 38 gates; its deterministic digest is
    `0ffad5a9aaaeaf839fdc1f717b8f2d72197b496e76c3a2b5ff637ac38964f534`.
11. **D3** — the independent review passes all six findings.
12. **D4** — targeted Work-2-28 regression and static source checks pass.

## 6. Exact experiment gates

Experiment 228 checks:

- the complete 378-input, 20/322/36 support-tier census and all ten frozen
  carrier/policy rows;
- residual minimality, opposite-support coverage, anti-backtracking, all
  20,212 path pairs, 4,393 endpoint orbits, certificate seals, and branch
  replay;
- all 4,115 relation orbits, complete representative/automorphism closure,
  the stable/varying/fixed partition, fixed-orbit sign closure, and exclusion
  of both control sectors from the free complex;
- exact generator/rank/Betti data, both chain identities, closedness, Smith
  saturation, rational membership, and the integral primitive verdict;
- field tampering, re-sealed semantic forgery, frozen imports, a Phi-blind
  search boundary, pyflakes, matrix/cochain/relation digests, and
  deterministic serialization.

## 7. Independent review record (read-only attack)

`experiments/review228_probe.py`, six findings, all recorded:

| id | finding | disposition |
|---|---|---|
| R1 | independently rebuilds both frontier tiers and reproduces the 20/322/36 split, all minimal path pairs, and every endpoint orbit | recorded |
| R2 | replays all 11,680 distinct two-step branches from guarded child menus to their exact canonical endpoints | recorded |
| R3 | independently reclassifies all 4,115 relation-value keys into orientable singleton, orientable varying, and sign-closed branch-fixed sectors | recorded |
| R4 | rebuilds every appended polygon boundary and directly reproduces both integral chain identities | recorded |
| R5 | two independent prime-field sparse eliminations reproduce the boundary and augmented ranks; graph components reproduce `rank partial_1` | recorded |
| R6 | an independent unit-pivot integer solve agrees with the class verdict; re-sealed forgery, imports, pyflakes, and serialization pass | recorded |

Disposition: no module-side defect found after the fixture-name test repair;
the enlarged cochain remains an integral coboundary.

## 8. Nonclaims

This is exhaustive only for the 378 frozen Work-2-28 input pairs, residual
depth at most two, and the two declared support tiers.  The 36 grid misses
may have deeper or broader-support resolutions.  No full critical-pair
completion, confluence, asymptotic bound, pentagon/hexagon classification,
or completeness of polygonal 2/3-relations.

The 1,409 branch-fixed controls are not a full orbicellular torsion theory;
their nonzero values do not define free integral cochains.  The 837 varying
orbits receive no chosen scalar.  The rank `b2=756` belongs only to the
declared sparse complex with four predecessor cubes.  The zero class does
not retract Work 2-27's local representative-groupoid obstructions; it says
the descended stable curvature is an edge coboundary after this enlargement.

No move invariance or repair of `Phi`; every measured coefficient remains in
the even, F2-invisible direction.  No Z labels on non-orientable carriers;
no state sums (W43), `K^vee` (P9), covers (P3), rewrite completion (P4),
arithmetic-move combination (P12), `Phi` recovery (W58), succinctness (W91),
or dimension-3 claim; constructor stance throughout.

## 9. Recommended next scope (charter §9 ordering)

Finish the bounded P6 coherence branch without conflating depth and support:

1. Attack only the 36 grid misses with an automorphism-quotiented
   meet-in-the-middle search at residual depth three in the existing closed
   one-ring.  If any remain, declare and report a two-ring enlargement as a
   separate tier rather than silently widening support.
2. Retain every first-depth witness, close its full representative and
   orientation orbit, and append only orientable singleton relations using
   the same `2*alpha*beta` unit and replay gates.
3. More importantly, enumerate the smallest **relations among the 1,869 new
   polygon cells** (overlapping polygon fillings and commuting
   polygon/square prisms).  The current four old cubes cannot be treated as
   complete higher coherence, and the measured sparse `b2=756` makes this
   the next algebraically meaningful completion cut.
4. Recompute exact ranks and the integral class after both additions.  If
   this bounded completion stabilizes without a nonzero class, close this P6
   branch honestly and return to the charter's deferred P4 local-cycle
   rewrite/combined-move prerequisites rather than extending depth without a
   declared stopping rule.

P12 terminal questions remain behind their prerequisite fixtures.  No open
obligation registered.
