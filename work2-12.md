# Work 2-12 — The widened separation table: the shadow closure and
the same-complex embedding row

Status: complete.  Eleventh implementation chunk of the lineage-2
charter (`work2-1.md` path **P11 continuation**; the cut of
`work2-11.md` §9 step 1).  Scope selected, executed, adversarially
reviewed, and logged here.  One ledger row inserted
(`homology.level-refinement`, now 117 records); no prior lineage-2
module, experiment, or log touched.

Date: 2026-08-21

Artifacts:

- `apoly/level_refinement.py` — `shadow_of` (the triangle-generated
  subcomplex), the 132-member payload-fiber slice with full replay,
  the closed-library shadow/payload screen, the dihedral
  cycle-system isomorphism witness, the lk landscape distributions,
  the abstract-vs-embedded row, and the widened table;
- `experiments/exp211_level_refinement.py` — one deterministic
  fail-fast experiment (§A–§G), 40 s, byte-identical across runs;
- `work2-12.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

Work 2-11 §9 step 1 fixed this cut: "**P11 continuation**: widen the
table — strictness pairs at coarser fixtures … the honest closure is
the free-edge/isolated-vertex mechanism plus labelled Layer-A pairs
where equal Φ_M meets different homology), and the embedded-vs-
everything direction (two embeddings of the *same* complex with
different extrinsic profiles)".  Both directions are delivered, as
Direction 1 and Direction 2 below, plus the measured landscape that
Direction 2's scouting produced.

## 1. Direction 1 — the shadow closure of `phi-vs-hom`

The labelled *generic* descent of the frozen Work-2-3 evaluator
(every vertex its own variable) is the strongest arithmetic reading
available.  Measured content:

- **The slice.**  Every complex on the fan disk's five vertices plus
  at most one spare vertex (present even in isolation) carrying the
  fan's triangle list: **132 members**, deterministically enumerated.
  All 132 carry **one** labelled generic payload and **one** unit
  payload; **one** shadow; **both vertex counts 5 and 6** (Layer A
  cannot even see the vertex count); a betti spectrum of **ten**
  distinct graded vectors `(1,0,0)…(1,6,0)` and `(2,0,0)…(2,2,0)`,
  χ from −5 to 2, H₂ = 0 throughout.  The Work-2-11 row-1 pair is a
  member — the slice subsumes that row's agreement side.
- **The closed library.**  T², RP², N₂, S², Σ (all closed-surface
  screened): each equals its shadow, and the five labelled generic
  payloads are **pairwise distinct**.  So for shadow-equal complexes
  the strongest reading is injective — no strictness pair exists
  without free geometry.

> Together: the phi-vs-hom strictness mechanism is **exactly the
> shadow complement** — necessary (the closed library) and
> sufficient (the slice).

- **The descents differ in strength, honestly recorded:** the unit
  descent collapses T² with Σ (both payloads `Integer(18)`); the
  blindness claims hold under both descents.
- **The recovery route** (review R4): the payload's *display string*
  parses back to exactly the triangle list — the injectivity
  mechanism measured through a second artifact.

## 2. Direction 2 — extrinsic vs abstract isomorphism

The frozen Work-2-10 Hopf witness pair (4-cycle ⊔ 5-cycle, lk = 1)
and the **first** unlinked (4, 5) pair of the deterministic
enumeration in the same frozen mesh (lk = 0) are placements of the
**same abstract complex**:

- an explicit **dihedral per-component isomorphism witness** is
  measured (bijective, full two-way edge correspondence; no
  classification cited) — identical union betti (2,2,0), identical
  canonical graph-ring tables;
- the complement betti tables **agree** ((1,2,1,0) both,
  order-independent under component swap): Alexander does not
  separate these embeddings;
- the extrinsic data separates: **lk 1 vs 0** and complement cup
  anchors **swapped vs zero** — the anchor *is* lk (three routes in
  review: direct, role-swapped, cup anchor).

> `~_embedded` is strictly finer than abstract isomorphism of the
> complex: even full abstract iso + identical ambient mesh + equal
> complement graded homology does not determine the embedding's cup
> algebra.  W45's shape at full strength — the **same** complex,
> placed twice.

## 3. The measured landscape (fixture-relative)

- **(3,3):** all **139** vertex-disjoint triangle pairs of the mesh
  have lk = 0 — no two triangles link in this mesh; a strictness
  witness needs cycles of length ≥ 4.  (A negative, honestly scoped
  to this fixture.)
- **(4,5):** **166** disjoint pairs, lk ∈ {0: 164, 1: 2} — both
  extrinsic behaviours realized on one abstract type in one mesh;
  the frozen Hopf pair is **re-found** by the search as an lk = 1
  instance.
- The mesh 1-skeleton carries exactly **one** triangle that is not a
  2-face (the main diagonal (0,4,8)); the cycle library is honestly
  larger than the face list, and all lk measurements live on the
  1-skeleton (review R11).

The widened chain, as sets of pairs:

    ~_embedded ⊂ ~_iso(abstract) ⊂ ~_ring ⊂ ~_hom ⊂ ~_Phi

with the new row certifying the first inclusion's strictness, the
Work-2-11 row 3 the second (equal rings, different types), the
Work-2-11 rows 1–2 the rest, and the 2-11 bonus outside.

## 4. Process log and decisions

Self-caught defects, all draft-side (the module's final form is
clean; pyflakes clean throughout):

- (1) The first `_fiber_complex` dropped the *isolated* spare vertex
  (the r = 0 member) — silently shrinking the spectrum to seven
  vectors and losing the vertex-count blindness; the member key's
  vertex count is now authoritative.  (2) The splice
  `sorted(tuple) + (tuple,)` type error, then a convoluted
  conditional rewrite, then the clean two-branch form.  (3) The
  equal-signature `_disjoint_pairs` double-counted unordered pairs
  (nested loops over the same list); now positional `combinations`.
  (4) A leftover junk `contains_row1` condition (dead `or` clause).
  (5) `ch_alexander`'s import inside the function moved to the top.
  (6) Experiment-side: the recurring `"""` collision; f-strings
  without placeholders; and **two vacuity failures in the gates
  themselves** — G1's "forged" betti (2,2,0) was accidentally the
  true union betti, and G7's "tampered" lk (0,) was the right side's
  true value; both retargeted (signature tamper; left-side lk
  tamper) after the tamper-differs assertions fired — the vacuity
  discipline catching its own gates.

Decisions:

- **D1** — the fiber measurement is a *bounded slice* (one spare
  vertex), explicitly labelled as a certified sub-family of an
  infinite fiber; no exhaustion claim.
- **D2** — the abstract-type certificate is a *measured witness*
  (dihedral matching, two-way edge check), not a citation of cycle
  classification; unequal signatures return `None` fail-closed.
- **D3** — Alexander agreement is recorded as *non-separating
  measured content*, not as a row level; the row separates on
  (lk, cup anchor) only.
- **D4** — landscape distributions are full sweeps with first-found
  examples stored deterministically; the (3,3) negative is scoped
  fixture-relative.
- **D5** — the unit-descent collision (T²/Σ) is recorded as engine
  content, never interpreted as classification.

Runtime 40 s; two runs byte-identical; exp201–210 re-run
byte-identical to their pre-Work-2-12 state (no prior module
touched).

## 5. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 | fresh highest-pivot elimination over all 132 members: spectrum identical | recorded |
| R2 | χ = b₀ − b₁ + b₂ on every member (fresh route) | recorded |
| R3 | direct frozen-engine payloads (bypassing the 2-11 helper) on the isolated-spare and all-spare-edges members: equal | recorded |
| R4 (review miss) | my display-string probe compared ordered tuples; sympy prints terms in its own order — set comparison recovers the triangle list exactly | probe repaired; no module defect |
| R5/R5b | five generic payloads pairwise distinct (direct route); the T²/Σ unit collision re-verified | recorded |
| R5b (review miss) | a stray pair of parentheses in my expected payload shape | probe repaired |
| R6 (review miss) | a double index (`entries[0][1][0][0]`); with the fix, lk by role swap AND cup anchor: three routes agree | probe repaired |
| R7 | the dihedral witness re-verified independently (bijective, both edge directions) | recorded |
| R8 | brute vertex-triple enumeration: 37 triangles, 139 disjoint pairs, full lk sweep {0: 139} — the negative replays independently | recorded |
| R9 | the (4,5) distribution re-measured in right-major order: {0: 164, 1: 2} | recorded |
| R10 | Alexander tables order-independent and equal: (1,2,1,0) | recorded |
| R11 (review miss) | my "non-face triangles" count compared edge-tuples against vertex-triples (37 vs everything); repaired, the true count is **one** non-face triangle, the diagonal (0,4,8) — recorded as honest content | probe repaired; content recorded |

Disposition: four probe-side errors (R4, R5b, R6, R11), all caught
by the data itself and repaired in the probes; no module defect.
R1–R3, R5, R7–R10 recorded as positive backing.

## 6. Nonclaims

- The forward chain inclusions, the classification of closed
  surfaces, Alexander duality (the frozen lk engine), and the AW cup
  formula are citations.
- The slice is a bounded certified sub-family of an infinite fiber;
  no exhaustion claim.  The (3,3) negative is fixture-relative.
  Alexander non-separation is measured for the two row systems only.
- F₂ only; no link or knot classification beyond measured lk; no
  integral, framed, or `Phi_M` statements (no move-invariance —
  Work 2-3 measured the opposite); the unit-descent collisions are
  recorded, not classified; the non-face triangle is a 1-skeleton
  measurement, not a geometric feature claim; constructor stance
  throughout.

## 7. Next steps (charter §9 ordering)

1. **P11 tail** (the natural next chunk): the table's remaining
   honest gap — a *labelled* Layer-A separation pair among closed
   fixtures is impossible (payload injective, §1), so the coarser
   arithmetic direction runs through the *unit* descent and the
   `Phi_M` presentation level (Work 2-3's move calculus): a measured
   row "equal Φ_M under moves, different labelled payloads" would
   close the arithmetic column from the other side.  Alternatively:
2. **P12(i) scouting** (optional small chunk): homology realization
   of `(H, λ)` on the fixture library (every 2-dimensional `(H, ω)`
   the engines can state is already realized by S², RP², T², K, Σ₂
   and the slice's (b₀,b₁,b₂) spectrum) — a realization certificate
   as the capstone.
3. P9 tail (boundary-torus representatives) and P2/P5 certificate
   paths remain available; no open obligation registered.
