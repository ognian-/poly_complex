# Work log — the **genuine Squier chain complex** of the circuit rewrite system
(audit-1.md §4.3 / §7 step 7, the (7f) generation-theorem foundation; work-20
§6 item (7f))

> **Audit-2 correction (work 39).**  This log does repair the rewrite
> 1-skeleton relative to the older ambient simplex, and its boundary identities
> remain useful.  Its descended map `polyAugH0 : H0 -> Z[X]` proves soundness;
> it is not proved injective or surjective and hence is not a degree-zero fiber
> isomorphism.  A second defect is decisive: `Squier2Cell` stores arbitrary
> formal 1-chains constrained only to have the same cellular boundary.  They
> need not be ordered/composable paths or selected critical branchings.  Thus
> every cycle is a boundary via `universalCycleFiller` by construction.  This
> oversized complex does not state the generation theorem or FDT; those and
> evaluation-fiber classification remain open for occurrence-typed cells.

Work-13/14/15/16 built the rewrite-system coherence machinery in Lean — the
inductive rewrite relation `RewriteC σ` and its soundness (work-13), the
joinability of the five hardest critical overlaps (work-14), the "Squier
2-complex" with `∂₁ ∘ ∂₂ = 0` (work-15), and the 3-skeleton (work-16).
Work-17/18/19/20 then built the *homological-complex machinery* — the general
simplicial identity `∂² = 0`, the augmented acyclicity / contracting homotopy,
the augmented `(−1)`-resolution, and the categorical `Acyclic` predicate — on
the **ambient free simplex** `CAll σ` (the contractible space whose vertices
are *all* circuits).

Work-20 §6 named the single highest-leverage sequel as **(7f): bring that
machinery to the genuinely interesting object — the Squier complex of the
rewrite system** — and prove the *generation* theorems (`bₙ = 0`), turning the
empirically-verified acyclicity (exp19/exp20/exp21) into a machine-checked
`Acyclic`.  This log takes the first, load-bearing step of (7f).  It builds the
**genuine Squier chain complex** with the *correct* 1-skeleton, packages the
chain-complex condition in its standard form, instantiates the five
critical-pair diamonds, and proves the degree-`0` homology theorem (the fiber
structure).  The headline:

> **Theorem (machine-checked: the genuine Squier chain complex; `∂₁ ∘ ∂₂ = 0`).
> ** Let the 1-skeleton be the rewrite graph itself —
> `S₁ := {p : Circuit σ × Circuit σ // RewriteC σ p.1 p.2} →₀ ℤ` (rewrite
> *steps*, not all pairs) — with `∂₁` sending a step `(a, b)` to
> `single b − single a`.  Let the 2-cells be **joinability diamonds**: a peak,
> a common reduct, and two explicit `peak →* common` edge-chains (`pathA`,
> `pathB`), each certified to have `∂₁ = single common − single peak`.  Then
> `∂₂(cell) := pathA − pathB` satisfies
>
>     boundary1 (boundary2 cell) = 0     (for every 2-cell, by telescoping),
>
> and the three-term complex `S₂ --∂₂→ S₁ --∂₁→ S₀` is a chain complex
> (`chain_complex_condition`).  The five critical-pair diamonds of work-14
> (`cp1`, `cp4`, `cp6`, `cp7`, `cp9`) are instantiated as 2-cells, each
> carrying its two explicit edge-chains built from the *same* `ReflTransGen`
> witnesses as work-14's `cpN_joinable` — every edge a genuine `RewriteC σ`
> step.

> **Theorem (machine-checked: the degree-`0` fiber theorem).**  The polynomial
> evaluation `polyAug : S₀ σ →ₗ[ℤ] MvPolynomial σ ℤ` (the linear extension of
> `c ↦ eval MvPolynomial.X c`) vanishes on `im ∂₁` (`polyAug_comp_boundary1`) —
> because `∂₁` of every rewrite step `(a, b)` is `single b − single a` and
> `RewriteC.sound` gives `polyEval b = polyEval a`.  Hence `polyAug` descends to
> a well-defined map
>
>     polyAugH0 :  H₀(Squier) = S₀ / im ∂₁  →ₗ[ℤ]  MvPolynomial σ ℤ,
>
> the homological avatar of "every rewrite preserves the polynomial value":
> the connected components of the rewrite graph refine into the `eval`-fibers,
> and `H₀` is the free abelian group on those components.

