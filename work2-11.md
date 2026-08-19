# Work 2-11 — The three-layer hierarchy as a measured separation
table

Status: complete.  Tenth implementation chunk of the lineage-2 charter
(`work2-1.md` path **P11, first step**; the continuation cut of
`work2-10.md` §9 step 1).  Scope selected, executed, adversarially
reviewed, and logged here.  One ledger row inserted
(`homology.level-separation`, now 116 records); no prior lineage-2
module, experiment, or log touched.

Date: 2026-08-21

Artifacts:

- `apoly/layer_separation.py` — small-complex chain engine with exact
  F₂ homology; the Layer-A functor into the frozen cup-face evaluator;
  the canonical graph cohomology ring as a frozen `TableAlgebra`; the
  embedded profile (frozen linking/Alexander/complement-cup engines);
  the four separation rows and the table with full replay;
- `experiments/exp210_level_separation.py` — one deterministic
  fail-fast experiment (§A–§G), 53 s, byte-identical across runs;
- `work2-11.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

Work 2-10 §9 step 1 fixed this cut: "**P11 first step**: the
level-separation fixture table — for each adjacent pair of levels
(`~_embedded ⊂ ~_ring ⊂ ~_hom ⊂ ~_Φ`), certified pairs agreeing at
the weaker level and separated at the stronger", with the named
ready-made rows (Σ/grid, hopf/split, the 2-7 ring rows).  The charter's
own P11 text asks for exactly "one certified pair of complexes agreeing
at the weaker level and separated at the stronger" per adjacent level —
three rows; a fourth (out-of-chain) row is delivered and labelled as
such.  The chain *direction* is the charter's repaired D1 reading: as
sets of pairs, stronger equivalence identifies fewer pairs.

## 1. The level contract and the honest division of labor

Layer A (arithmetic Φ) is evaluated through the frozen Work-2-3
cup-face engine under its two **canonical unlabelled descents**: the
*generic* reading (every vertex its own variable — the strongest
unlabelled instantiation, whose value is the 2-face monomial list) and
the *constant-unit* reading (the face count).  Layer B graded/ring and
Layer C run on frozen engines (`hl`, `ac`, `dc`, `hd`, `ch`); the two
genuinely new measured engines are (i) exact F₂ homology of small
2-complexes (lowest-pivot bitmask absorber, χ cross-checked) and (ii)
the canonical graph cohomology ring (lex-first H¹ classes modulo the
cut space with source-tracked pivots; AW (0,0)/(0,1)/(1,0) splits
measured at the cochain level on sorted pairs, front/back asserted
equal; ring axioms replayed).  **The forward inclusions of the chain
are citations** (isomorphic graded rings have equal graded dimensions;
ambient-equal complexes have equal intrinsic invariants); what this
work certifies is the **strictness** of each inclusion, by measured
pairs.  Every row constructor is fail-closed both ways: unequal weaker
values, or equal stronger values, refuse to build a row.

## 2. Row `phi-vs-hom` (§B)

The 4-triangle fan disk (5v/8e/4t) and the same disk plus the **free
boundary diagonal** (0,2) (5v/9e/4t).  Identical 2-face lists ⇒
identical Layer-A values under **both** descents (generic polynomial
`x0x1x4 + x0x3x4 + x1x2x4 + x2x3x4`; unit count `4 = 4`).  The
measured mechanism: the arithmetic carrier *re-derives its edge set
from the face list* — 8 edges for both complexes; the free diagonal is
invisible to Layer A by construction.  Layer B separates: betti
(1,0,0) vs (1,1,0), χ 1 vs 0, both connected, H₂ = 0 both (every
triangle touches a boundary edge — review R2's hand argument).

> The sharp statement: even the strongest unlabelled Layer-A reading
> (the full 2-face monomial list, which for simplicial complexes
> determines the complex *under its faces*) cannot see the free
> 1-skeleton; `H₁` can.  `~_hom ⊂ ~_Phi` is strict.

(The fan complexes are small 2-complexes with boundary — no surface
claim, stated in the row and the nonclaims.)

## 3. Row `hom-vs-ring` (§C)

The 3×3 grid torus and the Work-2-7 Klein bottle (both closed-surface
screened).  Agreement: betti (1,2,1) both over F₂.  Separation,
certified three ways: the frozen exhaustive `GL(4,F₂)` search —
**20160 invertible maps, none an isomorphism** (the absence replays);
square-zero counts **8/16 vs 4/16**; canonical cup forms
((0,1),(1,0)) vs ((0,1),(1,1)) with span-of-squares sizes 2 vs 4
(review R5's invariant, no search needed).  Over `Z` the pair is
already Layer-B separated (`H₁ = Z²` vs `Z ⊕ Z/2`, Work 2-7's Sage
cross-check — cited); the F₂ measurement is the harder instance, and
the row says so.

## 4. Row `ring-vs-embedded` (§D)

The Work-2-10 Hopf witness pair and linking-zero pair, as intrinsic
graph complexes (9v/9e and 7v/7e; both betti (2,2,0)).  Agreement at
the ring level: **identical canonical cohomology-ring tables** (basis
`[1_a, 1_b, α, β]`, unit (1,1,0,0), component projections, all
positive-degree products zero by the measured no-2-simplices screen;
ring axioms replayed on both) — the frozen search *finds* the identity
isomorphism.  Agreement one level deeper into Layer C: **identical
Alexander tables** (1,2,1,0) both — even the complement's graded
homology does not separate them.  Separation: **lk = 1 vs 0** (frozen
Work-2-8 engine) and complement cup anchors ((0,1),(1,0)) vs
((0,0),(0,0)) (frozen Work-2-10 engine; the anchor *is* lk, review
R7).  W45's shape — equal intrinsic profile, different linking — now
measured inside one frozen fixture, with the finer separating datum
being the complement's cup algebra.

## 5. The bonus row `ring-vs-iso` (§E, outside the chain)

The charter has no combinatorial-isomorphism level; the row is labelled
out-of-chain.  The Work-2-9 Heegaard torus Σ and the grid torus: equal
betti (1,2,1); a ring isomorphism **found** by the frozen search; and
**different canonical edge forms** — each the lexicographic minimum
over all 9! = 362880 relabellings, full-count-screened, achieved by an
explicit relabelling (review R9b), and reproduced under reversed
enumeration order (review R8).  No combinatorial isomorphism exists
(the Work-2-9 R4 finding upgraded from an absence to a canonical-form
certificate): ring agreement is strictly coarser than combinatorial
type.

## 6. Process log and decisions

Self-caught defects, all draft-side (found by fail-closed replays and
the module's own screens; the module's final form is clean):

- (1) The graph-ring H⁰ product table forgot the zero class
  (`1_a · 1_b = 0`) — "indicator product left H⁰" raised at first run.
  (2) The `replay_ring_axioms` basis vector used `k == k` — an
  all-ones vector; caught reading the draft.  (3) The first
  `class_coordinates` draft carried leftover placeholder code and a
  wrong invariant ("gradient sources must cancel" — they must not: the
  cut part is legitimately present; only the kept-edge coefficients
  are the class); rewritten with source-tracked pivots.  (4) Row-1's
  weaker payload was first structured per-*descent* instead of
  per-*fixture* — the fail-closed agreement check caught it
  immediately (the check earning its keep).  (5) Table digests include
  the algebra *name*; the ring-agreement payloads are now name-free
  table payloads so agreement is purely structural.  (6) The bonus row
  first stored identical "no relabelling" strings as both payloads —
  `payload_ok` refused (correctly); replaced by canonical edge forms,
  which differ per side by construction.  (7) Experiment-side: an
  unterminated f-string, a `"""` collision, a junk `Bogus(...)` label
  that sympify happily accepts (the frozen engine's permissiveness is
  its own stance; the gate now targets the 1-tuple payload shape
  contract).

Decisions:

- **D1** — Layer A is measured through the frozen evaluator's two
  canonical *unlabelled* descents, and the row is certified under
  both; no new arithmetic invariant is invented.
- **D2** — the forward chain inclusions are citations; only
  strictness is certified, one measured pair per adjacent level, both
  directions fail-closed at construction and re-checked at replay.
- **D3** — ring agreement/separation always goes through the frozen
  GL search when dimensions allow (20160 maps) *and* a search-free
  invariant (square-zero / span-of-squares counts); the graph rings
  additionally replay the ring axioms themselves.
- **D4** — the bonus row's isomorphism level is explicitly outside
  the registered chain; its certificate is a canonical form (min over
  relabellings, cited principle, achieved by an explicit witness).
- **D5** — the extrinsic level is measured by the frozen linking and
  complement-cup engines only; no ambient-classification claims.

Runtime 53 s; two runs byte-identical; exp201–209 re-run
byte-identical to their pre-Work-2-11 state (no prior module touched).

## 7. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 | fresh highest-pivot elimination (different reducer): fan (1,0,0), fand (1,1,0) | recorded |
| R2 | H₂ = 0 by hand: every triangle touches a boundary edge ⇒ ker ∂₂ = 0 | recorded |
| R3 | the generic Layer-A value re-derived as the 2-face monomial multiset, engine-free | recorded |
| R4 | square-zero counts re-enumerated with a fresh convolution multiply: 8/16, 4/16 | recorded |
| R5 (review miss) | my first probe asserted span-of-squares sizes 4/8 (guessed from the square-zero counts); the true spans are **2 = {0,1}** and **4 = {0,1,t,1+t}** — the module's data was right, my reading of it was not; the invariant still separates without any search | probe repaired; no module defect |
| R6 | the graph table's associativity verified on all 16³ triples by a fresh route; identity map hopf→split is an isomorphism by equal tables | recorded |
| R7 | complement-cup anchor == frozen linking number (1 = 1, 0 = 0): two frozen engines, one answer | recorded |
| R8 (review miss) | my first "different enumeration order" probe *reversed the tuples*, which changes the minimum — nonsense; the correct check enumerates the same candidate set in reversed order: both stored forms reproduced, Σ ≠ grid | probe repaired; no module defect |
| R9/R9b | the stored grid form equals an independently computed minimum; the Σ form is achieved by an explicit relabelling witness | recorded |
| R10 | both complement betti tables re-measured: (1,2,1,0) | recorded |

Disposition: two probe-side errors (R5, R8), both caught by the data
itself and repaired in the probes; no module defect.  R1–R4, R6, R7,
R9, R10 recorded as positive backing.

## 8. Nonclaims

- The forward inclusions, the classification of closed surfaces, the
  canonical-form principle, and the AW cup formula are citations.
- No claim that any strictness row generalizes beyond the measured
  pair; the charter's first step asks for exactly one certified pair
  per adjacent level, and that is what is delivered.
- F₂ only; the integral T²/K remark is a citation.  The fan complexes
  are not closed surfaces and no surface claim is made for them.
- No link classification; no `Phi_M` move-invariance (Work 2-3
  measured the opposite in general); the bonus row's isomorphism level
  is not one of the charter's four levels.
- No integral, framed, lens, or arithmetic (`Phi_M`-preserving)
  statements; constructor stance throughout.

## 9. Next steps (charter §9 ordering)

1. **P11 continuation** (the natural next chunk): widen the table —
   strictness pairs at *coarser* fixtures (e.g., Φ-vs-hom with closed
   surfaces: equal face-monomial lists with different betti among
   closed pure 2-complexes are impossible for simplicial complexes
   under their faces, so the honest closure is the free-edge/
   isolated-vertex mechanism plus *labelled* Layer-A pairs where
   equal Φ_M meets different homology), and the embedded-vs-*
   everything* direction (two embeddings of the *same* complex with
   different extrinsic profiles — the 2-9 Σ sides are ready-made).
2. **P12 scouting** (optional small chunk): terminal question (i)
   homology realization of `(H, λ)` — the fixture library (S², RP²,
   T², K, Σ₂, the fan disks, the graphs) already realizes every
   2-dimensional `(H, ω)` the engines can state; a realization
   certificate is a natural capstone.
3. P9 tail (boundary-torus representatives) and P2/P5 certificate
   paths remain available; no open obligation registered.
