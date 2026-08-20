# Work 2-20 — The Z-coefficient `A_cup` contract: ordered faces,
graded-commutative rings, signed defects, the integral duality table

Status: complete.  Nineteenth implementation chunk of the lineage-2
charter (`work2-1.md` §2, the repair-D2 coefficient typing; the
deferral registered in Work 2-2 §4, repeated in every nonclaims block
since, and named among the remaining directions in `work2-19.md` §6).
Scope selected, executed, adversarially reviewed, and logged here.
One ledger row inserted (`homology.phi-z-cup-evaluation`, now 125
records); no prior lineage-2 module, experiment, or log touched
(exp201–218 re-run PASS, all byte-identical output).

Date: 2026-08-22

Artifacts:

- `apoly/phi_z.py` — `GradedZRing` (graded-commutative presented Z
  rings as `LabelAlgebra` instances, with contract screens and frozen
  F₂ links), the frozen ordered-face convention with the permutation
  law, the frozen Work-2-3 carrier menu over Z, the guarded Z moves
  (`defect = Φ_after − Φ_before`, reusing the frozen
  `MoveCertificate` replay verbatim), the signed defect engines
  `theta_z` / `theta_z_face_order` / `stellar_defect_z` /
  `flip_defect_z`, the generator-box classification with carrier-level
  agreement, `multilinearity_screens` (with the S₄ measurement), the
  orientation machinery (`oriented_triangles`, the honest exclusion
  note, `oriented_walk_chain`, signed `d2`/`d1`), the exact dual-cocycle
  solver, `cup_aw_z` / `fundamental_pairing` / `cap_z_1` / `cap_z_2`,
  `IntegralDualityTable`, `Sigma2RingCertification`, `PDReadingZ`,
  `phi_z_table`;
- `experiments/exp219_phi_z.py` — one deterministic fail-fast
  experiment (§A–§G, **33 gates**, ~5 s), byte-identical runs;
- `experiments/review219_probe.py` — the independent read-only review
  (R1–R8, §6);