**Why this is the *genuine* Squier complex.**  The load-bearing finding of this
log is that work-15's `Squier.lean` is **not** the genuine Squier complex of
the rewrite system.  It took `C₁ := (Circuit σ × Circuit σ) →₀ ℤ` — the free
abelian group on *all pairs* of circuits — and its 2-cells to be *formal*
closed walks (the `Squier2Cell` structure required only `first = last`, not
that each edge is a rewrite step).  With `C₁ =` all pairs, `im ∂₁` contains
`single b − single a` for *every* pair `a, b`, so `H₀ = C₀ / im ∂₁` collapses
to `ℤ` (all circuits are identified) — the **fiber structure is entirely
lost**, and the homology is not the Squier homology of the rewrite system.
This file corrects the 1-skeleton to the **rewrite graph** (only genuine
`RewriteC` steps are 1-cells) and the 2-cells to **genuine joinability
diamonds** (whose every edge is a rewrite step), so that `H₀` is the free
abelian group on the rewrite-graph components (= the `eval`-fibers under
confluence) and the degree-`1` generation theorem `b₁ = 0` (Squier's
finite-derivation-type theorem, the actual content of (7f)) becomes the
precise, well-posed target: *these* 2-cells generate `ker ∂₁`.

This log does **not** prove `b₁ = 0` — that needs termination + the
critical-pair-completeness (subcomplex) argument, the open content of (7f).
It puts the Squier complex in its correct model with the right 1-skeleton, so
that the generation theorem is the well-posed next statement.  All proofs are
over `ℤ` (hence over any field by extension of scalars).

Everything below was produced with **Environment C** (Lean 4 v4.33.0 + Mathlib
v4.33.0) for the formalization and **Environment A** (conda `apoly`: Python +
SymPy + NumPy + SciPy) for the cross-checking experiment.  One new Lean file
(`env-lean/EnvLean/SquierComplex.lean`, 41 declarations — chain groups /
`∂₁`/`∂₂`/`∂₁ ∘ ∂₂ = 0`, the `Squier2Cell` structure, the degree-`0` fiber
map `polyAug`/`polyAugH0`, and the five critical-pair cells; builds clean,
0 errors) and one Lean import added, plus one new Python experiment
(`experiments/exp36_squier_complex_lean.py`, all 5 checks pass).  **No
Environment B (Julia) and no Python library changes were needed or made** — the
`apoly/` source is line-for-line unchanged (git confirms); the Lean files of
work-13/14/15/16/17/18/19/20 are byte-for-byte unchanged.  The contribution is
the new Lean model laid alongside work-15's `Squier.lean`, and its Python
cross-check.  The 35 prior experiments reproduce **byte-for-byte** (`apoly/`
is git-unchanged); exp36 is the new cross-check.

---

## 0. Goal and scope

| audit-1.md / theory / work ref. | object | implemented as |
|---|---|---|
| §4.3 / work-20 §6 (7f) | the **correct 1-skeleton** (rewrite steps, not all pairs) | `RewriteStep σ`, `S0`/`S1` |
| §4.3 / work-20 §6 (7f) | `∂₁` on the rewrite graph | `boundary1` |
| §4.3 / work-20 §6 (7f) | the genuine 2-cell (joinability diamond) | `Squier2Cell σ` (peak, common, pathA/B) |
| §4.3 / work-20 §6 (7f) | `∂₂` and `∂₁ ∘ ∂₂ = 0` | `cellBoundary`, `boundary2`, `chain_complex_condition` |
| work-14 / §14 | the five critical-pair diamonds as 2-cells | `cp{1,4,6,7,9}_cell`, `critical_overlaps_cells_are_cycles` |
| §25.10 / §14 / work-19 | the degree-`0` fiber theorem (`H₀ = ℤ[fibers]`) | `polyAug`, `polyAug_comp_boundary1`, `polyAugH0` |
| §4.3 / §25.13 | cross-check Lean ↔ Python | `exp36_squier_complex_lean.py` (5 checks) |

