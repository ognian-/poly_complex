# Work 2-22 — The even part of the Z correction as a standalone
object: class-visible at the fixture, chain-unobstructed on the carrier

Status: complete.  Twenty-first implementation chunk of the lineage-2
charter (`work2-1.md` path P6 continuation; `work2-21.md` §8 named
this the natural next cut — the *interaction* the Z layer exposes).
Scope selected, executed, adversarially reviewed, and logged here.
One ledger row inserted (`homology.phi-even-class`, now 127 records);
no prior lineage-2 module, experiment, or log touched (exp201–220
re-run PASS after the chunk).

Date: 2026-08-22

Artifacts:

- `apoly/phi_even.py` — the canonical `EvenSplit` (even = element −
  the {0,1}-lift of the mod-2 reduction), `killed_value`/`born_value`
  with the Work-2-20/2-21 identities re-screened per quadruple, the
  declared split `TransportedReading` (degrees 1/2 along the frozen
  dual cocycles and the top representative; the raw constant
  untransported), the exact-solve `BoundaryVerdict` (1-cycles) and
  the mirrored 0-chain verdict, the `FixtureContext` fast path
  (screened against the frozen transport on strided witnesses), the
  `EvenCensusRow` classification, the carrier chain complex
  (orientation propagation, d1/d2, β₁ over Q), the `EvenChainRow`
  on-carrier measurements, and `even_part_table`;
- `experiments/exp221_phi_even.py` — one deterministic fail-fast
  experiment (§A–§H, **28 gates**, ~67 s), byte-identical runs;
- `experiments/review221_probe.py` — the independent read-only review
  (R1–R7, §6);
