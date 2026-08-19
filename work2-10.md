# Work 2-10 — The Alexander table, meridian systems, and the cup
algebra of multi-component complements

Status: complete.  Ninth implementation chunk of the lineage-2 charter
(`work2-1.md` path **P9 continuation**; the continuation cut of
`work2-8.md` §10 step 2 and `work2-9.md` §10 step 1).  Scope selected,
executed, adversarially reviewed, and logged here.  One ledger row
inserted (`homology.complement-homology`, now 115 records); no prior
lineage-2 module, experiment, or log touched.

Date: 2026-08-21

Artifacts:

- `apoly/complement_homology.py` — cycle systems with fail-closed
  component screens; the complement as the Work-2-8 forbidden-set flag
  complex extended to 4-flags; the Alexander record; the meridian
  system (belts + belt-dual cocycle solves); the cup pairing with
  canonical H₂ bases and representative-stability; the sd² Heegaard
  weld (the Σ̃ torus, the restriction pairings);
- `experiments/exp209_complement_homology.py` — one deterministic
  fail-fast experiment (§A–§G), 3 min 25 s, byte-identical across runs;
- `work2-10.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

Work 2-9 §10 step 1 fixed this cut: "**P9 continuation**: complement
homology beyond the meridian — multi-component `B` (`dim H¹ = k`
fail-closed to the component count), meridian systems, and the
Alexander table `H̃ᵢ(S³ − A)`".  Work 2-8's nonclaims had fenced
exactly this ("no meridian *systems* for multi-component links (that is
the P9 continuation)").  All three clauses landed, plus the weld that
makes the cup algebra the bridge back to the 2-9 Heegaard datum.  §G
fences the rest: no link classification, no integral/framed
refinements, no boundary-torus constructions for general components,
no entrywise classical predictions at k ≥ 3 with nonzero linking
patterns.

## 1. Systems and complements (§A–§B)

A **cycle system** = k pairwise vertex-disjoint simple cycles in the
certified product sphere, with the component count *measured* from the
union graph and compared to the declared k — fail-closed (a bridged or
miscounted system never reaches a computation).  The **complement** is
the 2-8 forbidden-set flag filter (flags avoiding every carrier
simplex), extended to 4-flags so the full H₀…H₃ is measurable;
hereditary by construction, screened.

Six instances: mesh level k = 1 (a 4-cycle knot), k = 2 twice (the
2-8 Hopf witness pair, lk = 1 — cited, not re-searched; and a
linking-zero pair, the first hit of a deterministic search), k = 3
(the three parallel i-loops); sd² level k = 2 (the 2-9 Heegaard cores)
and k = 3 (cores plus the on-torus a-cycle).  A k = 4 mesh system is
impossible on 9 vertices (each cycle needs ≥ 3) — the ladder's honest
mesh ceiling, one reason the sd level matters.

## 2. The Alexander table (§C)

For k components the measured reduced table is **(0, k, k − 1)** with
H₃ = 0 — six of six instances MATCH.  The prediction is assembled from
**cited** Alexander duality `H̃ᵢ(S³ − A) ≅ H̃^{2−i}(A)` with *measured*
inputs: `H¹(A) = k` and `H̃⁰(A) = k − 1` from the system's own
1-complex.  H₃ = 0 is measured in every instance (the compact-with-
boundary reason is standard and cited, not re-proved).  Independent
review R1 re-derives one table with a fresh max-pivot Gauss sharing no
elimination code; R2 cross-checks χ(f-vector) = χ(betti) everywhere.

## 3. Meridian systems (§D)

For each component the 2-8 **belt** (one level finer again) is a closed
1-cycle inside the complement (screened; review R6 brute-checks
closedness and containment).  The solved meridian cocycles
`m_t ∈ Z¹(C)` with `⟨m_s, belt_t⟩ = δ_st` form the **belt-dual basis**
(identity matrix measured on every system; `dim H¹ = k` fail-closed;
`dim H₁ = dim H¹` cross-checked on both engines, review R7).

**The honest structural finding**: `⟨m_t, sd(r)⟩ = 0` for *every*
pair — the components' subdivided carriers are entirely forbidden, so
the pairing is vacuous by construction (review R3 confirms by brute set
logic: carriers ∩ kept edges = ∅).  In a multi-component complement
the components themselves are gone; **the system is characterized on
belts**.  The complement remembers the components through their
meridian classes — the Alexander-duality content made concrete, and
the honest reason 2-8's single-knot formula `lk(A,B) = ⟨α_B, A_sd⟩`
does not naively extend to systems.

## 4. The cup algebra (§E)

The Alexander–Whitney cup at cochain level on the canonically ordered
flag complex — `(α ∪ β)(σ₀ ⊂ σ₁ ⊂ σ₂) = α(σ₀σ₁)·β(σ₁σ₂)` (standard,
cited) — gives `m_s ∪ m_t` a well-defined class in H²(C) for cocycle
inputs, recorded as its pairing vector on a **canonical H₂ basis**
(`ker ∂₂` reduced mod `im ∂₃`, deterministic lex-first incremental
selection; cocycles pair trivially with boundaries, so the vector is a
complete class invariant).  Representative-stability under coboundary
perturbation is measured on every tabulated system.

- **The k = 2 classical anchor** (cited: `⟨m₁ ∪ m₂, [F]⟩ = lk mod 2`
  on the unique H₂ generator — boundary tori are homologous mod 2 in
  the exterior): Hopf pair `((0,1),(1,0))` with lk = 1; zero pair
  `((0,0),(0,0))` with lk = 0.  **The off-diagonal cup entry IS the
  linking number.**
- **The knot instance**: H₂ = 0 — nothing to evaluate on.  The F₂
  framing blindness in its smallest form; recorded, uninterpreted.
- **The three-parallel-loops instance**: all pairwise lk = 0, so the
  classical boundary-torus formula predicts the **zero class**
  (basis-independent) — measured zero on every canonical basis vector
  (premise re-measured by the frozen engine, review R10).
- Review R8: all measured matrices symmetric (the F₂ shadow of graded
  commutativity); R9: a belt of a *different* edge of the same
  component is a different set with the identical pairing —
  homological invariance, measured.

## 5. The weld (§E, sd²)

The complement of the two Heegaard cores has canonical H₂ of dimension
1, and the **sd² Heegaard torus Σ̃** (648 triangles; every 2-face in
exactly two; carriers disjoint from the cores; built as the flags of
the sd-mesh family inside the torus's simplex-index set) is an explicit
2-cycle in the complement **carrying the generator**.  Measured:

> cup on `[Σ̃]` = `((0,1),(1,0))` — the anchor value 1 =
> `lk(core₊, core₋)` = the 2-9 intersection form ω.

The **restriction route** recomputes it independently:
`⟨m₊, a₂⟩ = 1, ⟨m₊, b₂⟩ = 0, ⟨m₋, a₂⟩ = 0, ⟨m₋, b₂⟩ = 1` — exactly the
2-9 law `lk(x, core_s) = ω(x, y_s)`, now read as the meridian system's
pairings with the torus loops.  Review R5 cross-checks these against
the **frozen single-knot pipeline** (`linking_number(sd3, a_sd,
core₊)`): two different engines, one answer.  This is the P8↔P9 weld
of 2-9 §F, now algebraic: the torus's cup form, the ambient linking,
and the surface intersection form are one measured number.

A W45 instance falls out: the hopf and split systems have **identical
Alexander tables and different cup algebra** — extrinsic data (linking)
refines the intrinsic profile (component count), measured on one
fixture family.

## 6. Process log and decisions

Self-caught defects, all draft-side, the module's final form clean
(found by fail-closed replays and probes during development):

- (1) δ¹ built from only the two consecutive faces of a 3-flag — the
  jump edge `(i₀,i₂)` was missing, giving a 43-dimensional "H¹"; the
  boundary code had all three faces from the start.  (2) The detection
  idea first intersected the *raw belt flags* with `sd(t)` — zero by
  flag-type; 2-8's pipeline uses the belt-*class* representative, and
  the multi-complement generalization lives on the cocycle-belt pairing
  instead.  (3) `kept[1]` entries are 1-tuples: a vertex-position map
  keyed by `f[0]` collided with tuple-keyed lookups (twice).  (4) A
  position-map unpack handed the vertex map to the edge slot.  (5) The
  2-cycle kernel was mapped through the wrong axis (edges instead of
  triangles).  (6) The H₂ basis first used the raw `ker ∂₂` (121 long
  on the split system) — reduced to a true H₂ basis mod `im ∂₃`.  (7)
  The naive greedy rank filter recomputed full ranks per kernel vector
  — quadratic at sd² (~30 min hang); replaced by an incremental
  lowest-bit pivot absorber (seconds).  (8) The hereditary screen
  asked for the "faces" of vertices.  (9) Σ̃'s allowed set compared
  fam1 *indices* against simplex *tuples*.  (10) A review-probe
  hand-built axis used a wrong square diagonal (2-9's lesson repeated:
  hand-built geometry is checked by the validity screens, which is the
  point of them); (11) a review-probe 1-flag `KeyError` exposed the
  empty-tuple face convention once more.

Decisions:

- **D1** — the component count is *measured*, never assumed: the
  declared-vs-measured gate is the fail-closed entry to every record
  (the "dim H¹ = k fail-closed to the component count" charter clause,
  made structural).
- **D2** — the meridian system is characterized **on belts** (the
  only canonical curves left in the complement); the carrier-vacuity
  is measured and reported as content, not papered over.
- **D3** — the cup is cochain-level AW on the ordered flag complex,
  recorded as pairing vectors on a canonical H₂ basis; classical
  predictions asserted only where basis-independent (k = 2 anchor;
  all-zero-lk zero class).
- **D4** — the k = 2 anchor is cited, not re-proved, and measured on
  both signs (lk = 1 and lk = 0) plus the weld instance with its
  independent restriction route.
- **D5** — sd² work is confined to two systems (the weld and the k = 3
  ladder extension); mesh level carries the rest.

Runtime 3 min 25 s; two runs byte-identical; exp201–208 re-run
byte-identical to their pre-Work-2-10 state (no prior module touched).

## 7. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 | fresh max-pivot Gauss (no shared code): split betti (1,2,1,0) | recorded |
| R2 | χ(f-vector) = χ(betti) on all mesh systems | recorded |
| R3 | carriers ∩ kept = ∅ by brute: the vacuity is structural | recorded |
| R4 | anchor = 1 on the canonical generator; H₂ dim 1 ⇒ generator-independent | recorded |
| R5 | restriction pairings equal the frozen single-knot lk's: two engines, one answer | recorded |
| R6 | every belt closed and inside its complement (brute) | recorded |
| R7 | dim H₁ = dim H¹ on both engines, all systems | recorded |
| R8 | measured cup matrices symmetric (F₂ graded-commutativity shadow) | recorded |
| R9 | belt of a different edge: different set, identical pairing | recorded |
| R10 | all three stack lk's = 0 re-measured by the frozen engine | recorded |
| — | probe-side: wrong square diagonal in a hand-built polyline; tuple/int key collisions — caught by screens/probes | no module defect |

Disposition: no module defect; R1–R10 recorded as positive backing.

## 8. Nonclaims

- Alexander duality, the AW cup formula, the k = 2 anchor evaluation,
  the classification of closed surfaces, and the polytope boundary
  fact are citations; nothing is re-proved.
- No link classification: the anchors are equalities of measured
  numbers; lk does not determine and is not determined by link type.
- No integral or framed refinements; the cup diagonal is the F₂ shadow
  of framings, recorded uninterpreted.
- For k ≥ 3 with nonzero linking patterns, no entrywise classical
  prediction (the canonical basis is not boundary-torus coordinates;
  no boundary tori are constructed for general components).
- F₂ only; one fixture family; no knot polynomials, no decorated
  cubes, no state sums; no `Phi_M` or arithmetic-invariance claims
  (constructor stance).

## 9. Next steps (charter §9 ordering)

1. **P11 first step** (the natural next full chunk, now well-fed by
   2-8/2-9/2-10): the level-separation fixture table — for each
   adjacent pair of levels (`~_embedded ⊂ ~_ring ⊂ ~_hom ⊂ ~_Φ`),
   certified pairs agreeing at the weaker level and separated at the
   stronger.  Ready-made rows: Σ/grid (identical profile, not
   isomorphic — 2-9 R4); hopf/split (identical Alexander tables,
   different cup algebra — this chunk's W45 instance); the 2-7 K/T²
   ring rows; the Φ-refinement rows from the corpus.
2. **P9 tail** (optional small chunk): boundary-torus representatives
   for general components (the frontier construction), enabling the
   full torus-coordinate cup table at k ≥ 3 — only if P11 does not
   need it first.
3. P2/P5 certificate paths remain available; no open obligation
   registered against them.
