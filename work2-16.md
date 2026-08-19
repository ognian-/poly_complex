# Work 2-16 — The P11 presentation-separation table: Φ_M,
carrier-ring, fixture

Status: complete.  Fifteenth implementation chunk of the lineage-2
charter (`work2-1.md` path **P11 first step**, selected in
`work2-15.md` §6 step 1).  Scope selected, executed, adversarially
reviewed, and logged here.  One ledger row inserted
(`homology.phim-presentation-separation`, now 121 records); no prior
lineage-2 module, experiment, or log touched.

Date: 2026-08-21

Artifacts:

- `apoly/presentation_separation.py` — the abstract carrier menu
  (`delta`, `square`, `odd` over coefficient-vector labels), the
  instantiation with recorded identifications, `phim_measurement`,
  `ring_measurement` (abstract-pair-keyed zero-flags),
  `fixture_distinction`, `SeparationRow` (`phim_ring_row` /
  `ring_fixture_row`, semantically fail-closed), `TrajectoryRow`
  (verdicts: convergent / diverged / inert), `separation_table`;
- `experiments/exp215_presentation_separation.py` — one deterministic
  fail-fast experiment (§A–§G, 15 gates), 2 s, byte-identical runs;
- `work2-16.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

`work2-15.md` §6 step 1, chosen by the user: the Φ_M-presentation row —
"equal Φ_M under moves, different labelled payloads" — promoted to the
full P11 fixture table: for each adjacent pair of levels, one certified
pair agreeing at the weaker and separated at the stronger.

## 1. The construction (all measured)

- **The three levels.**  PHI (weakest): the Φ_M evaluation of the fully
  labelled closed carrier, compared by zero-flag only.  RING: the
  carrier-visible multiplication table — zero-flags of the products of
  the carrier's own abstract H¹ labels, keyed by abstract pairs (never
  by payloads across rings; Work-73).  FIXTURE (strongest): the ambient
  surface fixture.  One menu of three abstract closed carriers × five
  fixtures; the b₁<2 collapses are recorded as identifications, never
  interpreted.
- **The rows.**  (Φ→R): pairs agreeing at Φ_M but ring-separated —
  `square` on klein/torus and klein/sigma (witness: g₂·g₂ is top on the
  Klein bottle, zero on T²/Σ — the odd square again), and on s2/torus
  (g₁·g₂ top on T², zero on S²).  (R→F): pairs agreeing at both weaker
  levels but fixture-separated — sigma/torus on all three carriers, and
  klein/rp2 on `odd`.
- **The trajectories.**  One frozen guarded 1-3 move on the same
  abstract carrier under two fixtures, every value measured per side.

## 2. The certificate

- **The Φ_M matrix** (15 entries): the Work-2-14 D2 headline re-measured
  at this layer (delta: nonzero on T²/Σ, zero on Klein); 16 separated
  fixture pairs at level PHI.
- **The sharpest fixture witness in the table**: T² and Σ share the
  very same vertex index set (0..8) and differ only in gluing (15 of 18
  triangles) — the label layer cannot see the triangulation at all
  (complete mirroring, now including every product flag, every Φ_M
  payload on the menu, and trajectory-level defect flags).
- **Klein vs RP² on `odd`**: the carrier exposes exactly one H¹ label
  class whose square is top on both, Φ_M nonzero on both — separation
  purely at fixture level (b₁ = 2 vs 1).
- **The P11 tail row, literally**: two CONVERGENT trajectories land on
  equal Φ_M flags while every labelled payload around them differs —
  klein 0→top by defect top while torus top→top by defect 0 (landing
  nonzero), and klein top→0 by defect top while torus 0→0 by defect 0
  (landing zero).  Equal Φ_M under a move does not mean equal labelled
  payloads.  Controls: two diverged and two inert trajectories.

## 3. Process log and decisions

Self-caught defects, all draft-side (the final module and experiment
are clean):

- (1) `identified_pairs` initially recorded *position* repeats —
  ('g1','g1') on the torus `square` carrier — which is a carrier
  repeating a label, not an ambient identification; rewritten to dedup
  distinct-name pairs only.  (2) My hand-predicted trajectory verdict
  for `odd`/u=1 was wrong (I mis-assigned the unit's slot in Θ); the
  measured verdict (diverged) is what froze — prediction discarded,
  measurement kept.  The trajectory menu was then completed to cover
  all three verdict behaviours, adding the converge-to-zero row.
  (3) **Probe-side**, twice: the review's R4 used a different carrier
  *name*, changing the frozen digest (the digest covers the name); and
  R5 over-asserted that torus/σ differ in vertex sets — they share the
  same vertex index set and differ only in gluing, which is *stronger*
  content.  (4) The recurring f-string defect (a placeholder-less
  f-string in §C), caught by pyflakes — struck in 2-14, 2-15, and
  again here.
- **D1** — cross-fixture comparisons are zero-flags keyed by abstract
  labels plus combinatorial fixture data; payload tuples are never
  identified across rings.  The s2/torus row makes the discipline
  visible: payloads of different shapes (length 2 vs 4) in one row,
  compared only by flags.
- **D2** — the constructor encodes the level semantics: it refuses a
  ring-separated row where the ring agrees, a fixture-level row where
  the ring separates, and an agreeing row where Φ_M already separates
  (each refusal gated on fresh pairs).
- **D3** — the instantiation collapses for b₁<2 are recorded as
  identification data on every row, never interpreted.
- **D4** — no Θ formula is invoked anywhere: trajectories read defects
  off frozen certificates (the Work-2-3 harness re-verifies each one).
- **D5** — the menu stays three carriers on five fixtures; no lattice
  completeness claimed.

Runtime 2 s; two runs byte-identical; exp201–214 re-run byte-identical
(no prior module touched).

## 4. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 | the frozen AW cochain route (`lc.phi_aw`) reproduces all 15 Φ_M payloads | recorded |
| R2 | a fresh probe-side face-by-face expansion reproduces all 15 payloads | recorded |
| R3 | the Work-2-13 crossing engine re-measured per fixture, with probe-side F₂ bilinearity over the raw parity tables, reproduces all 15 ring-flag measurements (the 2-14 algebra bypassed) | recorded |
| R4 | all 6 trajectories re-run probe-side from raw payloads: Φ_before, defect, digest and Φ_after all match; certificates re-verify | recorded |
| R5 | T²/Σ: same vertex index set, 15 of 18 triangles differ, every flag agrees — mirroring complete (initial probe over-assertion corrected) | recorded |
| R6 | Klein/RP² on `odd`: one H¹ label class, square nonzero on both, Φ_M nonzero on both, b₁ 2 vs 1 — fixture-level only | recorded |
| R7 | fresh constructor refusals on semantically-wrong pairs (klein/rp2 on odd; torus/rp2 on delta) | recorded |
| R8 | the S²/T² row carries different-shape payloads compared only by flags | recorded |

Disposition: two probe-side errors (R4's carrier naming, R5's
over-assertion), both self-caught; no module-side defect found; no
change to scope or ledger.

## 5. Nonclaims

The three levels are the measured label-layer stack, not a
claimed-exhaustive hierarchy; no lattice completeness; no
move-invariance (single moves, witnessed, never classified); no claim
that Φ_M does or does not determine the surface beyond the exhibited
rows; the b₁<2 collapses are recorded, not interpreted; the Σ
mirroring is a measured fact on this menu, not a theorem; F₂ only (Z
stays deferred, repair D2); surfaces only; nothing in dimension 3;
constructor stance throughout.

## 6. Next steps (charter §9 ordering)

1. **P12 fourth front** (small, offered as natural next): Θ itself as
   a K^∨-valued object — the defect cochain on the label algebra's
   quadruples, re-measuring Work-2-3's untwisted state-sum-zero remark
   under crossings (the classification of 2-15 already enumerates the
   support; the row would freeze Θ as a labelled 3-cochain).
2. **P9 tail** (boundary-torus representatives) and the P2/P5
   certificate paths remain available; no open obligation registered.
