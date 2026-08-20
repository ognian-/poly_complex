# Work 2-21 — The three subdivision remedies over Z: the falsifier
suite where the even defects live

Status: complete.  Twentieth implementation chunk of the lineage-2
charter (`work2-1.md` path P6 continuation; `work2-20.md` §8 named
this the natural Z-flavoured probe of the move-invariance problem).
Scope selected, executed, adversarially reviewed, and logged here.
One ledger row inserted (`homology.phi-z-remedies`, now 126 records);
no prior lineage-2 module, experiment, or log touched (exp201–219
re-run PASS after the chunk).

Date: 2026-08-22

Artifacts:

- `apoly/phi_remedies_z.py` — `MacrofaceCarrierZ` (the two-level
  carrier with the polygon fold along the Work-2-3 canonical tuple,
  `MeshCertificateZ`/`SemanticCertificateZ` with the drift identities
  identity-replayed at construction, `polygon_permutation_row`),
  `MuCarrierZ`/`MuCertificateZ` with the guarded conservation law and
  the frozen Z distribution families (`uniform_carry_census`),
  `SignedPatch` (corrections as signed 2-chains; `monomial_factors_z`,
  `signed_monomial_patch`, `tetra_patch_z`, `universal_patch_z`),
  `CorrectionCertificateZ`/`CorrectedProcessZ` (the port rule, the
  disjoint cumulative process), and `classify_remedies_z`
  (`ZRemedyFalsification`) cross-checked against Work 2-20's
  `classify_z_defects`;
- `experiments/exp220_phi_remedies_z.py` — one deterministic
  fail-fast experiment (§A–§H, **32 gates**, ~9 s), byte-identical
  runs;
- `experiments/review220_probe.py` — the independent read-only review
  (R1–R8, §6);