- `work2-20.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

Work 2-19 §6 closed every registered charter path and listed three
remaining directions: the P6 move-invariance central open problem (its
executable arc concluded in Work 2-6), the P12 six terminal questions
(declared long targets), and "integral coefficients deferred by the D2
repairs of Works 2-2/2-17".  The third is the lineage's oldest standing
deferral — charter review repair D2 froze the *contract* (`Z`-coefficient
`A_cup` additionally requires a closed oriented carrier and a declared
ordered-face convention) and every nonclaims block since Work 2-2 has
carried "F₂ only; Z stays deferred".  This work takes that deferral:
the contract is implemented as frozen data and the Z-coefficient
content is measured family-wide on the fixtures that already exist
(T², Σ₂, S² oriented; the Klein bottle and RP² honestly excluded).
Nothing from P6's invariance arc is reopened (the Work-2-3/2-6 verdicts
stand); nothing from P12.

## 1. The contract (all measured)

- **The rings.**  `GradedZRing`: generators with degrees, an explicit
  finite monomial basis (the relation ideal as data), integer
  coefficients, the Koszul sign in every product.  Instantiations:
  `H^*(T²;Z)` (α²=β²=0, βα=−αβ), `H^*(S²;Z) = Z[u]/(u²)`, |u|=2,
  `H^*(Σ₂;Z)` (four degree-1 generators; only a₁b₁ and a₂b₂ live),
  and the point ring `Z` in degree 0 (the descent instantiation).
  Constructor screens (fail-closed): unit law, graded commutativity
  and associativity on all monomial pairs/triples, and — where a
  frozen F₂ quotient ring exists — the declared monomial map is
  screened to be a product homomorphism.  An engine-2 (sympy
  *noncommutative* expand + letter-sort reduction; a different
  arithmetic) agrees on **167 products** including deterministic
  signed pairs.
- **The ordered-face convention (frozen).**  `m(F)` is the
  left-to-right cup fold along the Work-2-3 canonical face tuple —
  for triangular faces, ascending vertex order; the stellar new
  vertex (id `max+1`) therefore cups LAST on every star face.  The
  **permutation law**: reordering the fold multiplies `m(F)` by the
  sign of the induced permutation on the odd-degree labels — measured
  over Z on every permutation of the witness patterns (degrees
  (0,1,1) on T²/Σ₂, swap sign −1; S² has no odd labels and records
  sign 1), while the *same* permutations over the frozen F₂ rings
  change nothing — **the F₂ invisibility control**: the sign structure
  F₂ was chosen to hide (charter §2) is now exhibited and controlled.
- **The orientation requirement (frozen).**  A deterministic
  consistent orientation (seed = triangle 0 stored order, DFS
  propagation, opposite-direction screen on every edge); the Klein
  bottle and RP² **fail it and are excluded** — charter repair D2's
  "non-orientable carriers are F₂-only", now a measured verdict on
  all five frozen surfaces (`OrientationExclusionNote`; recorded,
  never repaired).
- **Descent.**  The standing G5' gate re-runs green (negative control
  caught), and the point ring reproduces plain integer arithmetic on
  integer-labelled carriers — at `M = pt` the Z evaluator *is* the
  degree-0 arithmetic.

## 2. Signed Φ_M on the frozen carriers

The Work-2-3 carrier menu, read-only, over Z: the triangle and the
founding square evaluate to `αβ`; the tetrahedron boundary to
**α + β + 2αβ**; the octahedron to `1 + β + 2α`.  The **mod-2
compatibility screen**: `Φ_Z` reduced mod 2 equals the frozen F₂ `Φ_M`
on every carrier under the label lift (fail-closed) — the Z layer
extends, never contradicts.  The `2αβ` term of the tetrahedron carrier
is the **even shadow**: invisible to F₂, structural over Z.  At
`M = pt` the Work-2-3 symbolic Z-witness becomes an *exhaustive*
integer-box measurement ([-2,2]⁴, 625 quadruples: 149 zero / 380
even-nonzero / 96 odd; `u=0` defect of (3,5,7) = −105 = −abc).

## 3. The signed defects

- **The identities (certificate level).**  Over Z the stellar defect
  is `(AB+AC+BC)U − ABC` and the flip defect is `ACD+BCD−ABC−ABD` —
  each equals the graded tetrahedral boundary sum **minus twice the
  killed faces' values** (measured on real guarded moves, both Φ
  values recomputed from raw carriers; never trusted from formulas).
  The Work-2-3 universality "defect = Θ" is thereby an **F₂
  phenomenon**: over Z the killed-face terms survive with a minus
  sign, and the correction `2·killed` is exactly the even part.
- **The census (generator boxes, exhaustive).**  The rings are
  infinite; the declared universe is the generator box (zero plus
  every basis monomial — the unit included; see §5 defect 2).  With
  carrier-level agreement on the lex-first zero/nonzero/even
  witnesses plus deterministic strided samples:

  ```text
  ring    move   zero/total   even-nonzero   all-ones
  T^2     1-3     463/ 625          26          2 (even)
  T^2     2-2     467/ 625          22          0 (zero)
  S^2     1-3      57/  81           4          2 (even)
  S^2     2-2      59/  81           2          0 (zero)
  Sigma2  1-3    3525/4096          51          2 (even)
  Sigma2  2-2    3532/4096          44          0 (zero)
  ```

  The **even (F₂-blind) census** counts nonzero-over-Z / zero-mod-2
  defects; the **all-ones configuration defects 2 over Z and 0 over
  F₂ on every ring** (the Work-2-3 `M = pt` shadow, family-wide).
  Z-multilinearity is screened fail-closed per slot (additivity +
  negation on genuine Z-combinations), so the box determines the
  whole lattice defect — but densities stay box-scoped (no lattice
  claim).
- **The mod-2 bridge.**  `defect_Z` reduced mod 2 equals the frozen
  `pm.theta` on **every** generator-box quadruple of T² and S²
  (625 + 81, fail-closed).
- **The S₄ finding.**  `theta_z` is **neither symmetric nor
  antisymmetric** under odd swaps over Z (Θ(β,α,1,1) = α+β−2αβ vs
  swapped α+β+2αβ on T²; the same shape on Σ₂; S² trivially
  symmetric — no odd labels).  The S₄ symmetry of the F₂ Θ (Work
  2-17 R3) is an F₂ phenomenon; only the per-term Koszul signs
  survive (the ring's graded-commutativity screen).
- **Histories.**  Signed 3-move histories telescope through the frozen
  `MoveHistory` replay (net defect β−α on the octahedron sequence);
  the 1-3/3-1 round trip nets defect **exactly 0 over Z** and restores
  the carrier.  Illegal moves fail closed (G8 gates re-measured).

## 4. The integral Poincaré-duality table

- **The duals.**  Integral cocycles dual to the frozen named cycles
  (T²: row/column loops; Σ₂: the four Work-2-19 named cycles), solved
  exactly over `Fraction` with lexicographic pivots and free variables
  zero; coclosedness and the identity pairings re-measured fail-closed.
- **The determinant form computed.**  On the oriented grid torus the
  signed Alexander-Whitney cup measures
  `⟨(pα+qβ) ∪ (rα+sβ), [T²]⟩ == κ(ps − qr)` on the **full [-2,2]⁴ box**
  (625 combinations, fail-closed), with the measured orientation
  constant κ = **+1** — the cited determinant intersection form of
  Works 2-2/2-19, now *computed* on the fixture (still cited, not
  proved, in general).  The matrix is `((0,1),(−1,0))`: alternating,
  as graded commutativity demands.
- **Σ₂ certified.**  The 4×4 fixture cup matrix is antisymmetric with
  handle constants **(1, −1)** (the second handle's named-cycle
  orientation opposes the propagation convention — recorded, not
  repaired) and **all cross-handle terms zero**; the presented Z
  ring's structure constants are certified against the fixture
  (transport `aᵢ ↦ dualᵢ`), and the matrix reduces mod 2 to the frozen
  Work-2-7 cohomology-ring table through the dual transport.
- **Adjunction.**  `⟨γ, c ⌢ [M]⟩ == ⟨c ∪ γ, [M]⟩` for every dual pair
  — the **swapped-argument** integral form (over F₂ the swap was
  invisible; Work 2-3's identity was stated in the unswapped form).
- **The readings.**  `Z(K) = PD(Φ_Z(K))` measured on all four frozen
  carriers (integral 1-chains with cycle screens + class coordinates +
  0-chain weights): the tetrahedron reads **−a + b** (mod 2 the a+b
  class — the frozen Work-2-3 reading); triangle and square read the
  point class (0-chain weight 1); the octahedron reads −a + 2b.

## 5. Process log and decisions (self-caught defects, all module-side)

An unusually defect-dense construction run — eleven caught before
anything froze, several instructive:

1. **The Koszul transposition condition was inverted** (`j > i` for
   `i > j`): α·β evaluated to −αβ.  The graded-commutativity
   constructor screen is *blind* to this (both orders flip
   consistently); caught against the printed convention
   (`ba = −ab` with `ab` positive).
2. **The vacuous generator box**: the box excluded the unit monomial
   (conflating the empty monomial with the zero element), so *every*
   box defect was zero — "256/256 zeros" contradicting the separately
   computed all-ones defect 2.  The lineage's vacuity pattern (2-17
   twice, 2-19 once, now here): an all-zero census is a symptom, and
   the cross-screen disagreement is what catches it.
3. **Orientation propagation garble**: the two neighbour-case outputs
   were swapped; both cases reduce to the same rule — orient the
   neighbour as `(b, a, w)` (the cyclic order traversing the shared
   edge opposite to the current triangle).
4. **The `−[v0,v2]` boundary term**: `d2` initially added +[v0,v2];
   the directed boundary edge is `v2→v0`.
5. **The cup was evaluated on the propagated per-triangle
   orientations** — not a global vertex ordering, hence *not a cup
   representative at all* (the AW formula on reordered splits is not
   antisymmetric).  The class-level contradiction with the frozen F₂
   table caught it (⟨α∪β⟩ ≡ 0 mod 2 where the frozen engine says 1).
   Fix: the cup split uses the global vertex-id ordering (the frozen
   F₂ convention); the orientation of [M] enters only through the
   fundamental-pairing signs.
6. **Walk-chain coordinates**: the chain indexed the cycle's own edge
   sequence instead of fixture-edge coordinates (∂₁z ≠ 0 garbage).
7. **Screen-operator mix-ups** (three): ∂₁ applied to a *cochain*;
   the cocycle screen using the boundary operator; a missing
   orientation sign in a probe-side δ canonicalization.
8. **`verifies` recursion** in the PD reading (measure ↔ verify
   mutual calls) — refactored into a measure function plus a
   replaying wrapper.
9. **The negation screen negated `−x0` in every slot** instead of the
   slot's own witness element (slot 3 caught it).
10. **The swap-law screen raised on a law that is genuinely false over
    Z** — the fail-closed discipline catching mathematics rather than
    code: the screen became the S₄ *measurement* (§3), the honest
    outcome.
11. Experiment-side: the engine-2 letter multiset was looked up
    directly as an exponent vector (letters must be *counted* into
    exponents); the flip identity used the wrong incident faces
    ((0,1,3) for the actual (0,1,5)); two mangled Σ₂ transport loops
    (an undefined helper, then a single-index double sum); the scope
    grep initially rejected the `from apoly import X` root form; one
    placeholder-less f-string (pyflakes; the recurring pattern).

Decisions:

- **D1** — the ordered-face convention is the canonical-face fold of
  Work 2-3 (ascending for triangles): the carrier machinery's existing
  evaluation order *is* the convention, frozen rather than re-chosen.
- **D2** — the orientation is the deterministic BFS propagation; the
  orientation constant κ and the Σ₂ handle constant −1 are *measured
  and recorded*, never flipped to look canonical (no target-dependent
  choice, W79).
- **D3** — the mod-2 bridges run through the frozen surface: the
  declared monomial links (T², S²) and the frozen Work-2-7 cup-table
  transport along the duals (Σ₂); the frozen F₂ cup is parity-only
  (its signs die mod 2), so the *exact* independent checks use
  probe-side signed cups (review R1/R4).
- **D4** — the Z moves reuse the frozen `MoveCertificate` verbatim
  (its check `before + defect == after` holds over Z); only the defect
  convention changes (`after − before`).  Nothing in phi_m was
  touched.
- **D5** — the classifications are exhaustive only over the declared
  boxes (generator boxes with the unit included; the M=pt integer
  box), with Z-multilinearity screened on witnesses: the box
  determines the lattice defect, but densities stay box-scoped.
- **D6** — the exclusions (Klein, RP²) are measured verdicts carried
  as data; the module raises on orientation attempts, it does not
  degrade to F₂ silently.

Runtime ≈ 5 s; two runs byte-identical; exp201–218 re-run PASS
(no prior module touched; git status clean apart from the four new
artifacts).

## 6. Independent review record (read-only attack)

`experiments/review219_probe.py`, ten findings, all recorded:

| id | finding | disposition |
|---|---|---|
| R1 | a third cup route (probe-local signed AW, different loop structure) reproduces the determinant box: 625/625 == ps − qr | recorded |
| R2 | an independent sympy noncommutative recount of the T² 1-3 generator box: 463/625 zero, 26 even; all three lex-first witnesses match | recorded |
| R3 | the permutation law extends beyond the module's triangle witnesses to a quad face: all 24 orders sign-correct | recorded |
| R4 | the Σ₂ cup matrix: frozen-F₂ parity bridge on reduced duals AND an exact probe-side signed cup both agree | recorded (the probe's first draft sign-weighted a mod-2-reduced cochain — a category error, probe-side fix) |
| R5 | every PD reading coordinate re-derived through the adjunction identity (independent of the module's pairing computation) | recorded |
| R6 | beyond-builtin forgeries: an antisymmetric-but-sign-flipped duality table; tampered lex-first witnesses and flags (not just counts) — all rejected on replay | recorded (the probe's first tamper was an identity no-op — redone genuinely; the recurring probe-over-assertion pattern, fourth work in a row) |
| R7 | module imports no sympy (engine-2 lives in the experiment); 79 fail-closed raise sites; pyflakes clean | recorded |
| R8 | `phi_z_table` full-replays identically (serialized digest stable) | recorded |

Disposition: no module-side defect found in review (all eleven
construction defects of §5 were self-caught by the screens and
cross-checks); no change to scope or ledger.

## 7. Nonclaims

No proof of any cited line (the fixture cohomology rings are presented
data with contract screens; Poincaré duality, the cap/cup adjunction,
and the determinant form are measured tables — the determinant form is
now *computed* on the fixture, not proved in general); the rings are
infinite — defect classifications are exhaustive only over the
declared generator/integer boxes, with multilinearity screened on
witnesses and densities box-scoped; **no move-invariance claim of any
kind** (the Work-2-3 verdict stands; over Z the defects are larger,
never smaller — the killed-face terms survive with a minus sign); no
Z-coefficient labels on non-orientable carriers (Klein and RP²
excluded by charter repair D2, recorded as verdicts); no Z-coefficient
remedies (Work 2-6 stays F₂), no state sums, no covers, no `K^∨`, no
embeddings, nothing in dimension 3; no theta_z S₄ claim over Z (refuted
by measurement); no recovery, refinement, or classification of scalar
Φ (W58 guardrail); constructor stance throughout.

## 8. Next steps (charter §9 ordering)

The repair-D2 deferral — the last standing one — is retired: the
Z-coefficient `A_cup` contract is executable frozen data with measured
content on the three oriented fixtures.  Remaining directions are the
two long targets of `work2-19.md` §6: the **P6 move-invariance central
open problem** (whose natural next probe is now Z-flavoured — the
Work-2-6 remedy falsifier suite over Z, where the even defects live:
do the macroface/µ-transfer/correction remedies still restore Φ when
the correction must cancel *odd and even* parts separately?) and the
**P12 six terminal questions** (behind their prerequisite fixtures).
No open obligation registered.