- `work2-22.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

Work 2-21 §8 registered two directions: the P6 continuation — "the
natural next cut is the *interaction* the Z layer now exposes — the
correction complex's **even part as a standalone object** (the
(−2)×star chain is a closed-even 2-chain; is it a boundary on the
fixtures? the Work-2-20 cap/pairing machinery can measure this), or
the permuted-id reordering signs (R3b's 44 differences) organized as
a cocycle on the move graph" — and the P12 long targets (behind
prerequisite fixtures).  This work takes the **even part**: it is the
direct continuation of the Work-2-21 headline (the even burden, mass
≥ 2, the (−2)×star correction), it consumes the frozen Work-2-20
transport machinery exactly as §8 named, and it is bounded.  The
§8 parenthetical guess turns out to be **half wrong as stated** — the
falsification is itself a finding (§E below): the on-carrier even
chain is *not* closed; what survives is the transport-level boundary
question, answered yes-with-integral-witnesses.  The reordering-sign
cocycle needs a move-graph structure not yet built — registered as
the next step.  Nothing else leaked in (nonclaims §7).

## 1. The canonical even/odd split (§A)

`even = element − lift(element mod 2)` coefficient-wise (odd ∈ {0,1},
even coefficient-wise even; screened).  The standalone-object fact
that reframes the Work-2-20/2-21 census: **E ≠ 0 whenever some
coefficient escapes {0,1}** — a −1 coefficient contributes −2 to the
even part while remaining mod-2 *visible*.  So the even-part census
is strictly larger than the Work-2-20 even burden:

```text
E ≠ 0  =  f2-blind (defect ≡ 0 mod 2, nonzero)  +  with-odd (a −1 out there)
```

measured on every ring/move box, with the f2-blind count cross-checked
count-by-count against `classify_z_defects` (fail-closed).  The
killed/born/Θ identities (`defect = born − killed = Θ − 2·killed`,
`Θ = born + killed`) re-screened on every quadruple.  The all-ones
row: defect 2 at 1-3 (the constant even burden), 0 at 2-2 (a flip
preserves the face count).

## 2. The transport: the even burden's class (§B–§C)

The declared split transport (Work-2-20's choices, verbatim): degree-1
monomials → frozen dual cocycles → capped 1-cycle → class coordinates
⟨dual_i, c∩[M]⟩; degree-2 monomials → the declared top representative
→ capped 0-chain → total; the degree-0 constant recorded raw (no
reading declared — the M = pt shadow *as transport resolution*).
Screens: the transport reproduces `pd_reading_z` on all four frozen
T² carriers exactly; class(x) = Mᵀx₁ against the frozen cup matrix on
every transported element; class(defect) = class(Θ) − 2·class(killed)
and the parity bridge class(defect) ≡ class(Θ) mod 2 on every
quadruple; transport-linearity transport(2k) = 2·transport(k).

The census (full generator boxes, both moves):

```text
ring    move  total zero | E≠0 (f2-blind + with-odd) vis invis pure-0 | k_cls k_top
pt      1-3      16   11 |    2 ( 1 +   1)            0    2    2    |    0     0
pt      2-2      16   12 |    2 ( 0 +   2)            0    2    2    |    0     0
S^2     1-3      81   57 |    9 ( 4 +   5)            7    2    2    |    0     9
S^2     2-2      81   59 |   14 ( 2 +  12)           10    4    4    |    0    15
T^2     1-3     625  463 |   81 (26 +  55)           79    2    2    |   30    45
T^2     2-2     625  467 |  110 (22 +  88)          102    8    8    |   52    81
Sigma2  1-3    4096 3525 |  286 (51 + 235)          284    2    2    |   96   144
Sigma2  2-2    4096 3532 |  380 (44 + 336)          366   14   14    |  168   268
```

**Headline rows**: every *non-constant* even part is class-visible on
every declared box — the invisible ones are exactly the **pure
constants** (2, 8, 2, 14, 2, 4, and all of M = pt); no mixed-degree
invisible witness arose, i.e. the declared transport's potential
kernel (Σ₂'s two top monomials map to one top representative) is never
hit on the boxes (recorded; no kernel claim).  The even correction
2·killed shifts the integral class on 30/625 (T² 1-3) up to 168/4096
(Σ₂ 2-2) quadruples — invisible mod 2 by the parity bridge — and on
S² shifts only the top reading (no degree-1 classes there).  M = pt:
all even burdens are constants, invisible by construction, no fixture
declared (fail-closed).

## 3. The boundary question, transport level (§D)

Every transported 1-cycle measured for boundary membership by an
exact rational solve of d2·x = z (lexicographic pivots, free variables
zero; the solver cross-driven three ways — module, φ_z's frozen
solver, sympy linsolve).  **The agreement screen
solvable ⟺ class coordinates vanish holds on every measured verdict**
— the full T² boxes: 1250 verdicts, fail-closed; Σ₂/S² strided
verdicts agree.  Every solvable verdict carried an **integral
canonical witness** (applied to d2 and checked); no fractional
canonical solution arose on any declared fixture (recorded, with the
honest nonclaim that a fractional canonical solution would not decide
integral boundary membership in general).  The 0-chain reading gets
the mirrored d1-solve verdict (solvable ⟺ total vanishes), sampled in
agreement.  The exhibits decouple the two levels of the reading:
−2α transports to a nonvanishing-class cycle (unsolvable), −2αβ to a
zero cycle that bounds trivially while its 0-chain total −2 is *not* a
boundary.

## 4. The boundary question, carrier level — the §8 guess falsified (§E)

On real guarded moves on real closed carriers (tetrahedron boundary
and octahedron 1-3, octahedron 2-2, the all-unit torus-grid carrier
1-3 and 2-2), the even chain **2×(born faces)** is measured on the
after-carrier:

```text
row        kind ornt link closed bounds canon-int b1   defect        even?
tetra 1-3  1-3    -1   -1 False True   True      0->0  beta + alpha False
octa 1-3   1-3    -1   -1 False True   True      0->0  beta + alpha False
octa 2-2   2-2    +1   +1 False True   True      0->0  beta - alpha True
grid 1-3   1-3    -1   -1 False True   True      2->2  2            True
grid 2-2   2-2    -1   -1 False True   True      2->2  0            False
```

- **The literal §8 phrasing is false**: ∂(2·born) = 2·link ≠ 0 on
  every row — the even chain is *not* closed (the killed face's
  would-be boundary is exposed).  Recorded as a falsification, in the
  Work-2-21 §5 tradition.
- **The salvage**: the link cycle bounds the born chain itself (the
  canonical solve is integral on every row; n = 1 — no torsion
  obstruction), the link identity ∂(born) = t·∂(killed) holds with one
  measured global sign per row, and the before/after propagated
  orientations agree up to one measured global sign on the common
  subcomplex (both signs occur across the menu — data, never
  normalized; the review R3 confirms t = s probe-invariantly).
- **β₁ is preserved** by every measured move (2→2 on the grid, 0→0 on
  the spheres; ranks over Q cross-checked against sympy).
- The all-unit genus-1 carrier: 1-3 defects the constant 2
  (class-invisible by transport), 2-2 defects 0 — both
  chain-unobstructed.

**Conclusion**: the even burden has **no chain-level shadow** on any
declared carrier — it is a value-level (ring-level) phenomenon,
topologically visible only through the fixture transport (§2).

## 5. Process log and decisions (self-caught defects)

1. **The agreement-flag inversion** — the boundary verdict's
   `agreement` was computed as `not any(class)` in both branches; for
   an *unsolvable* cycle with nonvanishing class that is the consistent
   case, and the screen raised on it (caught by the census on the quad
   `1,1,1,β`, whose even part −2+2β transports to a class-(−2,0)
   cycle).  Fixed to `solvable == (not any(class))`.
2. **The any-of-products cycle screen** — `any(one_chain[e]·d1[e][v])
   is not `sum(...) != 0`: individual boundary terms can be nonzero
   while the vertex balance cancels.  Caught by the element β (its
   cap has ±1 entries that cancel per vertex).