- `work2-21.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

Work 2-20 §8 retired the repair-D2 deferral and listed two remaining
directions: the P6 move-invariance central open problem — "whose
natural next probe is now Z-flavoured: the Work-2-6 remedy falsifier
suite over Z, where the even defects live: do the macroface/µ-transfer/
correction remedies still restore Φ when the correction must cancel
*odd and even* parts separately?" — and the P12 six terminal questions
(declared long targets behind prerequisite fixtures).  This work takes
the P6 probe: bounded (the Work-2-6 constructions and the Work-2-20
machinery are both frozen and immediately reusable), and it is the
first slice of the central problem that the new Z layer makes
askable.  Nothing else leaked in (nonclaims §7): the P12 fixtures are
untouched, and no state sum, cover, or rewrite system is defined.

## 1. Remedy 1 — semantic macrofaces over Z (§A–§B)

- **The polygon fold convention (frozen).**  `m(P)` folds along the
  Work-2-3 canonical face tuple — triangles ascending (the Work-2-20
  convention), n-gons the lex-smallest rotation/reversal
  representative.  The **polygon permutation law** is measured on all
  permutations of arity-3/4/5 witnesses (6/24/120): every reordering
  reproduces the value up to the Koszul sign of the induced
  permutation on the odd-degree labels; the **reversal sign** is −1 on
  T²/Σ₂ (two odd labels trade places) and +1 on S² (no odd labels) —
  the rotation/reversal identification of Work 2-3 hides exactly this
  over F₂ (the invisibility control re-run on the 4-fold pattern).
- **Mesh moves are still totally invariant** — the semantic
  evaluation domain is untouched — while the diagnostic drifts by the
  signed defect **with the inert vertex read as the unit**: the square
  quad's mesh flip drifts β−α (its mod-2 shadow the Work-2-6
  Θ(1,β,α,1)); the inert stellar drifts 1+α; the collapse −1−α
  (identity-replayed at certificate construction, fail-closed).
- **The separation identity (the headline)**:
  `Θ_Z(1,a,b,c) = diag drift + 2·killed`, asserted on every
  quadruple of every box (fail-closed).  Over F₂ the Work-2-6 claim
  "the diagnostic drifts by Θ" is exact; over Z the two differ by
  exactly twice the killed face's value — **the "drift = Θ"
  identification is an F₂ phenomenon**, separated here on every
  quadruple (T²: 80/625 for 1-3, 124/625 for 2-2).
- **The semantic stellar.**  On triangles the drift equals
  `stellar_defect_z(a,b,c,u)` (identity-replayed); the founding
  square's 1-4 at u=1 reproduces the Work-2-6 F₂ value 1+α+β
  *exactly*, while u=α exhibits the even term: α−2αβ.  The n-gon
  drift is recorded formula-free (quads/pentagons re-derived
  independently by the review R2).
- **Fixtures.**  The tetrahedron boundary's Φ_sem equals its Φ_Z
  (α+β+2αβ); the octahedron quad coarsening gap is
  **−1−2α−2αβ** — even-dominated: its mod-2 shadow is the Work-2-6
  gap (1), the even part is new Z data.  The macroface layer reduces
  mod 2 onto the frozen `phi_remedies.MacrofaceCarrier` fixture
  (square).

## 2. Remedy 2 — µ-transfer over Z (§C)

- **The F₂ carry dies at the guard.**  The Work-2-6 frozen flip carry
  `(total+1, 1)` sums to `total+2 ≠ total` over Z: the conservation
  guard refuses it (certificate-level gate; payload level: refused on
  every quadruple of every box).
- **No uniform carry at any arity.**  `(child+t, …, child+t)`
  conserves iff `n·t = 0`; over Z (integer coefficients) only `t = 0`
  — the census over the full box at arities 2/3/4 on all four rings
  returns 0 everywhere.  Over F₂ the even arities admitted `t = 1`
  (Work 2-6's frozen carry): the no-carry phenomenon *inverts* —
  over F₂ odd arities had no carry; over Z no arity does.
- **The antisymmetric lattice appears.**  `(x, total−x)` conserves
  for every integer choice — a full Z-lattice of transfers that F₂
  collapsed to the concentrating placements.  The frozen Z family
  records two antisymmetric carries (t = ±1) beside the concentrating
  placements; the 3-move octahedron history transfers end-to-end with
  Φ_µ invariant and a **negative weight** on a real face (−1 on
  (1,2,5)) — data, never repaired.  The naive recomputation drifts by
  exactly the signed history defect sum (β−α).
- **The disagreement set** equals the nonzero-Z-defect set on every
  box (payload level, certificate-replayed on witnesses): the remedy
  stops recomputing from labels exactly where recomputation is not
  move-invariant — now including the 26/22/4/2/51/44 even quadruples
  F₂ never saw.

## 3. Remedy 3 — correction complexes as signed 2-chains (§D)

- **The sign is real.**  The patch value must be **−defect**; over F₂
  the sign was invisible (−defect = defect).  Every value is
  recomputed from raw faces × multiplicities and screened.
- **The universal tetrahedron patch fails alone.**  Its value Θ_Z
  leaves residual exactly **2·star** (the born faces' value; the
  identities `Θ_Z = defect + 2·killed` and `Θ_Z − 2·star = −defect`
  recomputed on every quadruple): it cancels iff star = 0 — T² boxes
  470/625 (1-3) and 501/625 (2-2), counted on every ring/move.  **The
  Work-2-6 universality is an F₂ phenomenon.**
- **The Z correction is necessarily a signed 2-chain.**  The minimal
  monomial patch (one labelled triangle per nonzero monomial,
  multiplicity −c, **empty exactly when the defect vanishes**)
  restores Φ(before) on every quadruple; the *universal composite*
  (tetrahedron patch + the (−2)×star chain) also restores everywhere
  — but its chain part is label-pattern-dependent: over Z no single
  patch shape cancels every defect.  The additive union of Work 2-6
  becomes a (carrier, signed chain) pair — multiplicities may be
  negative.
- **Mass is the new datum.**  Support *and* ℓ¹-mass histograms per
  ring/move (T² 1-3: support (0:463, 1:114, 2:42, 3:6), mass
  (0:463, 1:88, 2:65, 4:9)).  **The even burden always costs mass ≥ 2**
  (min mass 2 on every ring/move box); the all-ones row defects 2
  over Z (support 1, mass 2) where the frozen F₂ defect is 0.
- **Ports.**  Under the frozen rule (patch ids above all carrier ids;
  the patch's lowest vertex merges) the substituted vertex is
  globally smallest, so value-preservation is **automatic** —
  measured on every candidate port — and the screen is kept for
  honesty.  The reordering hazard is exhibited *outside* the rule:
  substituting the fold vertex into an id between the odd pair flips
  αβ → −αβ.  (The review then found 44 genuine sign differences on a
  permuted-id mesh fixture — §6 R3b.)
- **Histories.**  The 1-3/3-1 round trip's patches carry **zero net
  value at positive mass** (supports (1,1), masses (2,2), sum exactly
  0) — the Z reading of the growth drawback; the corrected octahedron
  process restores Φ(initial) with patch values summing to −(β−α).
- **Mod-2 bridge.**  The patch layer reduces mod 2 onto the frozen
  Work-2-6 monomial patch on the full T² box (values and odd-part
  supports agree; 625 quadruples).

## 4. The falsifier table (§E)

`classify_remedies_z` over the Work-2-20 generator boxes (pt 16,
T² 625, S² 81, Σ₂ 4096 quadruples per move) plus the declared M=pt
integer box (625; the 149/380/96 splits reproduced, masses up to 32):

```text
ring    move   total  zero  even  theta-sep  tetra-naive  mu-dis  f2-ref
pt      1-3       16    11     1          2           12       5      16
pt      2-2       16    12     0          3           13       4      16
T^2     1-3      625   463    26         80          470     162     625
T^2     2-2      625   467    22        124          501     158     625
S^2     1-3       81    57     4         12           58      24      81
S^2     2-2       81    59     2         18           63      22      81
Sigma2  1-3     4096  3525    51        248         3574     571    4096
Sigma2  2-2     4096  3532    44        407         3689     564    4096
```

Every zero/even count and lex-first witness reproduces Work 2-20's
`classify_z_defects` (same box, same order — fail-closed
cross-check); µ disagreements == nonzero-defect; the F₂ carry refused
everywhere; the certificate surface (real carriers, moves, transfers,
patches — digests recomputed) replays on the lex-first witnesses plus
strided samples (16–19 per ring/move).  Engine-2 (sympy
noncommutative, a different arithmetic) recounts the full T² 1-3 row
and re-derives the quad drift formula on every box label.

## 5. Process log and decisions (self-caught defects)

1. **The drift sign** — the headline trap of this chunk, caught by my
   own identity replays *twice*: the F₂ code computes drift as
   `after + before` (−x = x over F₂); over Z it must be
   `after − before`.  The mesh builder, the semantic builder, *and
   their replay paths* each carried the F₂ form; the fail-closed
   identity replays (the semantic-stellar triangle check) caught the
   builders, and the replay failures caught the copies.  The
   experiment then caught a third instance in its own naive-drift
   comparison.  Three sign defects, one root cause — the exact F₂
   blindness this work measures.
2. **The Σ₂ monomial realization** appended a factor per generator
   *position* (including units) — fine for ≤ 2 generators (the F₂
   rings), refused for Σ₂'s 4 generators.  Fixed by skipping zero
   exponents (the fold screen still verifies +monomial).
3. **The empty-patch screen** initially applied to the universal
   composite (never empty — its tetrahedron part is always present);
   the witness replay caught it; the screen is monomial-only, as in
   Work 2-6.
4. **The witness surface for 2-2** wrongly ran a *semantic* stellar on
   a flip witness — a flip is mesh-level (Work 2-6's own verdict);
   replaced by a genuine mesh flip inside the surrounding quad cell.
5. **The port-hazard claim was wrong as stated**: I asserted ports
   "are not automatically value-neutral over Z"; under the frozen id
   layout the substituted vertex is always globally smallest, so
   preservation *is* automatic — measured, and the hazard moved to
   its honest home (outside the rule; the review then measured 44
   genuine reordering sign differences on a permuted-id fixture).
6. **Two fixture slips**: my first square-quad mesh used the boundary
   edge as its interior diagonal (constructor screen caught it), and
   the review's first permuted-id fixture still had the flipped edge
   as the two lowest ids (rebuilt around interior edge (1,3)).
7. Experiment-side: a variable clobbered by the mod-2 bridge loop;
   three garbled drafting blocks caught by pyflakes/AST before any
   run.

Decisions:

- **D1** — the polygon fold is the canonical Work-2-3 tuple (the
  n-gon extension is frozen, with the permutation law and reversal
  signs measured, never assumed).
- **D2** — the drift identities are asserted at certificate
  construction AND replay (the unit-inert defect for mesh moves; the
  signed defect for semantic stellar) — the screens that caught
  defect 1 stay.
- **D3** — the frozen Z distribution families record the conservation
  landscape honestly: concentrating placements (as over F₂) plus the
  antisymmetric carries; the F₂ carry is *offered to the guard and
  refused* (measured, never special-cased).
- **D4** — corrections are signed 2-chains with values recomputed from
  raw payloads; the "empty ⟺ zero defect" screen is monomial-only;
  the composite universal patch is recorded as label-pattern-dependent
  (no one-shape universality claim).
- **D5** — the falsifier cross-checks against Work 2-20's
  classification on identical boxes (same order), so any drift in
  either module surfaces fail-closed.
- **D6** — ledger id `homology.phi-z-remedies`; insertion strictly
  additive (verified against `git HEAD`: all 125 pre-existing records
  byte-identical).

Runtime ≈ 9 s (the falsifier dominates); two runs byte-identical;
pyflakes clean; exp201–219 re-run PASS (§8).

## 6. Independent review record (read-only attack)

`experiments/review220_probe.py`, twelve findings, all recorded:

| id | finding | disposition |
|---|---|---|
| R1 | an independent probe-local signed arithmetic (own product/merge/sign code) recounts the whole T² 1-3 falsifier row — all counts and both histograms match | recorded |
| R2 | the n-gon semantic drift re-derived independently on 80 random quads/pentagons (ascending fan folds, Koszul signs) | recorded |
| R3 | permuted-id mesh flip (edge (1,3), opposite vertex 0 below the edge): drift vs slot-letter formula with live transposition signs | recorded |
| R3b (positive) | exhaustive permuted-id search (625 label assignments): **44 genuine sign differences** between the ascending-fold drift and the slot-letter defect formula (e.g. labels (0,1,β,α): αβ vs −αβ) — the Koszul reordering sign is live over Z, invisible over F₂ | recorded as new measured data (the module records drifts raw from carriers; the formula convention is documented as slot-ordered) |
| R4 | the conservation landscape independently: uniform carries never conserve (integer scan, arities 2–4); antisymmetric transfers conserve for every integer choice (200 random samples); the F₂ carry never conserves over Z | recorded |
| R5 | the full T² 2-2 box: patch values re-derived with an independent evaluator; the composite identity Θ−2·star = −defect recomputed on every quadruple | recorded |
| R6 | beyond-builtin forgeries with honestly recomputed digests (mesh drift, µ child weight, correction multiplicity, process mass) all rejected; the outside-rule port flip re-exhibited | recorded |
| R7 | module imports only the two frozen layers (`phi_m`, `phi_z`); 105 fail-closed raise sites; no sympy | recorded |
| R7b | pyflakes clean on module and experiment | recorded |
| R8 | `remedies_z_table` full-replays identically (serialized digest stable) | recorded |

Disposition: no module-side defect found in review (the seven
construction defects of §5 were self-caught by the screens and
identity replays); R3b recorded as new measured data; no change to
scope or ledger.

## 7. Nonclaims

No invariance claim of any kind — every invariance here is the
remedy's own measured, replayed count on the declared boxes/fixtures;
Φ_M/Φ_Z themselves remain non-move-invariant (the Work-2-3/2-20
verdicts stand, and over Z the defects are larger, never smaller).
The classifications are box-scoped (the rings are infinite;
Z-multilinearity of the defects is screened in Work 2-20); no
exhaustive multi-move classification; the conservation statements
("no uniform carry", "the antisymmetric lattice conserves") are
box/integer scans, not lattice theorems; the port hazard is measured
outside the frozen rule, not a new port semantics; no Z labels on
non-orientable carriers (charter repair D2); no state sums (W43), no
K^∨ (P9), no covers (P3), no rewrite systems (P4), no arithmetic-move
combinations (P12); no Φ-recovery claims (W58); no succinctness
claims (W91 — the signed correction mass is the measured opposite);
no proof of the cited theory remedies or the fixture cohomology rings
(all measured constructions); constructor stance throughout.

## 8. Next steps (charter §9 ordering)

The Z-flavoured P6 probe is complete: all three remedies lift to Z as
measured constructions, each losing exactly its F₂-only universality
(the Θ-identification, the carry distribution, the one-shape patch)
while gaining Z-only structure (the separation identities, the
antisymmetric lattice, the signed chains and their mass).  Remaining
directions:

1. **P6 continuation**: the natural next cut is the *interaction* the
   Z layer now exposes — the correction complex's **even part as a
   standalone object** (the (−2)×star chain is a closed-even 2-chain;
   is it a boundary on the fixtures?  the Work-2-20 cap/pairing
   machinery can measure this), or the permuted-id reordering signs
   (R3b's 44 differences) organized as a cocycle on the move graph.
2. **P12 terminal questions** (long targets, behind prerequisite
   fixtures) — unchanged from Work 2-20 §8.

No open obligation registered.
