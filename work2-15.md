# Work 2-15 — Bistellar move defects under K^∨ labels: the frozen
move harness on crossing-labelled carriers

Status: complete.  Fourteenth implementation chunk of the lineage-2
charter (`work2-1.md` path **P12, third front**; `work2-14.md` §6 step
1).  Scope selected, executed, adversarially reviewed, and logged here.
One ledger row inserted (`homology.kvee-move-defects`, now 120 records);
no prior lineage-2 module, experiment, or log touched.

Date: 2026-08-21

Artifacts:

- `apoly/label_moves.py` — `theta_expansion` (Θ by fresh term expansion
  in any label algebra), `run_move`/`MoveDefectRecord` (frozen 1-3/2-2/3-1
  on the Work-2-14 crossing carriers, each record carrying the frozen
  certificate digest and replaying), `transport_defect`/
  `TransportDefectRecord` (the identical abstract move measured on both
  sides of a transport and compared), `classify_crossing_defects`/
  `CrossingDefectClassification` (exhaustive inline-definition
  enumerations, certificate-anchored, fully re-enumerated at replay),
  `crossing_pattern_row`/`PatternRow` (the five-way pattern table);
- `experiments/exp214_label_moves.py` — one deterministic fail-fast
  experiment (§A–§G, 16 gates), 9 s, byte-identical across runs;