3. **The Θ identity screen was mis-stated** (`Θ + killed = born`
   instead of `Θ = born + killed`) — caught by the very first
   identity-screened quadruple.
4. **The split-semantics slip** — I first assumed E ≠ 0 equals the
   Work-2-20 even census plus the zeros; the cross-check failed and
   forced the honest reading (§1): E ≠ 0 ⟺ some coefficient outside
   {0,1}, the strictly larger census, now decomposed and cross-checked
   in both parts.
5. **The weighted-degree bug** — `_degree_profile` classified
   monomials by exponent *sum*; S²'s generator (exponent 1, degree 2)
   landed in the degree-1 slots and the transport guard fired.
6. **The cyclic-orientation comparison** — the before/after
   orientation sign was compared as literal triples; (2,1,3) and
   (1,3,2) are the *same* orientation, and the octa flip row raised a
   bogus non-constant sign.  Fixed to cyclic comparison.
7. **Matrix layout** in the frozen-path solves: `d1_z`/`d2_z` return
   per-cell *columns*; the chain solves need the transpose (caught as
   an IndexError on the 0-chain verdict).
8. Experiment/probe-side: the 2-2 all-ones defect asserted as 2 (it
   is 0 — face count preserved); `not (0,0,0,0)` truthiness; the
   engine's term splitter iterating a Mul's args as terms; the review
   probe's payload-slot swap (basis position 1 is β, not α); the
   review's random "cycles" (random vectors are not cycles — replaced
   by constructed boundaries and class-carrying combinations); the
   review's tampered dual flipped a *zero* entry (the recurring
   identity-tamper trap, fifth occurrence in the lineage) — the honest
   tamper fails *closed* inside the cap's cycle screen.

Decisions:

- **D1** — the even part is the canonical split (mod-2 lift), not the
  "all-even defect" alone; both censuses recorded and cross-checked,
  never conflated.
- **D2** — the transport is Work-2-20's declaration verbatim (duals,
  top representative, degree-0 untransported); the fast path is an
  optimization screened against the frozen path on strided witnesses.
- **D3** — boundary verdicts are canonical-solver verdicts plus
  applied integral witnesses; the agreement screens are fail-closed
  but fixture-scoped (free H₁ measured on the declared fixtures);
  no saturation claims.
- **D4** — the on-carrier even chain is the born-faces chain of a
  real move (no abstract 3-chains; the carriers are 2-complexes); the
  §8 phrasing is falsified, never repaired.
- **D5** — the orientation/link signs are measured data (both signs
  occur); never normalized to look canonical.
- **D6** — ledger id `homology.phi-even-class`; insertion strictly
  additive (verified against `git HEAD`: all 126 pre-existing records
  byte-identical).

