# Work 2-18 — Boundary-torus representatives: the frontier
construction (the P9 tail)

Status: complete.  Seventeenth implementation chunk of the lineage-2
charter (`work2-1.md` path **P9 tail**, offered in `work2-17.md` §5;
the scope was deferred from `work2-10.md` §9 step 2: "boundary-torus
representatives for general components (the frontier construction),
enabling the full torus-coordinate cup table at k ≥ 3").  Scope
selected, executed, adversarially reviewed, and logged here.  One
ledger row inserted (`homology.boundary-torus-representatives`, now
123 records); no prior lineage-2 module, experiment, or log touched.

Date: 2026-08-21

Artifacts:

- `apoly/boundary_torus.py` — `CoarseFrontierNote` (the honest sd¹
  degeneracy, measured), `FrontierTorus` (per-component frontier with
  closed-surface/euler/carrier screens), `BoundaryTorusRecord` (the
  full certificate; every screen fail-closed in the builder),
  `boundary_torus_table` (the four-fixture menu with frozen-drift
  guards);
- `experiments/exp217_boundary_torus.py` — one deterministic fail-fast
  experiment (§A–§G, **14 gates**, ~5 min), byte-identical runs;
- `work2-18.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

The P9 tail (`work2-17.md` §5, per the user's direction).  Work 2-10
measured the k = 2 cup anchor on the **canonical** Z₂ basis and
recorded honestly that "the canonical basis is not boundary-torus
coordinates".  This work builds the honest representatives and
delivers the k ≥ 3 table.

## 1. The construction (all measured)

- **The frontier tori.**  For each component: T_t = the mod-2 boundary
  of the closed star of the component's sd-lifted carrier in the sd²
  flag mesh (20,736 triangles / 10,368 tetrahedra; every triangle in
  exactly two tetrahedra — measured).  Screens: nonempty; every 2-face
  in exactly two member triangles (a closed surface); χ = 0 (a torus,
  cited classification); inside the complement (every triangle avoids
  every carrier); pairwise disjoint.  Sizes: hopf (1408, 1424), knot
  (1408), stack (952 × 3), split (952, 1120).
- **The weld.**  Every frozen Work-2-8 **belt lies on its frontier
  torus**, and the frozen meridian system pairs as the identity
  (h¹ = k re-screened).
- **The sum relation.**  T₀ △ … △ T_{k−1} **is** the mod-2 boundary
  of the complement tetrahedron set — ∂X = ∪T_t measured at sd², with
  the kept-tet set as an explicit witness chain.
- **The classical cup table** (cited: the 2-10 anchor's general form
  ⟨m_r ∪ m_s, [T_t]⟩ = δ_{rt}lk_{st} + δ_{st}lk_{rt}): **measured ==
  predicted on all four systems**, asserted fail-closed in the
  builder:
  - hopf: ⟨m₀ ∪ m₁, [T_t]⟩ = **1 on both tori** = lk — the anchor on
    explicit representatives;
  - stack (k = 3): the **full 3×3×3 table** measured zero, exactly as
    predicted (all lk = 0) — the deferred k ≥ 3 table delivered;
  - knot: the diagonal is the F₂ blindness (2·lk = 0), recorded;
  - split vs hopf: **identical coordinate structure, different cup
    tables** — the linking data enters the cup, not the classes.
- **The coordinates.**  [T_t] on the frozen canonical basis: dim H₂ =
  k−1 (Alexander, cited screen), rank k−1, all-ones combination zero.
  hopf [T₀] = [T₁] = (1,) **with an explicit 7056-tet bounding witness
  for T₀ △ T₁** (the "boundary tori are homologous" remark by chain);
  stack (1,0), (0,1), (1,1) — T₂ homologous to T₀ + T₁; the unknot's
  frontier **bounds** with the full kept-tet set (8736 tets) — H₂ = 0
  made a chain statement.
- **Route agreement.**  Direct cup values == canonical matrix
  transported along the coordinates; the module's engine is
  cross-checked by the frozen `cup_values_on_cycle` on both hopf tori.

## 2. The honest negative result (recorded, never repaired)

The **coarse sd¹ level degenerates** — measured: hopf's two coarse
frontiers coincide as one 136-triangle set with an *empty* coarse
complement boundary (the first-level star swallows everything between
the components); the stack's coarse frontiers are **χ = 2 spheres**
overlapping in 50 triangles — not boundary tori at all.  The
certificate lives one level finer; `CoarseFrontierNote` records this
as motivation, and the module never screens the coarse level for
torus-hood (it measures it).

## 3. Process log and decisions

Self-caught defects (all probe/prototype-side; none reached the
module):

- (1) My first review probe's dict comprehension was mangled
  (`by_pair` iterated triples wrongly) — caught by its own
  assertion, fixed probe-side.
- (2) Two probe over-assertions in the source-level screen count:
  "the sum relation failed" legitimately names **two distinct
  screens** (chain-level and homology-level), and "not a torus" names
  **two** (emptiness and euler); likewise "has drifted" names the
  three fixture guards.  The corrected probe asserts 16 distinct
  single-site screens.  (The recurring probe-over-assertion pattern,
  third work in a row.)
- (3) A dead degenerate comprehension left in the first review script
  (superseded by a clean loop before any assertion used it).
- **D1** — the module uses its own single-pass cup engine; the frozen
  `cup_values_on_cycle` re-runs the meridian solve per call (~18 s),
  so it is the *cross-check* (experiment §D + review R1's third
  hand-rolled route), never the hot path.
- **D2** — the classical formula is a **cited** prediction feeding a
  fail-closed equality gate; the corpus never proves it.
- **D3** — the coarse level is measured, not repaired: no
  classification of when sd¹ degenerates (two instances, nothing
  generalized).
- **D4** — witnesses are explicit chains, not matrix facts: hopf
  homology via a 7056-tet boundary witness, the unknot's bounding via
  the kept-tet set, the sum relation via the boundary of the kept
  tets.
- **D5** — coordinates live on the frozen 2-10 canonical basis; the
  record never claims the canonical basis *is* boundary-torus
  coordinates (the representatives are a different object).

Runtime ~5 min (table build ~99 s; the frozen meridian solves
dominate); two runs byte-identical; exp201–216 re-run byte-identical
(no prior module touched).

## 4. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 | a third, hand-rolled cup route (sorted iteration, explicit (i,j)/(j,k) face indexing) reproduces every entry of the split and hopf tables, all t columns | recorded |
| R2 | the linking payloads agree with the frozen `linking_table` engine (both directions, symmetric): hopf 1, stack + split 0 | recorded |
| R3 | hopf [T₀] = [T₁] by chain: T₀ △ T₁ is an explicit d₃ boundary (7056-tet witness) — not by matrix | recorded |
| R4 | the stack sum relation recomputed chain-side: T₀△T₁△T₂ **is** the kept-tet boundary | recorded |
| R5 | the unknot's frontier bounds; the witness is the **full** kept-tet set (8736 tets) — H₂ = 0 made explicit | recorded |
| R6 | every frozen belt lies on its frontier torus; the meridian pairing is the identity on all four systems (re-run) | recorded |
| R7 | a forged nonzero stack entry is rejected on replay; the hopf match is non-vacuous (its honest table is nonzero) | recorded |
| R8 | source-level: 16 distinct fail-closed screens, each a single raise site (two sum-relation screens: chain + homology; two torus-hood screens: empty + euler; three fixture-drift guards) | recorded |
| R9 | a fifth record (split) full-replays identically | recorded |

Disposition: no module-side defect found; no change to scope or
ledger.

## 5. Nonclaims

The classical formula, Alexander duality, the surface classification,
and S³ are citations, never outputs; F₂ only; four systems on one
mesh (no k ≥ 4, no other links, no coarse-degeneracy classification);
no longitudes, Seifert surfaces, or framings (the F₂ diagonal
blindness stays recorded); nothing in dimension 3 beyond this mesh;
sd² is a measured adequate level *for this menu*, not a
general-position claim; constructor stance throughout.

## 6. Next steps (charter §9 ordering)

**P9 is concluded** on this arc (complements → meridians/cups (2-9)
→ level separation (2-10) → boundary-torus representatives (here)):
the frontier construction closes the torus-coordinate story that 2-10
opened, with the k ≥ 3 table delivered and every claim carrying an
explicit chain witness.  Remaining available paths: **P2/P5
certificate paths** (the last open charter items with registered
interest); the P12 six terminal questions remain long targets behind
their prerequisite fixtures.  No open obligation registered.