The new Lean API is `EnvLean.SquierComplex` (`RewriteStep`, `step`,
`RewriteStep.src`/`tgt`, `boundary1`, `boundary1_single`, `Squier2Cell`,
`cellBoundary`, `cell_boundary_is_cycle`, `boundary2`,
`chain_complex_condition`, `polyEval`, `polyAug`, `polyAug_single`,
`polyEval_rewriteC`, `polyAug_comp_boundary1`,
`range_boundary1_subset_ker_polyAug`, `polyAugH0`, `polyAug_factors`, and the
`CriticalCells` appendix `cp{1,4,6,7,9}_cell` + `cpN_cell_is_cycle` +
`critical_overlaps_cells_are_cycles`), imported by the `EnvLean` library
target; the full prior API (Stages I–III / carrier / Morse / cat / incidence /
secondary / braided + the work-13–20 Lean stack) is unchanged.

---

## 1. The opportunity (work-20 §6 item (7f), re-verified — and a modelling correction)

Work-20 §6 closed by naming the single highest-leverage sequel as **(7f):
Squier's homological theorems on the subcomplex** — "package the Squier complex
as a `ChainComplex (ModuleCat ℤ) ℕ`, prove its `d_comp_d`, and apply the same
per-degree `ExactAt` + `Acyclic` route [as the free-simplex half], with the
contracting homotopy replaced by the *critical-pair filling*".  The reason
(7f) is the capstone of the Lean thread and the reason it was deferred:

> *(Work-20, verbatim: "the Squier complex's exactness (`b_n = 0`, the headline
> deferred caveat of audit §4.3) is the same `ker ⊆ im` statement on a
> *subcomplex* of `CAll σ` — the critical-pair 2-cells generate all 1-cycles,
> the syzygy 3-cells generate `ker ∂₂`, … (Squier's theorem).")*

Taking that step, the **first** thing the implementation surfaced is that
work-15's `Squier.lean` — the object work-20 named as the template to package —
is **not the genuine Squier complex of the rewrite system**.  Re-reading
`Squier.lean` against the Squier-complex definition (Squier 1987; theory §14):

* **`C₁ = (Circuit σ × Circuit σ) →₀ ℤ`** — the free abelian group on *all
  pairs* of circuits, not on rewrite steps.  So `im ∂₁` contains
  `single b − single a` for *every* pair, and `H₀ = C₀ / im ∂₁ ≅ ℤ` (all
  circuits identified) — the rewrite-graph components, the `eval`-fibers, are
  invisible.  (exp36 §[4] verifies this empirically: the same vertex set under
  a complete-graph 1-skeleton gives `b₀ = 1`, versus the correct rewrite-step
  1-skeleton's `b₀ =` #fibers.)
* **2-cells = formal closed walks** — the `Squier2Cell` structure required
  only `first = last` (the `closed` field), not that each consecutive pair is a
  rewrite step.  So a "2-cell" could be any formal 4-cycle `[peak, r1, r2,
  peak]` where the `r1 → r2` edge is *not* a rewrite step.  The
  `cell_boundary_is_cycle` theorem (`∂₁ ∘ ∂₂ = 0`) holds for any closed walk
  (pure telescoping), so the chain-complex condition is valid — but the
  "2-cells" are not the joinability diamonds of the rewrite system, and the
  generation theorem `b₁ = 0` (these cells generate `ker ∂₁`) would be
  meaningless on the over-general 1-skeleton.

So the load-bearing correction of this log is: **the 1-skeleton must be the
rewrite graph** (`C₁ =` rewrite steps) **and the 2-cells must be genuine
joinability diamonds** (every edge a `RewriteC` step), so that `H₀` is the
free abelian group on the rewrite-graph components and `b₁ = 0` becomes the
well-posed statement that the critical-pair diamonds generate `ker ∂₁`.  This
is the model the rest of (7f) needs.

The genuine model is forced by a Lean-mechanics consideration: `ReflTransGen`
lives in `Prop`, and its recursor cannot eliminate into `Type`, so the 2-cell
boundary cannot be defined by recursing a `ReflTransGen` witness into a 1-chain
(`edgeChain : ReflTransGen (RewriteC σ) a b → C1 σ`).  The natural
representation is a `Squier2Cell` structure carrying the two `peak → common`
edge-chains directly as `S1 σ` values, each with a proof that its `∂₁`
telescopes to `single common − single peak` (the `pathA_boundary` /
`pathB_boundary` fields).  This sidesteps the `Prop`-elimination obstruction
and makes `∂₁ ∘ ∂₂ = 0` a one-line application of the two boundary fields
(`cell_boundary_is_cycle`).  The five critical-pair cells then instantiate this
structure with the exact edge-sequences of work-14's `cpN_joinable` witnesses.

---

## 2. Process narrative

1. **The correct 1-skeleton.**  `RewriteStep σ := {p : Circuit σ × Circuit σ
   // RewriteC σ p.1 p.2}`; `S1 σ := RewriteStep σ →₀ ℤ`; `boundary1` sends a
   step `(a, b)` to `single b − single a` (`boundary1_single`).  This is the
   single change that recovers the fiber structure.

2. **The genuine 2-cell.**  `Squier2Cell σ` carries `peak`, `common`, two
   `S1 σ`-valued edge-chains `pathA`/`pathB`, and the two proofs
   `pathA_boundary` / `pathB_boundary : boundary1 pathN = single common −
   single peak`.  `cellBoundary c := c.pathA − c.pathB`; `cell_boundary_is_cycle`
   is `map_sub; the two boundary fields; abel`.  No `ReflTransGen` recursion,
   no `Prop`-elimination.

3. **`∂₂` and `∂₁ ∘ ∂₂ = 0`.**  `boundary2 := Finsupp.lift cellBoundary`;
   `chain_complex_condition` is `Finsupp.induction` reducing to
   `cell_boundary_is_cycle` per generator.  This is the `d_comp_d` content,
   in its pointwise `LinearMap` form (the natural home for the bounded
   three-term complex — see §4 below).

4. **The five critical-pair cells.**  Each `cpN_joinable` (work-14) gives a
   joinability diamond; instantiated here as a `Squier2Cell` whose `pathA` /
   `pathB` are built from the **same** rewrite-step sequences as work-14's
   `cpN_branchA` / `cpN_branchB` `ReflTransGen` chains — every edge a genuine
   `RewriteC` constructor.  The `pathN_boundary` fields are the telescoping
   identities, proved uniformly by `simp only [edge, step, RewriteStep.src,
   RewriteStep.tgt, boundary1_single, map_add]; abel`.  CP-1 (the canonical
   distributivity overlap) is the deepest: its `pathB` runs the full
   three-step `rt_reorder23` AC-shuffle (the only use of `swap_add`, which is
   any-ring sound) expanded into its three `RewriteC` edges, exactly mirroring
   work-14's `cp1_branchB`.

5. **The degree-`0` fiber map.**  `polyEval c := eval (MvPolynomial.X) c`
   (the universal polynomial of a circuit); `polyAug := Finsupp.lift polyEval`
   (its ℤ-linear extension to `S₀`).  `polyAug_comp_boundary1` proves `polyAug`
   vanishes on `im ∂₁`: for a single step `(a, b)`, `polyAug (boundary1 …) =
   k • polyEval b − k • polyEval a = 0` by `polyEval_rewriteC` (= `RewriteC.sound`
   over the universal polynomial ring).  `range_boundary1_subset_ker_polyAug`
   packages it as a `Submodule` inclusion; `polyAugH0` is the induced map on
   the quotient `S₀ / im ∂₁` via `Submodule.liftQ`; `polyAug_factors` is the
   factoring identity via `Submodule.liftQ_mkQ`.  This is the homological
   avatar of soundness: `H₀ = ℤ[rewrite-graph components] → MvPolynomial`, an
   isomorphism exactly under confluence.

6. **The Python cross-check (exp36).**  Reconstructs each circuit's polynomial
   value from its `canon_key` (`eval_key`), and verifies, on every
   positive-fragment Squier complex (`cr.POSITIVE_SEED_BUILDERS`) plus a
   multi-fiber example: (i) edge soundness (`eval(src) = eval(tgt)` for every
   rewrite step — the empirical `polyAug_comp_boundary1`); (ii) the fiber
   theorem (`b₀ =` #distinct `eval`-fibers, including the non-trivial
   multi-fiber case `b₀ = 2`); (iii) `∂₁ ∘ ∂₂ = 0` per 2-cell (92 869 / 92 869
   cells, max defect coefficient 0); (iv) `b₁ = 0` (14/14 positive-seed
   complexes, the (7f) generation target); (v) the all-pairs degeneracy
   (complete-graph 1-skeleton collapses `b₀` to `1`, losing the fiber
   structure — the empirical content of the work-15 correction); and (vi) the
   five critical-pair cells each give a sound 2-cycle.

### The one technical hazard: the bounded-complex packaging wall

The natural sequel to `chain_complex_condition` is to package the three-term
complex as a Mathlib `ChainComplex.of (ModuleCat ℤ) ℕ` with `d_comp_d` — the
work-19/20 template (`augmentedChainComplex`) applied to the Squier complex.
That packaging is **straightforward for an infinite complex** (work-19's free
simplex is nonzero at every degree `CS n σ`, defined by `n + 1` recursion
which reduces at variable indices), but **fragile for a bounded complex**:
the eventually-constant trivial tail `Fin 0 →₀ ℤ` (zero above degree 2) does
*not* reduce at variable `Nat` indices (`squierX σ (n + 3)` is stuck), so the
`∀ n, X (n+1) ⟶ X n` differential cannot be defined by pattern match across the
tail — the same variable-`Nat` reduction wall work-20 §2(b) documented, but
there circumventable because every degree was distinct.

Rather than fight the bounded-complex plumbing (which would add fragile
`eqToHom`-style `change`/`simp` scaffolding for little mathematical gain), this
log presents the chain-complex condition in its pointwise `LinearMap` form
(`chain_complex_condition`), which *is* the `d_comp_d` content.  The categorical
`ChainComplex` / `homology` packaging is the deferred plumbing —
straightforward once the generation theorem `b₁ = 0` (the actual content of
(7f)) lands, at which point the homology is the interesting object worth the
packaging.  This is an honest scope note, not a `sorry`: the theorem proved is
exactly `∂₁ ∘ ∂₂ = 0`, in the same `LinearMap` form work-15/16 used and
work-18/19 promoted for the free simplex.

None of this touched the Python rewrite-system *logic* — `apoly/` is
line-for-line unchanged (git confirms), and the work-13–20 Lean files are
byte-for-byte unchanged.  The contribution is the new Lean model laid
alongside work-15's `Squier.lean`, and its Python cross-check.

---

## 3. Verified results, theorem by theorem (Lean) + part by part (exp36)

### 3.1 The Lean theorems (`EnvLean/SquierComplex.lean`, builds clean, 0 errors)

```
-- the correct (rewrite-step) 1-skeleton
abbrev S0 (σ)  := Circuit σ →₀ ℤ
abbrev RewriteStep (σ) := {p : Circuit σ × Circuit σ // RewriteC σ p.1 p.2}
abbrev S1 (σ)  := RewriteStep σ →₀ ℤ
def RewriteStep.src / .tgt / step
noncomputable def boundary1 : S1 σ →ₗ[ℤ] S0 σ
theorem boundary1_single (e k) : boundary1 (single e k) = single e.tgt k − single e.src k

-- the genuine 2-cell (joinability diamond)
structure Squier2Cell (σ)  (peak common : Circuit σ; pathA pathB : S1 σ;
                            pathA_boundary, pathB_boundary)
noncomputable def cellBoundary (c) : S1 σ          -- pathA − pathB
theorem cell_boundary_is_cycle (c) : boundary1 (cellBoundary c) = 0
abbrev S2 (σ) := Squier2Cell σ →₀ ℤ
noncomputable def boundary2 : S2 σ →ₗ[ℤ] S1 σ
theorem chain_complex_condition (x : S2 σ) : boundary1 (boundary2 x) = 0   -- ∂₁ ∘ ∂₂ = 0

-- the degree-0 fiber theorem
noncomputable def polyEval (c) : MvPolynomial σ ℤ     -- eval MvPolynomial.X
noncomputable def polyAug : S0 σ →ₗ[ℤ] MvPolynomial σ ℤ
theorem polyAug_comp_boundary1 (x : S1 σ) : polyAug (boundary1 x) = 0     -- vanishes on im ∂₁
theorem range_boundary1_subset_ker_polyAug : range boundary1 ≤ ker polyAug
noncomputable def polyAugH0 : (S0 σ ⧸ range boundary1) →ₗ[ℤ] MvPolynomial σ ℤ  -- the descent
theorem polyAug_factors (x) : polyAug x = polyAugH0 (Submodule.mkQ _ x)

-- the five critical-pair cells (work-14's cpN_joinable, as 2-cells)
noncomputable def cp6_cell / cp7_cell / cp9_cell / cp4_cell / cp1_cell
theorem cpN_cell_is_cycle : boundary1 (cellBoundary (cpN_cell …)) = 0
theorem critical_overlaps_cells_are_cycles   -- the conjunction of all five
```

### 3.2 Part 1 — the degree-`0` fiber theorem (exp36, PASS)

```
  edge soundness (eval(src)=eval(tgt) for every rewrite step): PASS
  fiber theorem (b₀ = #eval-fibers, i.e. H₀ = ℤ[fibers]):      PASS
  multi-fiber check {1·(a+b), (c+d)·e}:  b₀ = 2 = #fibers  (non-trivial H₀)
```

The polynomial evaluation descends to `H₀`: the connected components of the
rewrite graph ARE the `eval`-fibers — `polyAug_comp_boundary1` (soundness) +
confluence, machine-checked in Lean, cross-checked empirically (including the
non-trivial two-fiber case `b₀ = 2`).

### 3.3 Part 2 — `∂₁ ∘ ∂₂ = 0` on the rewrite-step 1-skeleton (exp36, PASS)

```
  2-cells with ∂₁(∂₂ cell) = 0 : 92869/92869   (max |defect coeff| = 0)
  => chain_complex_condition : PASS
```

Every joinability-diamond boundary is a 1-cycle — the empirical mirror of
Lean's `chain_complex_condition`, on the correct 1-skeleton.

### 3.4 Part 3 — `b₁ = 0`, the generation target (exp36, PASS)

```
  14/14 positive-seed complexes have b₁ = 0 (GF2 = GF3): PASS
```

The critical-pair 2-cells generate `ker ∂₁`.  (Proving THIS in Lean — Squier's
finite-derivation-type theorem — is the open content of (7f), for which this
log lays the correct foundation.)

### 3.5 Part 4 — the all-pairs degeneracy contrast (exp36, PASS)

```
  {1·(a+b), (c+d)·e} (multi-fiber):   V=7   b₀(correct)=2   b₀(all-pairs)=1
```

With `C₁ =` all pairs, the 1-skeleton is a complete graph with ONE component:
`H₀ = ℤ`, and the fiber structure is LOST.  The correct `C₁ =` rewrite steps
recovers `H₀ = ℤ[fibers]`.  This is the empirical content of work-21's
correction of work-15's model.

### 3.6 Part 5 — the five critical-pair cells (exp36, PASS)

```
  cp6 1·(b+c):   V=5  E=6  C=2   ∂₁∂₂=0: 2/2   edge-sound: True   b₁=0
  cp7 0·(b+c):   V=8  E=11 C=4   ∂₁∂₂=0: 4/4   edge-sound: True   b₁=0
  cp9 copy²(a+b):V=6  E=7  C=2   ∂₁∂₂=0: 2/2   edge-sound: True   b₁=0
  cp4 copy(a(b+c)):V=8 E=9  C=2   ∂₁∂₂=0: 2/2   edge-sound: True   b₁=0
  cp1 (a+b)(c+d):V=18 E=24 C=7   ∂₁∂₂=0: 7/7   edge-sound: True   b₁=0
  5/5 critical-pair complexes are sound + chain complexes: PASS
```

Each joinability diamond is a 2-cell whose boundary is a 1-cycle, on the
genuine rewrite-step 1-skeleton — the empirical mirror of Lean's
`critical_overlaps_cells_are_cycles`.

`exp36` summary: **all 5 checks pass.**

---

## 4. Headline findings

1. **Work-15's "Squier complex" is not the genuine Squier complex.**  Its
   `C₁ =` all pairs and its formal-walk 2-cells make `H₀ = ℤ` (all circuits
   identified), so the fiber structure — the entire point of the rewrite-system
   homology — is invisible, and the generation theorem `b₁ = 0` would be
   meaningless.  This is the load-bearing finding of the log: the correct
   1-skeleton (rewrite steps) and the genuine 2-cells (joinability diamonds)
   are the prerequisites for (7f) that work-15 did not provide.

2. **The genuine Squier complex is now machine-checked as a chain complex on
   the correct 1-skeleton.**  `chain_complex_condition` proves
   `∂₁ ∘ ∂₂ = 0`; the five critical-pair diamonds (`cp1/4/6/7/9`) instantiate
   the `Squier2Cell` structure with the exact edge-sequences of work-14's
   `cpN_joinable` witnesses; `critical_overlaps_cells_are_cycles` is their
   conjunction.  exp36 cross-checks `∂₁ ∘ ∂₂ = 0` on 92 869 / 92 869 cells.

3. **The degree-`0` fiber theorem is machine-checked.**  `polyAug` descends to
   `H₀ = S₀ / im ∂₁` (`polyAugH0` via `Submodule.liftQ`); this is the
   homological avatar of soundness — `H₀` is the free abelian group on the
   rewrite-graph components, which refine into (and, under confluence, equal)
   the `eval`-fibers.  exp36 verifies `b₀ =` #fibers including the
   non-trivial two-fiber case.

4. **Honest scope: this is the (7f) foundation, not the generation theorem.**
   The degree-`1` generation `b₁ = 0` (Squier's finite-derivation-type theorem)
   remains open — it needs termination + the critical-pair-completeness
   (subcomplex) argument.  This log puts the Squier complex in its correct
   model with the right 1-skeleton, so that `b₁ = 0` is the well-posed next
   statement.  The bounded-complex `ChainComplex` packaging is deferred (the
   variable-`Nat` tail wall, §2); the pointwise `chain_complex_condition` is
   the `d_comp_d` content in its natural home.

5. **The `ReflTransGen`-into-`Type` obstruction is recorded and circumvented.**
   Because `ReflTransGen` lives in `Prop`, its recursor cannot define a
   `Type`-valued edge-chain; the `Squier2Cell` structure carries the
   edge-chains directly as `S1 σ` values with boundary proofs, sidestepping the
   obstruction and making `∂₁ ∘ ∂₂ = 0` a one-line application of the two
   boundary fields.

---

## 5. Reproducibility

```bash
# Environment C — Lean 4 v4.33.0 + Mathlib v4.33.0
cd /home/ogi/github/poly_complex/env-lean
export PATH="$HOME/.elan/bin:$PATH"
lake build EnvLean                                  # ~5 s incremental; 8718 jobs

# Environment A — Python + SymPy + NumPy + SciPy
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
python experiments/exp36_squier_complex_lean.py     # the cross-check (~8 s)

# full regression: all 36 experiments (~280 s total; exp05/22/23/24/25 use Sage)
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36; do
    python experiments/exp${n}_*.py
done
```

All 36 exit 0 with no errors/tracebacks.  A normalized diff of experiments
01–35 against the work-20 baseline — stripping the harness exit-markers and
section banners — is **empty modulo run-to-run timing strings** (the `apoly/`
source is git-unchanged, and the work-13–20 Lean files are byte-for-byte
unchanged, so experiments 01–35 are identical); exp36 is the new cross-check.
Every headline number reproduces: exp12 separation (11 vs 729), exp18
confluence (41/41), exp19 FDT (14/14 + 119/119, `b₁ = 0`), exp20/21
contractibility, exp22 carrier (6/6 balls), exp23 Morse (eq. 37 +
`χ(CatPhi) = Φ`), exp26 Node-variant guard (27/27), exp27 braided refinement
(23/23), exp28–35 the Lean soundness / confluence / Squier / general /
augmented / `Acyclic`-predicate stack (15/15 … 21/21), **exp36 the genuine
Squier chain complex (all 5 checks pass)**.  Environment B (Julia) is
unchanged; Environment C (Lean) gains the one new file and the one new import.

---

## 6. What this opens up (next stages, re-sequenced)

With the circuit rewrite relation an inductive predicate in Lean (work-13), the
soundness / π₀ / π₁ / π₂ halves machine-checked (work-13/14/15/16), the general
simplicial identity `∂² = 0` unified across all dimensions (work-17), the
augmented acyclicity / contracting homotopy machine-checked (work-18), the
augmented `(−1)`-resolution / full reduced homology `H̃_n = 0` for `n ≥ -1`
machine-checked (work-19), the categorical `Acyclic` predicate on the packaged
`ChainComplex` machine-checked (work-20), and **the genuine Squier chain
complex on the correct (rewrite-graph) 1-skeleton machine-checked (this log)**,
the audit's seven recommendations are in this state:

* **(1) carrier** — done (work-7).
* **(2) Node variant-type refactor** — done (work-11).
* **(3) incidence** — done (work-9).
* **(4) broader triangulation enumerator** — done (work-10).
* **(5) Stage V — braided refinement (§17, §25.7, §25.8)** — symmetric half
  done (work-12); the **braid half (Bₖ, `σᵢ² ≠ id`)** remains.
* **(6) carrier Morse + categorification** — done (work-8).
* **(7) Lean formalization of the structural theorems** — **soundness (work-13),
  π₀ (work-14), π₁ chain-complex (work-15), π₂ (work-16), the dimension-unification
  (work-17), the augmented acyclicity (work-18), the augmented
  `(−1)`-resolution (work-19), the categorical `Acyclic` predicate (work-20),
  and now the *genuine* Squier complex with the correct 1-skeleton + the
  degree-`0` fiber theorem (this log) all done**.  The Squier-complex half is
  now on the correct object.  What remains is the **generation** theorem
  `b₁ = 0` (Squier's finite-derivation-type theorem) — the actual content of
  (7f) — for which this log lays the foundation.

Three concrete threads are now unlocked or sharpened by this log:

* **(7f) THE generation theorem `b₁ = 0` — now the well-posed single target.**
  With the correct 1-skeleton and the genuine 2-cells in place, the remaining
  content of (7f) is precisely: *the five critical-pair 2-cells (and their
  context translations) generate `ker ∂₁`*.  This needs (a) the **termination**
  of the oriented rewrite system (the shrink fragment is well-founded by node
  count, work-14; the full lexicographic `µ`-measure is empirically verified in
  exp18, awaiting its Lean formalization — the named separate task of work-14),
  and (b) the **critical-pair-completeness** lemma (every overlap is among the
  enumerated family).  With (a) + (b), the Squier complex is exact at degree 1
  (`ker ∂₁ = im ∂₂`, i.e. `b₁ = 0`), and the homological detector for the
  braided sequel (5b) becomes machine-checkable.  This is the single
  highest-leverage Lean thread.

* **(7f-packaging) the bounded-complex `ChainComplex` packaging.**  Once `b₁ =
  0` lands (so the Squier homology is the interesting object worth packaging),
  package the three-term complex as a `ChainComplex (ModuleCat ℤ) ℕ` with
  `d_comp_d` from `chain_complex_condition`.  The variable-`Nat` tail wall (§2)
  is circumventable via the work-20 `exactAt_iff'` + explicit-index route (with
  σ-bound differential-equation lemmas for the three degrees, mirroring
  work-20's `d10_eq_aug` / `d_succ_succ`), but it is plumbing best deferred
  until the generation theorem makes the homology meaningful.

* **(5b) The genuine braid / Reidemeister layer (Bₖ).**  Unchanged by this log:
  work-12 proved the n-ary-MUL representation expresses only the symmetric
  (Sₖ) quotient.  The now-correctly-modelled Squier complex gives the precise
  homological detector for where the AC quotient would fragment under a genuine
  braid: a non-trivial `σᵢ²` is exactly a 1-cycle not filled by the
  joinability 2-cells (`b₁ > 0`) — *i.e. a failure of the generation theorem
  `b₁ = 0` that (7f) will establish on the commutative system*.  The
  `Squier2Cell` structure and the `∂₁ ∘ ∂₂ = 0` machinery carry over verbatim
  to the braided sequel, where the failure of `b₁ = 0` is the obstruction to
  the universal-confluent baseline and the detector of nontrivial braid
  monodromy.

With the genuine Squier complex machine-checked on the correct 1-skeleton (this
log), the single highest-leverage move made available is **(7f): the generation
theorem `b₁ = 0`** — the termination + critical-pair-completeness argument
that turns the empirically-verified `b₁ = 0` (exp19, exp36) into a
machine-checked `ker ∂₁ = im ∂₂` on the genuine Squier complex.  The correct
model is now in place; the subcomplex argument is the remaining content.
Alternatively, **(5b) the braided layer** remains the natural research
frontier, with the now-correctly-modelled Squier complex as its homological
detector.  Either is the natural content of the next Lean log.
