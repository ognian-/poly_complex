# Work 2-26 — Overlapping critical pairs:
exact residual diamonds, lift-dependent curvature, and eight six-lift-stable candidates

Status: complete.  Twenty-fifth implementation chunk of the lineage-2
charter (`work2-1.md` path P6 continuation; `work2-25.md` §8 named
this exact next cut: enumerate overlapping guarded root moves, certify
residual branches from support/birth data and endpoint equality, and
apply the quotient-curvature/holonomy battery without assuming a
pentagon or hexagon).  Scope selected, executed, independently
reviewed, and logged here.  One ledger row inserted
(`homology.phi-overlap-coherence`, now 131 records); no prior
lineage-2 module, experiment, or log touched.  The predecessor suite
`exp201`–`exp224` re-ran PASS after the chunk; together with the
complete 43-gate `exp225` run, the full lineage through Work 2-26 is
green under the documented activated `apoly` environment and project
import path.

Date: 2026-08-25

Artifacts:

- `apoly/phi_critical_coherence.py` — birth-aware residual-footprint
  certificates, complete overlapping-pair inventory, deterministic
  provenance-maximal endpoint isomorphisms, `CriticalDiamondRow`, six
  transported source lifts, node-gauge attacks, complete public replay,
  `CriticalCensusRow`, and `critical_coherence_table`;
- `experiments/exp225_phi_critical_coherence.py` — deterministic,
  fail-fast experiment (§A–§F, **43 gates**, approximately 37 minutes
  including complete public replay of all diamonds);
- `experiments/review225_probe.py` — independent read-only review
  (R1–R6, approximately 21 minutes; §7);
- `work2-26.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope and exact residual rule

Work 2-25 exhausted 206 rooted pairs with disjoint closed supports and
found all of them flat.  This work takes every remaining unordered
pair of distinct guarded root moves whose closed supports overlap.  It
does **not** assume that the resulting coherence is a square, pentagon,
or hexagon.  Instead, after each first move it enumerates every legal
one-step continuation and admits a pair of continuations only when an
exact residual certificate succeeds.

For root moves `A,B`, let `S_A,S_B` be their Work-2-25 closed supports.
After applying `A`, a continuation `B_A` is a residual of `B` exactly
when:

```text
old_support(B_A) = S_B intersect vertices(after A),
new_support(B_A) subset births(A),
support(B_A) subset S_A union S_B union births(A).
```

The mirrored rule holds after `B`.  Both continuations must be legal
under the frozen constructors, and the two raw endpoints must be
canonically equal as labeled meshes.  `Phi` is never used to select a
continuation or endpoint.

This is deliberately an **exact-footprint length-two residual slice**.
It is stronger than merely asking for equal endpoints, but it is not a
claim that every overlapping critical pair has a length-two
resolution.

## 1. Complete overlap and residual census (§A–§B)

Across the same five frozen carriers and two policies as Work 2-25,
the 142 guarded root edges produce:

```text
overlapping root pairs                          2,166
  1-3 / 1-3                                      276
  1-3 / 2-2                                    1,056
  2-2 / 2-2                                      834

