# Work 2-14 — K^∨-evaluated A_cup labels: the crossing multiplication
promoted into the frozen label contract

Status: complete.  Thirteenth implementation chunk of the lineage-2
charter (`work2-1.md` path **P12, second front**; `work2-13.md` §6
step 2; the user's original question "labelled A_cup complexes with
K^∨-evaluation" realized as a label contract extension).  Scope
selected, executed, adversarially reviewed, and logged here.  One
ledger row inserted (`homology.kvee-label-algebra`, now 119 records);
no prior lineage-2 module, experiment, or log touched.

Date: 2026-08-21

Artifacts:

- `apoly/label_crossing.py` — `CrossingLabelAlgebra` (a subclass of
  the frozen `phi_m.LabelAlgebra`: F₂ vectors over (1, g₀…, top) whose
  `multiply` reads the Work-2-13 crossing parity table, re-measured
  at construction through `di.crossing_ring` with all its fail-closed
  screens), `TransportCertificate` (exhaustive multiplicativity over
  all element pairs), `standard_transport` / `transport_certificate`,
  `phi_aw` (the cochain-level expansion), the deterministic carrier
  set, `LabelRow` records with full replay, `label_crossing_table()`;
- `experiments/exp213_label_crossing.py` — one deterministic
  fail-fast experiment (§A–§G, 11 gates), 2 s, byte-identical across
  runs;
- `work2-14.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

`work2-13.md` §6 step 2, chosen by the user: feed the Work-2-13
crossing parities into Φ_M's label layer so the frozen evaluator
itself multiplies labels by literal crossing counts — closing the loop
opened by the A_cup/K^∨ status answer: evaluation-half measured in
2-8/2-9, multiplication-half built in 2-13, and now *label-half*.

## 1. The construction (all measured)

- **The algebra.**  `CrossingLabelAlgebra(fixture, certificate)`
  measures the H¹×H¹ parity table once through the frozen Work-2-13
  engine (`crossing_ring` without the perturbation sweep; entrywise
  AW table equality, greatest-vertex routing and role-swap stability
  all re-checked there, fail-closed).  Elements/payloads are F₂
  tuples over (1, g₀, …, g_{b₁−1}, top); `multiply` is bilinear with
  1·e = e, gᵢ·gⱼ = parity(i,j)·top, and H¹·top = top·top = 0
  structurally (a surface has no degree-3 part).
- **The engine.**  Since the algebra subclasses the frozen protocol,
  the **untouched** `phi_m.CupCarrier.phi_m()` computes m(F) = cup of
  vertex labels and Φ_M = Σ_F m(F) with every H¹×H¹ product a counted
  intersection.  No frozen file was modified.
- **Three routes, one answer.**  (i) *crossing* — the frozen carrier
  over the crossing algebra; (ii) *presented* — the frozen presented
  rings, reached only through an explicit **transport certificate**
  checking multiplicativity on **every** element pair (256/64/256/16)
  — the Work-73 discipline made executable, since the raw payload
  tuples would even fit the presented syntax; (iii) *AW* — a
  cochain-level expansion of Φ_M in which every pairing is the frozen
  `cup_aw` of the summed cocycles on the fundamental 2-cycle, never a
  structure constant.

## 2. The certificate

28 rows over five fixtures; every row agrees across all available
routes (fail-closed at construction and again at replay):

- **Odd squares as label products**: RP² m(x,x,1) = top (the 3
  self-crossings); Klein m(b,b,1) = top (9), m(a,a,1) = 0 (8),
  m(a+b,a+b,1) = top — the exceptional class through the label
  contract; T²/Σ every square 0 (alternating).
- **The ambient-ideal separation** (headline): the *identical*
  abstract fully labelled closed carrier — tetrahedron boundary,
  labels (1, g₀, g₁, g₀+g₁) — evaluates **top on T²/Σ but 0 on the
  Klein bottle** (g₁·(g₀+g₁) = 1 + b² = 0 kills the third face).
  The Work-2-3 theme (the ambient relation ideal decides the defect)
  promoted to a full Φ_M value on a closed carrier.
- **Closed-carrier parities**: RP² tetra (1, x, x, x) → top (three
  odd faces, parity 1); each fixture as its own carrier measured.
- **Transport content**: the rank-collapsing transport (g₀, g₁ ↦ α, α)
  is rejected by the exhaustive check; two non-canonical transports
  verify (swapped (β, α) and sheared (α+β, α) alternating bases) —
  existence measured, never uniqueness.
- **Presentation-free labels**: the Klein bottle carries no presented
  ring in the frozen library (b² = a·b is not monomial;
  grep-verified) — its label rows run on routes crossing + AW alone.
  This is the K^∨ selling point: labels without a presentation.

## 3. Process log and decisions

Self-caught defects, all draft-side (the final module and experiment
are clean):

- (1) `_presented_algebra` matched display strings that were never the
  ring names — rewrote to match `H^*(…)` names.  (2) `map_payload`
  returned ring Elements where the frozen carrier stores payload
  tuples.  (3) Fixture vertices are grid tuples, not ints — the
  self-carrier label rule switched to enumeration position.  (4) Dead
  lines in `cup_aw_pairing`, an unused local, an unused import
  (pyflakes).  (5) **Two G9 design errors**: first the swapped-image
  transport was offered as a *gate*, but (β, α) is a legitimate
  automorphism (alternating basis); then the "wrong" sheared images
  (α+β, α, αβ) — *also* an automorphism, caught when the gate failed.
  The honest gate is rank collapse (g₀, g₁ ↦ α, α); both alternating
  bases are recorded as content.  (6) The recurring f-string defect
  (D3 line, no placeholders) — caught by pyflakes as always.
- **D1** — the algebra *subclasses* the frozen protocol rather than
  wrapping: the frozen evaluator runs untouched, and any future
  change to it flows through (read-only discipline preserved).
- **D2** — parities are measured once per construction through the
  frozen 2-13 engine, not copied: the fail-closed screens (AW table
  equality, routing, role swap) re-run every time.
- **D3** — transport is the only identification path, and it is
  exhaustive (all element pairs), not generator-pair spot checks;
  non-uniqueness is measured content, not a gap.
- **D4** — the AW route is cochain-level (cup of summed cocycles), so
  route agreement is genuinely independent of structure constants.
- **D5** — no moves are performed; Work 2-3's Θ-defect measurements
  are cited (Φ_M is not move-invariant, and this work adds no claim).

Runtime 2 s; two runs byte-identical; exp201–212 re-run
byte-identical (no prior module touched).

## 4. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 | fresh hand-expanded face sum on a directly-built carrier reproduces the frozen `phi_m()` | recorded |
| R2 | multiply commutative + associative on ALL element **triples** of all five algebras | recorded |
| R3 | unit / zero / distributivity exhaustive (a genuine F₂ algebra) | recorded |
| R4 | label products equal cochain `cup_aw` on ALL H¹ sums (9/9 on T²) — the measurement route is bilinear | recorded |
| R5 | the RP² self-carrier top component re-derived face-by-face from `cup_aw` | recorded |
| R6 | the RP² transport is graded (g₀ ↦ degree 1, top ↦ degree 2) | recorded |
| R7 | all 28 rows' labels round-trip the payload discipline | recorded |
| R8 | the 3-manifold mesh refused a crossing label algebra | recorded |

Disposition: no probe-side errors; R1–R8 recorded as positive backing.

## 5. Nonclaims

Poincaré duality, the AW cup, the surface classification, the graded
algebra of a surface (structural zeros), and the Work-2-3 defect
measurements are citations.  F₂ only; surfaces only; no
move-invariance of Φ_M; the crossing algebra is not claimed to BE the
cohomology ring; the Klein note is a frozen-library fact, not a
classification; transport existence ≠ uniqueness; no covers, no
embeddings, nothing in dimension 3; the odd squares stay F₂ shadows;
constructor stance throughout.

## 6. Next steps (charter §9 ordering)

1. **P12 third front** (natural, small): move the *label* layer under
   the Work-2-3 bistellar moves — the Θ-defect measured with K^∨
   labels (the defect cochain of a stellar move on a crossing-labelled
   carrier, compared to the presented-ring defect) — closing the
   "defects corrected by the patch" arc honestly: measured defects,
   no correcting fiction.
2. **P11 tail**: a Φ_M-presentation row ("equal Φ_M under moves,
   different labelled payloads") from the move side.
3. P9 tail (boundary-torus representatives) and P2/P5 certificate
   paths remain available; no open obligation registered.