Runtime ≈ 67 s (the two Σ₂ censuses with full replay dominate); two
runs byte-identical; pyflakes clean; exp201–220 re-run PASS (§8).

## 6. Independent review record (read-only attack)

`experiments/review221_probe.py`, nine findings, all recorded:

| id | finding | disposition |
|---|---|---|
| R1 | an independent probe-local arithmetic recounts the whole T² 1-3 even census — all seven counts match (E≠0 81, f2-blind 26, visible 79, killed-class 30, …) | recorded |
| R2a | three-way dual-cocycle agreement: the module's solver, φ_z's frozen solver, and a probe-driven system all return the same integral duals | recorded |
| R2b | boundary verdicts vs sympy `linsolve` on 60 genuine cycles (constructed boundaries and class-carrying combinations): solvability agrees everywhere; classes vanish exactly on the solvable ones | recorded |
| R2c | the rank code agrees with sympy `Matrix.rank` (β₁ = 2 grid, 0 tetrahedron) | recorded |
| R3 | the link identity ∂(born) = t·∂(killed) re-derived on all five rows with an independent BFS/ascending-seed orientation; **t = s (the orientation-agreement sign) is probe-invariant** and matches the module on every row | recorded |
| R4 | class coordinates reproduced through the cochain route (`cup_aw_z` + `fundamental_pairing`, 25 combinations × 2 duals) — the adjunction bridge | recorded |
| R5 | forgeries rejected: census rows (pure-constant count, emptied witnesses), verdicts (denominator, class coords), readings, chain rows (link verdict, defect payload); a tampered context (nonzero dual flipped) fails **closed** inside the cap's cycle screen | recorded |
| R6 | module roots `phi_m`/`phi_z` only (fixtures lazy); 56 raise sites; no sympy; pyflakes clean | recorded |
| R7 | `even_part_table` full-replays identically (serialized digest stable) | recorded |

Disposition: no module-side defect found in review (the eight
construction defects of §5 were self-caught by the screens and the
cross-checks); no change to scope or ledger.

## 7. Nonclaims

No move-invariance claim of any kind — Φ_M/Φ_Z remain non-move-invariant
(the Work-2-3/2-20 verdicts stand; every measurement here is a
remedy-side reading, never a repair).  The censuses are box-scoped
(the rings are infinite).  The boundary verdicts are the canonical
solver's verdicts plus explicit applied witnesses — **no
lattice/saturation claim** (a fractional canonical solution would not
decide integral boundary membership in general; none arose on the
declared fixtures).  The boundary/class agreement screens are
fixture-scoped (free H₁ measured on the declared fixtures).  **No
claim that the transport sees every even part beyond the boxes** (no
mixed-invisible witness arose; no kernel-emptiness claim).  No Z
labels on non-orientable carriers (charter repair D2); no state sums
(W43), no K^∨ (P9), no covers (P3), no rewrite systems (P4), no
arithmetic-move combinations (P12); no Φ-recovery claims (W58); no
succinctness claims (W91); no proof of the cited Work-2-20
transport/duality machinery, the cap adjunction, or the fixture
cohomology rings (all measured constructions and frozen bridges); the
on-carrier even chain lives on 2-complexes (no 3-chain level claimed);
constructor stance throughout.

## 8. Next steps (charter §9 ordering)

The even part is now a standalone object at both levels, and the §8
guess is settled (falsified as phrased, salvaged at the transport
level).  Remaining directions:

1. **P6 continuation**: the reordering-signs cocycle — Work 2-21's
   R3b found 44 genuine Koszul-reordering sign differences on a
   permuted-id mesh fixture; organizing them as a cocycle on the move
   graph needs a move-graph structure (squares of moves, the
   pentagon/hexagon relations) not yet built — the natural prerequisite
   slice.  Alternatively, the even part's *S²-only top channel*
   (§2: killed_top 9/15 on S², killed_class 0) invites a focused probe
   of the top reading's behaviour under long move histories.
2. **P12 terminal questions** (long targets, behind prerequisite
   fixtures) — unchanged from Works 2-20/2-21 §8.

No open obligation registered.