root pairs with >=1 exact residual resolution  1,788
unresolved at exact-footprint length two          378
pairs with two distinct resolutions                90
admitted residual diamonds                      1,878
```

Every admitted endpoint group contains one residual pair.  The 90
multi-resolution root pairs reach two different endpoint groups; the
maximum is two resolutions per pair.  Exactly five residual types
occur:

```text
root pair                  residual branches             cells
1-3 / 1-3                  1-3 / 1-3                       276
1-3 / 1-3                  2-2 / 2-2                        90
1-3 / 2-2                  2-2 / 1-3                       900
2-2 / 2-2                  2-2 / 2-2                       588
2-2 / 2-2                  3-1 / 3-1                        24
total                                                       1,878
```

The last row is the requested inverse interaction: no root `3-1`
move exists on the frozen fixtures, but 24 overlapping flip pairs
resolve by a `3-1` move on each branch.  This type was discovered by
the constructor, not inserted as an assumed polygon relation.

The triangle and founding-square rows have one root move and therefore
no pair.  Both tetrahedron policies have 6 overlapping pairs and 12
diamonds.  Each octahedron policy has 186/132/144
overlapping/resolvable/diamond counts; each grid policy has
891/756/783.

## 2. Explicit endpoint isomorphism and provenance holonomy (§A, §D)

Canonical endpoint equality alone supplies an isomorphism, but using
the same canonicalization on both branches would make endpoint
holonomy identity by construction.  This work therefore chooses an
explicit map without consulting `Phi`:

1. label each surviving source vertex by its old identity;
2. label new vertices by whether they were born by root/residual move
   `A` or `B`;
3. enumerate every label-preserving endpoint isomorphism;
4. maximize preservation of old/birth provenance, then take the
   lexicographically first maximizer.

All automorphism candidates are complete: the frozen canonical-form
search already imposes the 200,000-renumbering scale guard.  For
runtime, automorphism groups are cached on the exact canonical labeled
mesh and transported back to each numbering; the tetrahedron row
digests were checked byte-for-byte against the uncached constructor.

This non-tautological map finds **22 nonidentity endpoint permutation
holonomies**:

```text
cycle type                         count
(2,2,1,1)                              2
(2,2,2,1,1)                            2
(2,2,2,2,1,1,1)                       18
```

Their cycle types are unchanged on every one of the six transported
source lifts.  Nevertheless every endpoint holonomy has zero `Phi`
value and zero value-carrying Koszul face-sign activity, both at the
canonical source and on all lifts.  Thus the permutation holonomy is
real combinatorial data but is invisible to the present `Phi` target.

## 3. Fixed-representative quotient curvature (§C, §E)

For each diamond, canonicalization occurs after every boundary edge,
as in Work 2-25.  With branch order `A;B_A` versus `B;A_B`, record:

```text
kappa_a = (edge transition anomalies on A;B_A)
          - (edge transition anomalies on B;A_B),

kappa_m = the same oriented sum of move defects,

kappa_q = the same oriented sum of corrected quotient changes.
```

Every cell enforces

```text
kappa_q = 0,                  kappa_a + kappa_m = 0.       (1)
```

Unlike the support-disjoint sector, the fixed canonical
representatives produce **18 nonzero transition curvatures**:

```text
value                         cells
0                             1,860
-4 alpha beta                     7
-2 alpha beta                     6
 2 alpha beta                     4
 4 alpha beta                     1
