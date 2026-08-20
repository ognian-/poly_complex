# Work 2-19 — Gauge-hierarchy and intersection-lattice certificates
(the P2/P5 tail)

Status: complete.  Eighteenth implementation chunk of the lineage-2
charter (`work2-1.md` paths **P2** and **P5**, the last open charter
items with registered interest; offered in `work2-18.md` §6 as the
remaining available paths).  Scope selected, executed, adversarially
reviewed, and logged here.  One ledger row inserted
(`homology.gauge-hierarchy-lattice`, now 124 records); no prior
lineage-2 module, experiment, or log touched (exp201–217 re-run
byte-identical).

Date: 2026-08-21

Artifacts:

- `apoly/gauge_intersection.py` — `gauge_hierarchy` (the P2
  certificate per surface, with the exhaustive census),
  `realizability_census` / `crossing_table_from` / `lattice_box` /
  `symplectic_cube` (the four P5 certificates), the frozen five-surface
  menu with betti drift guards;
- `experiments/exp218_gauge_intersection.py` — one deterministic
  fail-fast experiment (§A–§G, **21 gates**, ~7 s), byte-identical
  runs;
- `work2-19.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

P2's first step (flatness/exactness on the torus square) was Work 2-2
§4, with the witness engine repaired in Work 2-5 (D6); P5's first step
(the T² basis table) was Work 2-2 §5.  What the charter still owed:
the hierarchy **as a certificate on the whole fixture family** (P2)
and the lattice geometry **beyond the basis table** — realizability,
crossings, unimodular pairs, the genus-g cube (P5).  This work takes
both tails in one module; the cup/PD sides (2-7/2-8) are read, not
rebuilt.

## 1. P2: the gauge hierarchy on five surfaces (all measured)

- **Dimensions** (cited UCT values, fail-closed): dim B¹ = (V−1)b,
  dim Z¹ = (b+V−1)b, quotient b² — T² 20/4, RP² 6/1, K 38/4, Σ₂ 72/16,
  S² the honest degenerate row (trivial group, single-point labelling
  space, no vacuous screens).
- **Quotient bases**: b² flat labellings per surface, each pairing to
  the unit label on its witness cycle and zero on every other basis
  cycle; the surjectivity screen on the labelling-to-Hom map (the
  cited duality line) measured fail-closed.
- **The exhaustive census** (flat space ≤ 2²⁰): T² — all 1,048,576
  flat labellings classified: 2¹⁶ exact, **16 uniform gauge orbits**
  of 2¹⁶ (the B¹-cosets ARE the gauge orbits, measured uniform); RP² —
  64/32/**2 orbits** (flat-non-exact labellings exist on RP²; the
  Work-2-2 "the square sees no non-exactness" finding was a disk
  phenomenon, now measured family-wide).
- **Frozen-route agreement**: the Work-2-2/2-5 engine re-certifies the
  T² quotient reps (flat, NON_EXACT with replayable witness) and the
  δ⁰-side (EXACT with g-witness); a one-label tamper raises the frozen
  gate G1.

## 2. P5: realizability, crossings, lattice box, the cube

- **The realizability census** — all 524,287 nonzero cycles of the 3×3
  grid torus: 523,936 mixed-degree (honestly unclassified), 351
  degree-regular (winding-classified by an Eulerian walk; winding mod 2
  == the frozen reduction engine on **every one**), 304 simple.
  Realized primitive classes: exactly (0,1), (1,−1), (1,0), (1,1),
  **(2,−1)** — and the honest mesh limitation: **(2,1) and (1,2) have
  no simple representative** while (2,−1) does (the anti-diagonal
  splits bias the mesh; recorded, never repaired).  No simple cycle in
  any imprimitive essential class anywhere in the universe (the (2,0)
  row: 3 disjoint unions, 0 simple).
- **The crossing tables** — the local **alternation test** in the
  vertex link (curves cross at a shared vertex iff their edges
  interleave cyclically): parity == the cited determinant mod 2 on
  every measured pair (fail-closed).  The naive shared-vertex count is
  **refuted in both directions**: 5 tangency pairs (naive 1,
  alternation 0 over 3 shared vertices) and hidden crossings ((0,1)×
  (1,0): naive 0, alternation 1 over 2 shared vertices — R5's
  exhibited instance).  7 realized unimodular pairs, each measured to
  cross once.
- **The lattice box**: 32 primitives (the frozen Work-2-2 count),
  116 unimodular pairs, and all 3 independent mod-2 pairs measured to
  **lift** to unimodular integral pairs inside the box.
- **The Σ₂ symplectic cube**: the named cycles measure a₁·b₁ =
  a₂·b₂ = 1 (alternation), the 16×16 bilinear table is alternating and
  nondegenerate, **60 hyperbolic pairs** and **720 symplectic bases ==
  the cited |Sp(4,F₂)| = 2^{g²}Π(2^{2i}−1) = 16·3·15** — counted from
  the measured form, cited not proved.  The measured cycle forms
  **transport to the frozen 2-7 cup forms** (P·I·Pᵀ == C on T² and
  Σ₂) — the cycle-side mirror of the Work-2-2 triple agreement; the
  diagonal is a form value, flagged not measured.

## 3. Process log and decisions (self-caught defects, all module-side)

Five defects caught by the fail-closed screens during construction —
an unusually instructive run:

1. **Row-span membership ≠ kernel membership**: the containment check
   reduced δ⁰-rows against the δ¹-row pivot table (a span test)
   instead of computing δ¹(δ⁰v) (face-dot-edge parity).  Caught by the
   containment screen on the very first surface.
2. **Non-mutual RREF**: `_kernel_basis` assumed pivot rows free of
   other pivots' columns; raw lowest-bit RREF does not guarantee
   that, so the constructed kernel vectors were wrong (kernel vector 0
   failed 4 faces).  Fixed with a mutual-reduction pass.
3. **The vacuous-accumulator family strikes again** —
   `_coset_residual` cleared skipped bits without accumulating them
   into the returned residual: every coset collapsed to 0 ("9226
   orbits", not a power of two — the tell).  This is the third
   instance of the pattern (2-17 twice, now here).
4. **Transposed system**: `_solve_square(small, unit)` solved M·c =
   unit where the pairing combination needs Mᵀ·c = unit; the torus
   passed by symmetry luck, Klein's witness screen caught it.
5. **Winding units**: one column loop measured as winding (0,3) —
   grid steps, not periods; a closed walk's displacement is divisible
   by n componentwise (asserted) and the class is displacement ÷ n.
   The imprimitive screen initially flagged the zero class too (its
   simple bounding loops are legitimate); the classical fact covers
   essential classes only.

Plus the recurring small items: two placeholder-less f-strings and a
mangled dead conditional in the experiment draft (pyflakes gate);
`math.gcd` replaced by a local `_gcd` to keep the module's import
roots inside the frozen sanctioned set; tuple vertex labels on the
Klein fixture handled by a position map.

Decisions:

- **D1** — the census universe is split honestly: degree-regular
  (winding-classified) vs mixed-degree (counted, unclassified); no
  winding claim for degree-4 cycles.
- **D2** — the alternation test, not the naive vertex count, is the
  module's crossing definition; both parities are recorded so the
  tangency/hidden-crossing findings are exhibited data, not hidden.
- **D3** — every cited number (UCT dimensions, determinant form,
  primitivity, |Sp(4,F₂)| = 720) feeds a fail-closed equality screen;
  none is proved.
- **D4** — the S² row is degenerate by construction (trivial label
  group); the record states the single-point labelling space instead
  of screening the (3-dimensional, purely exact) scalar flat space.
- **D5** — the frozen exactness engine's witness enumeration is
  exponential on K (measured: one full run 227 s); the review runs it
  once and covers the remaining K/Σ₂ reps by frozen flatness gates
  plus frozen-arithmetic witness pairings — scope recorded, not
  generalized.

Runtime ≈ 7 s; two runs byte-identical; exp201–217 re-run
byte-identical (no prior module touched).

## 4. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 | an independent winding route (crossing parity of every edge-disjoint degree-regular cycle against the frozen row/column basis loops = \|q\|, \|p\| mod 2) agrees on all 220 transverse cases | recorded |
| R2 | an independent recount with the frozen chain data and an own screen loop reproduces mixed 523,936 / regular 351; the class span im d₂ + basis has dim 19 (uniform 2¹⁷ classes) | recorded (the probe's first draft asserted a false divisibility — the degree-regular universe is not a subspace; probe-side fix) |
| R3 | K: all 4 quotient reps pass the frozen flatness gate, and the full frozen exactness certificate on one rep is NON_EXACT with a replayable witness (227 s, the frozen engine's exhaustive scope); Σ₂: all 16 reps frozen-flat, every witness pairing re-derived by the frozen F₂Element arithmetic (tuple vertices relabelled bijectively — pure transport) | recorded |
| R4 | the (2,0) row: 3 disjoint unions, 0 simple — winding 2 with no essential representative, consistent with primitivity | recorded |
| R5 | the lex-first transverse (1,0)×(0,1) pair: 2 shared vertices, ONE crossing, naive 0 — the exhibited hidden crossing | recorded |
| R6 | reordering the named Σ₂ cycles conjugates the measured form and keeps 60/720 — the cube counts are basis-independent | recorded |
| R7 | the box re-measures the frozen 32 primitives and 116 unimodular pairs; all lift determinants ±1 | recorded |
| R8 | source-level: 19 distinct fail-closed screens, each exactly one raise site (one probe phrase initially guessed wrong — probe-side fix) | recorded |
| R9 | every record of the module full-replays identically | recorded |

Disposition: no module-side defect found in review (all five defects
above were self-caught by the screens during construction); no change
to scope or ledger.

## 5. Nonclaims

No proof of any cited line (UCT identities, Poincaré duality, the
determinant form, primitivity of essential simple curves,
|Sp(4,F₂)|, surface classification); F₂ and windings only (no
integral homology beyond windings); the winding engine covers
degree-regular cycles only; the transverse search is exhaustive over
simple representatives on THIS mesh (failures recorded, no
general-position claim); the Σ₂ diagonal is a form value; the frozen
witness enumeration's cost on K/Σ₂ is measured, not generalized;
nothing about other meshes, genera, or bounds; no Φ_M, move
invariance, covers, or dual complexes (P3/P4/P6/P9 territory);
constructor stance throughout.

## 6. Next steps (charter §9 ordering)

**P2 and P5 are concluded** (first steps in Work 2-2, the repair in
2-5, the family-wide certificates here).  With P9 concluded (2-18),
P11 (2-12/2-16), P12 (2-14→2-17) and now P2/P5, **every charter path
with registered interest is complete**.  Remaining directions are all
long targets behind prerequisite fixtures (the P6 move-invariance
central open problem; the P12 six terminal questions; integral
coefficients deferred by the D2 repairs of Works 2-2/2-17).  No open
obligation registered; the charter's execution arc is closed.
