# Work 2-17 — Θ as a K^∨-valued state cochain: the untwisted
state-sum remark under crossing labels

Status: complete.  Sixteenth implementation chunk of the lineage-2
charter (`work2-1.md` path **P12 fourth front**, selected in
`work2-16.md` §6 step 1).  Scope selected, executed, adversarially
reviewed, and logged here.  One ledger row inserted
(`homology.kvee-theta-state-cocycle`, now 122 records); no prior
lineage-2 module, experiment, or log touched.

Date: 2026-08-21

Artifacts:

- `apoly/theta_state.py` — `ThetaStateRecord` (per fixture: element /
  triangle / tetra state sums, full value histogram, the S₄ sweep, the
  exhaustive 4-simplex closure sweep with naive corner + rich witness
  loops, route agreement with both frozen engines),
  `DefectUnificationRow` (one frozen 1-3 and one frozen 2-2 per
  fixture, defect = Θ read off replayable certificates), and
  `theta_state_table`;
- `experiments/exp216_theta_state.py` — one deterministic fail-fast
  experiment (§A–§G, 11 gates, ~2 min), byte-identical runs;
- `work2-17.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

`work2-16.md` §6 step 1, chosen by the user: Θ itself as a K^∨-valued
object — the defect cochain on the label algebra's quadruples,
re-measuring Work-2-3's untwisted state-sum-zero remark (§7) under
crossings.

## 1. The construction (all measured)

- **The remark, re-measured.**  Work-2-3 §7 measured Σ_{a,b,c} a·b·c =
  (Σa)(Σb)(Σc) = 0 on the three presented rings.  Here Σ_a a = 0,
  Σ_{triples} abc = 0 and Σ_{quadruples} Θ = 0 are measured on all
  five **crossing** algebras — the Klein bottle included, by
  measurement alone.  Untwisted state sums carry no fixture
  information (W43's twist is the contrast, cited).
- **The cochain.**  Θ = the tetrahedron-boundary state sum.  Measured:
  S₄-symmetric on every quadruple (24 permutations each, all
  fixtures); **closed under the 4-simplex boundary** — the five-tetra
  sum vanishes on every ordered quintuple (1,048,576 each on
  torus/klein/σ; 32,768 on RP²; 1,024 on S²).  Three routes per
  measurement: the table engine, frozen `pm.theta`, the frozen 2-15
  expansion.
- **The structure of the closure, honestly.**  Θ closes because every
  triangle term appears exactly twice on the 4-simplex boundary —
  structural for *boundary state sums*, not for arbitrary
  tetra-functions: the experiment measures a wrong grouping and a
  twisted pseudo-state (Θ+wx) both **failing** closure.  So the
  closure sweep is a genuine detector, and correctness is triangulated
  by routes + symmetry + closure + move rows.
- **The move rows.**  Ten unification rows (one frozen 1-3, one frozen
  2-2 per fixture, all nonzero): each defect = Θ of its four labels —
  the stellar and flip groupings of the same quadruple agree, the 2-15
  column coincidence made structural.
- **The value level.**  Full K^∨ value distributions of Θ: zero bins
  re-measure the frozen 2-15 counts (both moves); σ's ring-blind
  count-multiplicity multiset **equals** the torus's (mirroring beyond
  zero bins); the Klein bottle differs in **exactly two bins** — zero
  (15,872 vs 17,920) and top (11,776 vs 9,728).

## 2. Process log and decisions

Self-caught defects — this work's draft had a real one:

- (1) **A vacuous closure accumulator (the serious one)**: my first
  §E probe loops initialized the pentachoron sum as `s = ()`; XOR-ing
  an empty tuple against a payload yields the empty tuple forever, so
  both closure counters were *vacuously zero* — and worse, my early
  prototype's celebrated "garbage cochain still closes" finding was an
  artifact of the same bug.  The corrected accumulator showed garbage
  and the twist **both violate** closure; the narrative was inverted
  and every claim re-measured.  This is the Work-2-3 R1 vacuity
  discipline catching its own author twice in one work.  Consequence:
  the module's naive witness loop now runs on a **rich subset**
  (unit, generators, sum, top) in addition to the leading corner —
  corner-only samples are nearly vacuous.
- (2) A wrong-grouping e₃ in the first prototype (w·(wx+wy+xy)+x·xy —
  the first three variables misgrouped), caught by cross-checks before
  any module code was written.
- (3) The inert-mesh sample never fired (a 3-tuple where a 4-tuple was
  intended) — silent, caught on inspection.
- (4) An accidental re-indentation of a §C loop during an edit
  (SyntaxError-class, caught by pyflakes), and **six** placeholder-less
  f-strings (the recurring pattern, pyflakes each time).
- **D1** — Θ is evaluated by three routes everywhere; no route is
  trusted alone, and the closure measurement is *proved non-vacuous*
  by controls that fail it.
- **D2** — the closure sweep is regrouped per base quadruple
  (C ⊕ Q·u) for speed, but the record carries naive five-tetra witness
  loops (corner + rich subset) so the regrouped engine is guarded
  against exactly the accumulator-class bugs of (1).
- **D3** — distribution comparisons are ring-blind count-multiplicity
  multisets only; payloads never identified across rings (Work-73).
- **D4** — the twist is cited as the information carrier (W43) and
  deliberately NOT implemented: the row measures that the untwisted
  sums carry nothing, and that a twist would be detectable — no
  correcting/classifying fiction.
- **D5** — Θ is presentation-layer data on the label algebras; no
  cohomology-class claim of any theory.

Runtime ~2 min (the exhaustive 1M-quintuple sweeps × the module's
double verify); two runs byte-identical; exp201–215 re-run
byte-identical (no prior module touched).

## 3. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 | sympy quotient arithmetic (third engine; Klein b²=ab, torus b²=0) reproduces the 4-simplex closure on 2×7,776 rich quintuples | recorded |
| R2 | full naive sweeps through the frozen expansion engine: rp2 32,768 and s2 1,024 quintuples, 0 violations | recorded |
| R3 | `pm.theta` itself is S₄-symmetric (klein 15,000; rp2 6,144 permutation checks) | recorded |
| R4 | the full klein and torus histograms re-derived through frozen `pm.theta`: identical | recorded |
| R5 | rp2 triangle + tetra state sums recomputed entirely through frozen `algebra.multiply`/`pm.theta`: both zero | recorded |
| R6 | the unification defect is carrier-name-independent (re-run under another name: same defect, different digest — the digest covers the name, the Θ-equality does not) | recorded |
| R7 | the zero bins also equal the frozen 2-15 **2-2** counts — the column coincidence seen from the cochain side | recorded |
| R8 | source-level check: the route gate compares against both frozen engines, single fail-closed call site | recorded |

Disposition: no module-side defect found (the draft-side vacuous
accumulator was caught before review); no change to scope or ledger.

## 4. Nonclaims

Θ represents no cohomology class of any theory; closure alone
certifies nothing (controls measured to fail it); no twist implemented
or classified; no state sum carries fixture information (the opposite
is measured); the cochain is presentation-layer data, not surface
cochains; ring-blind comparisons only; F₂ only (Z stays deferred,
repair D2); surfaces only; nothing in dimension 3; constructor stance
throughout.

## 5. Next steps (charter §9 ordering)

**P12 is now concluded on this arc** (labels → moves → separation →
cochain): the four fronts delivered presentation-free arithmetic,
move defects, the separation discipline, and the state cochain, each
closing honestly with measured content and no correcting fiction.
Next per the user's direction: **the P9 tail** (boundary-torus
representatives — dual-complex/torus boundary data on the fixture
family), then the remaining P2/P5 certificate paths; no open
obligation registered.