```

Exactly the same 18 cells have nonzero, opposite move curvature.  All
7,512 declared fixed-boundary node-0-cochain shifts preserve
`kappa_a`.  This is the ordinary coboundary cancellation for a fixed
four-edge boundary.

However, the two **raw** length-two residual paths tell a different
story: all 1,878 raw endpoint discrepancies vanish, their raw defect
curvatures vanish, and the explicit endpoint maps have no
value-carrying face signs.  The nonzero canonical `kappa_a` therefore
arises from canonicalizing the intermediate node and selecting its
residual quotient edge, not from different `Phi` values at the raw
final endpoints.

Every recorded curvature is coefficient-wise even and zero after F2
reduction.

## 4. Source-numbering attack: curvature is often lift-dependent (§C)

Each diamond is reconstructed on the same six deterministic source
numberings used in Work 2-25.  Root moves, residual descriptors,
old-vertex footprints, and move births are transported together;
intermediate nodes are then canonicalized afresh.  This produces
11,268 lifted-diamond observations.

The decisive distinction is:

```text
825 / 1,878 diamonds take >1 curvature across six lifts;
833 / 1,878 are nonzero on at least one lift;
8   / 1,878 take one nonzero value on all six lifts.
```

Of the eight six-lift-stable candidates, seven are
`-4 alpha beta` and one is `4 alpha beta`.  They occur as one
tetrahedron-letter cell, one octahedron-letter cell, and six
grid-letter cells.  Conversely, many cells with canonical curvature
zero become nonzero on another numbering: the inert policy alone has
54 such octahedron cells and 426 such grid cells.  Ten of the 18
canonical-nonzero cells are lift-varying; only eight remain stable.

This does not contradict fixed-boundary node-gauge invariance.  A
source renumbering can carry the residual through a different
parallel edge after intermediate canonicalization, changing the
four-edge boundary itself.  The module therefore separates:

- node 0-cochain shifts on one fixed diamond — all 7,512 checks
  preserve curvature;
- transported source numberings — 825 diamonds change which quotient
  residual boundary is selected.

All 11,268 lifted raw endpoint discrepancies and all provenance-map
face-sign counts remain zero.  All lifted transition curvatures still
cancel their corresponding move curvatures as in (1).

The exact positive result is intentionally narrow:

> **Eight exact-footprint overlap diamonds carry the same nonzero
> transition curvature on all six declared source lifts and all four
> declared fixed-boundary gauge shifts.**

They are obstruction **candidates**, not yet gauge-invariant classes:
six deterministic lifts do not quantify over every possible source
numbering or every canonicalization-induced parallel-edge choice.

## 5. Process log and decisions

1. **Endpoint equality alone was too permissive.**  Joining all legal
   length-two paths gives 19,504 local endpoint matches on the larger
   rows.  The exact surviving-old/birth footprint rule reduces this to
   1,878 residual diamonds and is recorded in the public row.
2. **The first canonical probe was not the verdict.**  It found 18
   nonzero curvatures.  The six-lift attack then found 825 varying
   diamonds and separated the eight stable candidates from ten
   canonical-nonzero but lift-varying cells.
3. **Raw and quotient branches remain separate.**  Raw endpoints are
   `Phi`-equal throughout; quotient curvature can be nonzero because
   intermediate canonicalization changes the residual edge.
4. **Endpoint holonomy must not be tautological.**  The
   provenance-maximal map is chosen independently of `Phi` and
   canonical endpoint maps.  It exposes 22 nonidentity permutation
   holonomies whose `Phi` reading is nevertheless zero.
5. **No polygon was forced.**  The five actual residual types are
   reported as diamonds.  The code and claims do not rename them
   pentagons or hexagons.
6. **Complete rather than capped.**  All 2,166 overlaps and all 1,878
   admitted diamonds are included.  Each diamond receives six lifts,
   four gauge shifts, a field seal, and a second complete public
   constructor replay in Experiment 225.
7. **Safe performance repair.**  The uncached implementation repeated
   canonical-form and automorphism searches for isomorphic numbered
   endpoints.  Memoization is keyed by the exact frozen labeled mesh;
   automorphisms are enumerated on its canonical form and transported
   back.  Pre/post tetrahedron digests are identical.
8. **D1** — rooted depth-two and exact-footprint scope is declared in
   module, row, ledger, and nonclaims.
9. **D2** — ledger id `homology.phi-overlap-coherence`; insertion is
   strictly additive (all 130 prior records and artifact entries
   value-identical to `git HEAD`).
10. **D3** — Experiment 225 passes all 43 gates with serialized table
    digest
    `4a2a41e28e7a24d45016d487a8f8368f5e48824578df45bb9da4ae635285de98`.
11. **D4** — the predecessor regression `exp201`–`exp224` passes;
    combined with the final Experiment 225 run, every lineage
    experiment through `exp225` is green.

## 6. Exact row profile

```text
carrier                policy overlap resolve cells  canonical  vary/ever/stable  perm-hol
triangle               inert       0      0      0       0          0/0/0             0
triangle               letter      0      0      0       0          0/0/0             0
founding square         inert       0      0      0       0          0/0/0             0
founding square         letter      0      0      0       0          0/0/0             0
tetrahedron             inert       6      6     12       0          0/0/0             1
tetrahedron             letter      6      6     12       5          8/9/1             1
octahedron              inert     186    132    144       0         54/54/0            0
octahedron              letter    186    132    144       7         67/68/1            2
grid-on-T2              inert     891    756    783       0        426/426/0           0
grid-on-T2              letter    891    756    783       6        270/276/6          18
totals                          2,166  1,788  1,878      18        825/833/8          22
```

`canonical` is the number of nonzero canonical transition
curvatures.  `vary/ever/stable` refers to the six source-lift
curvature profile.  `perm-hol` counts nonidentity provenance endpoint
permutations, not nonzero `Phi` values.

## 7. Independent review record (read-only attack)

`experiments/review225_probe.py`, six findings, all recorded:

| id | finding | disposition |
|---|---|---|
| R1 | probe-local guarded enumeration and exact old/birth footprint join reproduce 2,166 overlaps, 1,788 resolvable pairs, 90 multi-resolution pairs, 1,878 diamonds, and all five type counts | recorded |
| R2 | independent quotient endpoint subtraction on all diamonds reproduces the 18 canonical values and `-4/-2/+2/+4` profile; independently summed move curvature cancels | recorded |
| R3 | all 11,268 module lift certificates attacked: 825 vary, 833 are ever nonzero, eight remain nonzero on six lifts; all corrected/gauge/parity screens pass | recorded |
| R4 | independent provenance endpoint-map construction on all 1,878 cells reproduces 22 nonidentity permutations in the three cycle types; every `Phi` value and raw face-sign count is zero | recorded |
| R5 | stable and varying witnesses replay; field-tampered and re-sealed semantic forgeries fail | recorded |
| R6 | frozen imports only; no sympy; pyflakes clean; tetrahedron-letter census replays deterministically | recorded |

Disposition: no module-side defect found; no change to the constructor,
census, bounded verdict, or ledger status.

## 8. Nonclaims

No move-invariance or repair claim for `Phi`.  The 18 canonical
curvatures are not all invariants: ten change across the six declared
lifts, and 815 additional canonical-zero cells become lift-varying.
The eight stable values are **six-lift-stable candidates**, not a proof
of invariance under every source numbering, every canonicalization
transport, or the full quotient groupoid.  No cohomology class,
nontrivial `H_1/H_2`, universal obstruction, or all-critical-pair
classification is claimed.

The 378 unresolved overlaps are unresolved only by an exact-footprint
single residual move on each branch; longer resolutions may exist.
No deeper root, residual length above one, non-exact footprint,
pentagon, hexagon, higher coherence, confluence, completion, or
asymptotic claim.  The 22 nonidentity endpoint permutations have zero
`Phi` value and are not promoted to a `Phi` obstruction.  No Z labels
on non-orientable carriers; no state sums (W43), `K^vee` (P9), covers
(P3), rewrite-system completion (P4), arithmetic-move combination
(P12), `Phi` recovery (W58), succinctness (W91), or dimension-3
claim; constructor stance throughout.

## 9. Next steps (charter §9 ordering)

The next P6 cut is now sharply focused: the **complete
automorphism-orbit/representative-groupoid attack on the eight
six-lift-stable candidates**.

1. Replace the six deterministic source lifts by the finite set of all
   canonicalization-induced intermediate automorphism and parallel-edge
   choices.  Work on canonical automorphism orbits rather than naively
   enumerating all `n!` source numberings.
2. Compute the complete curvature orbit for each of the eight
   candidates.  A singleton nonzero orbit is eligible for promotion to
   a genuine quotient/gauge obstruction; an orbit containing zero
   falsifies the candidate.
3. Run the same orbit computation on the 825 known varying cells as a
   completeness/control screen and explain precisely which parallel
   residual-edge action changes curvature.
4. Only if a nonzero orbit survives should the lineage construct a
   cochain/cohomology class on a larger critical complex.  Otherwise,
   extend the 378 unresolved pairs to longer residual paths before any
   higher-polygon terminology.

P12 terminal questions remain behind their prerequisite fixtures.
No open obligation registered.