- `work2-15.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

`work2-14.md` §6 step 1, chosen by the user: move the label layer under
the Work-2-3 bistellar moves — the Θ-defect measured with K^∨ labels,
compared to the presented-ring defect — closing the "defects + patch"
arc honestly: **measured defects, no correcting fiction**.

## 1. The construction (all measured)

- **The moves are generic.**  The frozen harness recomputes both Φ_M
  values from raw carrier data and never trusts a defect formula, so
  1-3/3-1/2-2 run *untouched* on `CrossingLabelAlgebra` — guards,
  certificates, digests and all.  The frozen formula engines
  `defect_stellar`/`defect_flip` refuse the crossing algebra by their
  presented-ring screen (honored, gate G3); Θ enters only as a fresh
  term expansion checked per move — and `pm.theta` agrees on all 65536
  Klein quadruples (measured).
- **Three routes per defect.**  (i) *crossing* — the frozen move;
  (ii) *Θ expansion*; (iii) *presented twin* — the identical abstract
  carrier with transported labels, the identical move in the frozen
  presented ring, defects compared through the (exhaustive-checked)
  transport.  The Klein bottle has no twin: its defects are measured
  alone.
- **The classification.**  Inline sums that ARE the definition (Φ over
  the moved star, before+after), anchored to real frozen-move
  certificates on a deterministic 51-quadruple sample per
  classification, re-enumerated at replay.

## 2. The certificate

- **Counts.**  Ten classifications (5 algebras × 2 moves).  T²:
  17920/65536 (u=0: 1664/4096, u=1: 576/4096); RP²: 1216/4096; S²:
  136/256 — each exactly the frozen Work-2-3 presented count (counts
  only; payloads never identified across rings).  The 1-3 and 2-2
  columns coincide everywhere (Θ-forced, measured).  Σ mirrors T²
  exactly.
- **The new number.**  **Klein 15872/65536 (24.2%) vs torus 27.3%** —
  the presentation-free move arithmetic of the Klein bottle exists by
  measurement alone.  b² = top creates more nonzero Θ values, so fewer
  quadruples are defect-free; the dead-vertex slice (defect = abc
  alone) is identical to the torus's; the inert-mesh u=1 slice is
  *worse* on the Klein bottle (512 vs 576 of 4096).
- **Patterns.**  (g1,g2,1|g1) defects only on RP² (the Work-2-3
  witness re-measured through crossings — the Klein bottle does *not*
  defect there); **(g2,g2,1|g2) defects by top on RP² and the Klein
  bottle only** — the odd square b² = top surfacing as a move defect,
  the generator crossed itself; the dead face resurrects everywhere
  except S², defect = the product of the two live labels.
- **Landscapes.**  Torus self-carrier: all 27 legal flips zero-defect;
  Klein: 10 of 54 nonzero (first at a labelled edge, defect top); no
  legal flip on the RP² self-carrier.
- **Histories.**  1-3 → 3-1 round trips (Klein: top + top; torus:
  g0+g1 twice): net defect zero, carrier restored; a 3-move chain
  telescopes (Φ₀ + Σδ = Φ_tail, recomputed).

## 3. Process log and decisions

Self-caught defects, all draft-side (final module and experiment are
clean):

- (1) **Constructor self-recursion**: constructors calling `verifies()`
  which called the constructor — the corpus pattern is private compute
  helpers (`_execute_move`, `_execute_transport`,
  `_compute_classification`, `_compute_pattern_row`) replayed by
  `verifies()`.  (2) `^` applied to payload tuples in the inline sums
  (crossing payloads are tuples, not ints) — tuple-XOR helper.  (3)
  The zero-label sentinel appended an *element* instead of a payload —
  invisible on crossing algebras (elements are tuples), caught on the
  presented twin.  (4) Σ missing from the presented-pattern mapping.
  (5) My separation pattern was `(g1,g1,1|g1)` — but g1 maps to g0,
  whose square is zero even on Klein; the honest separation is
  `(g2,g2,1|g2)`.  (6) The s2 fixture has no self-carrier row — the D5
  scan loop broke; restricted to b1 ≥ 1.  (7) **Two probe-side errors
  in the experiment**: my telescoping check forgot the head Φ (the
  identity is Φ₀+Σδ=Φₙ, not Σδ=Φₙ), and the round trips used the
  never-defecting Klein face (1,2,3) — both caught by failing asserts,
  both fixed.  (8) A **vacuous gate**: zeroing a Θ payload that was
  already zero — the recurring Work-2-3 R1 trap, caught and fixed by
  choosing a nonzero-defect record.  (9) A wrong content sentence: the
  dead-face defect is the product of the two *live* labels, not the
  face value — verified against payloads and reworded.
- **D1** — Θ enters as a measured term expansion only; the frozen
  formula engines' presented-ring screen is a feature (gate G3 proves
  it fires), never bypassed.
- **D2** — the classification's inline sums are the definition (Φ over
  the moved star), anchored to real certificates — never the frozen
  formula — and the whole enumeration replays.
- **D3** — cross-ring comparisons are counts and zero-flags only;
  payloads are never identified (Work-73).
- **D4** — new-vertex labels stay move parameters (W79); the inert-mesh
  reading is recorded as the u=1 slice, never substituted.
- **D5** — no repair is constructed: the defects are data.  The
  "defects corrected by the patch" arc closes by refusing the fiction.

Runtime 9 s; two runs byte-identical; exp201–213 re-run byte-identical
(no prior module touched).

## 4. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 | sympy quotient arithmetic as a THIRD engine (Klein b²=ab, torus b²=0): reproduces the crossing defects on 1016 sampled quadruples — **one initial disagreement was probe-side** (my reducer wrote b²→a instead of b²→a·b); the module was right | probe repaired; recorded |
| R2 | full independent recount of klein/torus 1-3 (65536 quadruples each) and rp2/s2 both moves through the frozen `pm.theta`: 15872, 17920, 1216, 1216, 136, 136 — exact | recorded |
| R3 | label-locality: same labels on different host carriers (closed tetra face vs fresh open triangle; self-carrier flip vs minimal two-face carrier) give identical defects | recorded |
| R4 | 30 anchors re-measured with probe-side carriers; the anchor set mixes both defect classes (35 zero / 16 nonzero) | recorded |
| R5 | a fresh probe-side transport map reproduces `defect_mapped` exactly | recorded |
| R6 | the transport carries stellar defects on 256 sampled RP² quadruples (minimal carriers both sides) | recorded |
| R7 | valid-digest forgeries (extra after-face; extra label) rejected by the structural locality rules | recorded |

Disposition: one probe-side error (R1's reducer), self-caught; no
module-side defect found; no change to scope or ledger.

## 5. Nonclaims

Φ_M is *not* move-invariant (measured again through crossings); no
correction complex, µ-transfer or repair; single-move classification on
the five named algebras; histories witnessed, not classified; F₂ only
(Z stays deferred, repair D2); surfaces only; nothing in dimension 3;
Θ is data on the measured supports; the Klein note is a frozen-library
fact; counts and zero-flags only across rings; constructor stance
throughout.

## 6. Next steps (charter §9 ordering)

1. **P11 tail** (small): the Φ_M-presentation row — the same abstract
   carrier under two ambient algebras with equal Φ_M but different
   labelled payloads (D2 of Work 2-14 already exhibits the carriers;
   the row would freeze the presentation separation).
2. **P12 fourth front** (optional, small): the defect cochains of §B as
   a labelled object — `Θ` itself as a K^∨-valued 3-cochain on the
   label algebra's quadruples (the "state-sum zero" remark of Work 2-3
   re-measured under crossings).
3. P9 tail (boundary-torus representatives) and P2/P5 certificate
   paths remain available; no open obligation registered.
