import Mathlib
import EnvLean.CircuitRewrite
import EnvLean.Confluence
import EnvLean.Squier

set_option linter.style.header false

/-! # Work-21: a rewrite-step chain complex with unrestricted cycle fillers
(audit-1.md §4.3 / §7 step 7, the (7f) generation-theorem foundation;
work-20 §6 item (7f))

**Audit-2 correction (work 39).**  The 1-generators below really are rewrite
steps, but `Squier2Cell` does not store ordered paths, occurrence data, or a
chosen critical branching.  Its only requirement on `pathA` and `pathB` is an
equality of cellular boundaries.  Consequently every 1-cycle can be inserted
as `pathA`, with `pathB = 0` and `peak = common`:
`universalCycleFiller` below makes this explicit.  Exactness at degree one for
this oversized `S2` is therefore tautological and is not Squier's FDT theorem.
The work-44 stage is assigned to replace this cell type by occurrence-typed
paths and mechanically selected branchings.

Work-13/14/15/16 built the rewrite-system coherence machinery in Lean:
the inductive rewrite relation `RewriteC σ` and its soundness (work-13), the
joinability of the five hardest critical overlaps (work-14), the "Squier
2-complex" with `∂₁ ∘ ∂₂ = 0` (work-15), and the 3-skeleton (work-16).
Work-17/18/19/20 then built the *homological-complex machinery* — the general
simplicial identity `∂² = 0`, the augmented acyclicity / contracting homotopy,
the augmented `(−1)`-resolution, and the categorical `Acyclic` predicate — on
the **ambient free simplex** `CAll σ` (the contractible space whose vertices
are *all* circuits).

Work-20 §6 proposed transporting that machinery to the actual polygraphic
Squier complex.  This file completed only one part of that proposal: its
1-generators are genuine rewrite steps.  Its 2-generators remain oversized
equal-boundary pairs, so the degree-one exactness below is definitional rather
than a generation theorem.  The retained headline is:

> **Theorem (machine-checked: rewrite-step chain complex; `∂₁ ∘ ∂₂ = 0`).**
> Let the 1-skeleton be the
> rewrite graph itself — `S₁ := {p : Circuit σ × Circuit σ // RewriteC σ p.1
> p.2} →₀ ℤ` (rewrite *steps*, not all pairs) — with `∂₁` sending a step
> `(a, b)` to `single b − single a`.  A formal 2-generator stores two
> 1-chains (`pathA`, `pathB`) whose cellular boundaries both equal
> `single common − single peak`; it does not store their ordering or
> composability.  Then `∂₂(cell) := pathA − pathB` satisfies
>
>     boundary1 (boundary2 cell) = 0     (for every 2-cell, by telescoping),
>
> pointwise.  Moreover `universalCycleFiller` shows that every 1-cycle is the
> boundary of one such generator simply by taking `pathA = z`, `pathB = 0`.

> **Theorem (machine-checked: the degree-`0` fiber theorem).**  The polynomial
> evaluation `polyAug : S₀ σ →ₗ[ℤ] MvPolynomial σ ℤ` (the linear extension of
> `c ↦ eval MvPolynomial.x c`) vanishes on `im ∂₁` — because `∂₁` of every
> rewrite step `(a, b)` is `single b − single a` and `RewriteC.sound` gives
> `polyAug b = polyAug a`.  Hence `polyAug` descends to a well-defined map
>
>     H₀(Squier) = S₀ / im ∂₁  →ₗ[ℤ]  MvPolynomial σ ℤ,
>
> the homological avatar of "every rewrite preserves the polynomial value":
> the connected components of the rewrite graph refine into the `eval`-fibers,
> and `H₀` is the free abelian group on those components.  The map is
> surjective onto the reachable polynomials; injectivity would additionally
> require every evaluation fiber to be rewrite-connected.  Confluence alone
> does not imply that completeness direction.

**What this corrects, and what it does not.**  Work-15's `Squier.lean` took
`C₁ := (Circuit σ × Circuit σ) →₀ ℤ` (the free abelian group on *all* pairs)
and its 2-cells to be *formal* closed walks (only `first = last` was required,
not that each edge is a rewrite step).  With `C₁ =` all pairs, `im ∂₁`
contains `single b − single a` for *every* pair `a, b`, so `H₀ = C₀ / im ∂₁`
collapses to `ℤ` (all circuits identified) — the fiber structure is lost, and
the homology is not the Squier homology of the rewrite system.  This file
corrects the 1-skeleton to the rewrite graph, so `H₀` is the free abelian
group on rewrite-graph components.  It does **not** correct the 2-cell type:
equal-boundary formal chains are broader than occurrence-typed rewrite
homotopies, and their universal filler makes `im ∂₂ = ker ∂₁` tautological.

Thus this log does **not** prove Squier `b₁ = 0` or FDT.  A genuine theorem
requires occurrence-typed composable paths, mechanically complete critical
branchings modulo the chosen equations, and a finite homotopy basis.  All
formal chain identities here are over `ℤ`. -/

namespace EnvLean.SquierComplex

open EnvLean.CircuitRewrite EnvLean.Confluence EnvLean.Squier
open Circuit

variable {σ : Type} [DecidableEq (Circuit σ)]

/-! ## The chain groups: the correct (rewrite-step) 1-skeleton -/

/-- 0-chains: the free abelian group on circuits. -/
abbrev S0 (σ : Type) [DecidableEq (Circuit σ)] := Circuit σ →₀ ℤ

/-- **A rewrite step** — a pair of circuits together with a proof that the
first rewrites to the second.  This is the 1-cell of the Squier complex: the
1-skeleton is the *rewrite graph*, not the complete graph on circuits. -/
abbrev RewriteStep (σ : Type) [DecidableEq (Circuit σ)] :=
  { p : Circuit σ × Circuit σ // RewriteC σ p.1 p.2 }

/-- 1-chains: the free abelian group on rewrite steps. -/
abbrev S1 (σ : Type) [DecidableEq (Circuit σ)] := RewriteStep σ →₀ ℤ

/-- The source / target of a rewrite step. -/
def RewriteStep.src (e : RewriteStep σ) : Circuit σ := e.val.1
def RewriteStep.tgt (e : RewriteStep σ) : Circuit σ := e.val.2

/-- Build a rewrite step from an explicit `RewriteC` witness. -/
def step (a b : Circuit σ) (h : RewriteC σ a b) : RewriteStep σ := ⟨(a, b), h⟩

/-! ## `∂₁` — the 1-boundary -/

/-- **`∂₁` — the 1-boundary.**  The boundary of a rewrite step `(a, b)` is
`single b − single a`; extended linearly. -/
noncomputable def boundary1 : S1 σ →ₗ[ℤ] S0 σ :=
  Finsupp.lift (S0 σ) ℤ (RewriteStep σ)
    fun e => Finsupp.single e.tgt 1 - Finsupp.single e.src 1

/-- `∂₁` of a rewrite step of multiplicity `k` is `single b k − single a k`. -/
theorem boundary1_single (e : RewriteStep σ) (k : ℤ) :
    boundary1 (Finsupp.single e k : S1 σ) =
      (Finsupp.single e.tgt k - Finsupp.single e.src k : S0 σ) := by
  show (Finsupp.lift (S0 σ) ℤ (RewriteStep σ) _) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp only [smul_sub, Finsupp.smul_single, smul_eq_mul, mul_one]
  · simp [zero_smul]

/-! ## 2-generators: equal-boundary chain pairs (not certified paths) -/

/-- **An equal-boundary 2-generator.**  It stores two formal `S1` chains with
the same endpoint boundary.  It does not certify that either chain is an
ordered/composable path or that the pair arose from a critical branching.
The historical `Squier2Cell` name is retained for API compatibility. -/
structure Squier2Cell (σ : Type) [DecidableEq (Circuit σ)] where
  /-- The peak / joinability source. -/
  peak : Circuit σ
  /-- The common reduct both paths reach. -/
  common : Circuit σ
  /-- The first `peak → common` edge-chain. -/
  pathA : S1 σ
  /-- The second `peak → common` edge-chain. -/
  pathB : S1 σ
  /-- `pathA` is a genuine `peak → common` chain: its `∂₁` telescopes to
  `single common − single peak`. -/
  pathA_boundary : boundary1 pathA = Finsupp.single common 1 - Finsupp.single peak 1
  /-- `pathB` is a genuine `peak → common` chain. -/
  pathB_boundary : boundary1 pathB = Finsupp.single common 1 - Finsupp.single peak 1

/-- 2-chains: the free abelian group on Squier 2-cells. -/
abbrev S2 (σ : Type) [DecidableEq (Circuit σ)] := Squier2Cell σ →₀ ℤ

/-- **`∂₂` on a single 2-cell**: `pathA − pathB` (the diamond's boundary
walk, branch B traversed backwards). -/
noncomputable def cellBoundary (c : Squier2Cell σ) : S1 σ := c.pathA - c.pathB

/-- **The chain-complex condition for a single 2-cell.**  The boundary of the
boundary is zero: `∂₁ (∂₂ c) = 0`.  Both `pathA` and `pathB` telescope to
`single common − single peak`, so their difference telescopes to `0`. -/
theorem cell_boundary_is_cycle (c : Squier2Cell σ) :
    boundary1 (cellBoundary c) = 0 := by
  show boundary1 (c.pathA - c.pathB) = 0
  rw [map_sub, c.pathA_boundary, c.pathB_boundary]
  abel

/-! ## `∂₂` — the 2-boundary, and `∂₁ ∘ ∂₂ = 0` -/

/-- **`∂₂` — the 2-boundary**, a ℤ-linear map from 2-chains to 1-chains. -/
noncomputable def boundary2 : S2 σ →ₗ[ℤ] S1 σ :=
  Finsupp.lift (S1 σ) ℤ (Squier2Cell σ) cellBoundary

theorem boundary2_single (c : Squier2Cell σ) :
    boundary2 (Finsupp.single c (1:ℤ) : S2 σ) = cellBoundary c := by
  show (Finsupp.lift (S1 σ) ℤ (Squier2Cell σ) _) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp only [one_smul]
  · simp [zero_smul]

theorem boundary2_single_coeff (c : Squier2Cell σ) (k : ℤ) :
    boundary2 (Finsupp.single c k : S2 σ) = k • cellBoundary c := by
  have hk : (Finsupp.single c k : S2 σ) = k • Finsupp.single c (1:ℤ) := by
    rw [Finsupp.smul_single, smul_eq_mul, mul_one]
  rw [hk, map_smul, boundary2_single]

/-! ## Audit-2 regression: every cycle is a generator boundary -/

/-- The canonical formal filler admitted for an arbitrary 1-cycle. -/
noncomputable def universalCycleFiller (z : S1 σ) (hz : boundary1 z = 0) :
    Squier2Cell σ where
  peak := Circuit.const 0
  common := Circuit.const 0
  pathA := z
  pathB := 0
  pathA_boundary := by rw [hz]; simp
  pathB_boundary := by simp

@[simp] theorem cellBoundary_universalCycleFiller (z : S1 σ)
    (hz : boundary1 z = 0) :
    cellBoundary (universalCycleFiller z hz) = z := by
  simp [cellBoundary, universalCycleFiller]

/-- Every 1-cycle is in `range boundary2` by construction of the generator
type; this is a tautology, not a finite-homotopy-basis theorem. -/
theorem universal_cycle_is_boundary (z : S1 σ) (hz : boundary1 z = 0) :
    ∃ q : S2 σ, boundary2 q = z := by
  refine ⟨Finsupp.single (universalCycleFiller z hz) 1, ?_⟩
  rw [boundary2_single]
  exact cellBoundary_universalCycleFiller z hz

/-- `∂₁ ∘ ∂₂ = 0` on a single 2-cell of multiplicity `k`. -/
theorem boundary1_boundary2_single (c : Squier2Cell σ) (k : ℤ) :
    boundary1 (boundary2 (Finsupp.single c k : S2 σ)) = 0 := by
  rw [boundary2_single_coeff, boundary1.map_smul, cell_boundary_is_cycle, smul_zero]

/-- **The chain-complex condition `∂₁ ∘ ∂₂ = 0`** (pointwise form): for every
2-chain, the boundary of its boundary vanishes.  By ℤ-linearity it suffices to
check each 2-cell generator, where it is `cell_boundary_is_cycle`. -/
theorem chain_complex_condition (x : S2 σ) :
    boundary1 (boundary2 x) = 0 := by
  induction x using Finsupp.induction with
  | zero => rw [map_zero, map_zero]
  | single_add c k x' hc _hk ih =>
    rw [boundary2.map_add, boundary1.map_add, boundary1_boundary2_single,
        zero_add, ih]

/-! ## The `d_comp_d` content

The substantive chain-complex condition is `chain_complex_condition` above
(`∂₁ ∘ ∂₂ = 0` on all 2-chains) — the rewrite-step analogue of work-15's
`Squier.chain_complex_condition`, now on the corrected 1-skeleton.  This is
the `d_comp_d` field of the Mathlib `ChainComplex`

    S₂ --∂₂→ S₁ --∂₁→ S₀   (zero above degree 2)

in its pointwise `LinearMap` form.  (Packaging the *bounded* three-term
complex as a `ChainComplex.of (ModuleCat ℤ) ℕ` runs into the same
variable-`Nat` reduction wall work-20 §2(b) documented for the *infinite*
free-simplex complex — but there it was circumventable because every degree is
a distinct `CS n σ`; here the eventually-constant trivial tail `Fin 0 →₀ ℤ`
does not reduce at variable indices, so the bounded packaging is fragile for
little gain.  The pointwise `chain_complex_condition` is the natural home for
the bounded Squier complex; the categorical `ChainComplex` / `homology`
packaging is the deferred plumbing, straightforward once the generation
theorem `b₁ = 0` (the actual content of (7f)) lands.) -/

/-! ## The degree-`0` fiber theorem

The polynomial evaluation descends to `H₀(Squier) = S₀ / im ∂₁`.  This is the
homological avatar of "every rewrite preserves the polynomial value"
(`RewriteC.sound`): the connected components of the rewrite graph refine into
the `eval`-fibers, and `H₀` is the free abelian group on those components. -/

/-- The universal polynomial carried by a circuit: `eval` with the variables
mapped to `MvPolynomial.x`. -/
noncomputable def polyEval (c : Circuit σ) : MvPolynomial σ ℤ :=
  eval (fun x => MvPolynomial.X x) c

/-- **The augmentation / fiber map.**  The ℤ-linear extension of `polyEval`
to all 0-chains. -/
noncomputable def polyAug : S0 σ →ₗ[ℤ] MvPolynomial σ ℤ :=
  Finsupp.lift (MvPolynomial σ ℤ) ℤ (Circuit σ) polyEval

theorem polyAug_single (c : Circuit σ) (k : ℤ) :
    polyAug (Finsupp.single c k : S0 σ) = k • polyEval c := by
  show Finsupp.lift (MvPolynomial σ ℤ) ℤ (Circuit σ) polyEval (Finsupp.single c k) = _
  rw [Finsupp.lift_apply]
  exact Finsupp.sum_single_index (by simp [zero_smul])

/-- **The two endpoints of a rewrite step have the same polynomial.**  This is
`RewriteC.sound` specialized to the universal polynomial ring. -/
theorem polyEval_rewriteC {a b : Circuit σ} (h : RewriteC σ a b) :
    polyEval a = polyEval b :=
  RewriteC.sound (fun x => MvPolynomial.X x) h

/-- **`polyAug` vanishes on `∂₁` of every rewrite step.**  `polyEval` agrees on
the two endpoints of any rewrite (by `RewriteC.sound`), so `polyAug` of the
step's boundary `single b − single a` is zero. -/
theorem polyAug_boundary1_single (e : RewriteStep σ) (k : ℤ) :
    polyAug (boundary1 (Finsupp.single e k : S1 σ)) = 0 := by
  rw [boundary1_single, map_sub, polyAug_single, polyAug_single]
  simp only [RewriteStep.src, RewriteStep.tgt]
  rw [polyEval_rewriteC e.prop]
  abel

/-- **`polyAug` vanishes on `im ∂₁`.**  The augmentation is constant on
rewrite-equivalence classes, so it descends to `H₀`. -/
theorem polyAug_comp_boundary1 (x : S1 σ) : polyAug (boundary1 x) = 0 := by
  induction x using Finsupp.induction with
  | zero => rw [map_zero, map_zero]
  | single_add e k x' he _hk ih =>
    rw [boundary1.map_add, map_add, polyAug_boundary1_single, zero_add, ih]

/-- The range of `∂₁` is contained in the kernel of `polyAug`. -/
theorem range_boundary1_subset_ker_polyAug :
    LinearMap.range (boundary1 : S1 σ →ₗ[ℤ] S0 σ) ≤ LinearMap.ker polyAug := by
  intro x hx
  rw [LinearMap.mem_ker]
  obtain ⟨y, rfl⟩ := LinearMap.mem_range.mp hx
  exact polyAug_comp_boundary1 y

/-- **The induced map `H₀(Squier) = S₀ / im ∂₁ →ₗ MvPolynomial σ ℤ`.**  Because
`polyAug` vanishes on `im ∂₁`, it descends to the quotient. -/
noncomputable def polyAugH0 :
    S0 σ ⧸ LinearMap.range (boundary1 : S1 σ →ₗ[ℤ] S0 σ) →ₗ[ℤ] MvPolynomial σ ℤ :=
  (LinearMap.range (boundary1 : S1 σ →ₗ[ℤ] S0 σ)).liftQ polyAug
    range_boundary1_subset_ker_polyAug

/-- `polyAug` factors through `H₀` via `polyAugH0` applied to the quotient. -/
theorem polyAug_factors (x : S0 σ) :
    polyAug x = polyAugH0 (Submodule.mkQ _ x) := by
  have key := Submodule.liftQ_mkQ (LinearMap.range (boundary1 : S1 σ →ₗ[ℤ] S0 σ))
    polyAug range_boundary1_subset_ker_polyAug
  exact (LinearMap.congr_fun key x).symm

end EnvLean.SquierComplex

/-! ## Appendix: the five critical-pair 2-cells

Each `cpN_joinable` witness of work-14 (`Confluence.lean`) gives a joinability
diamond, instantiated here as a `Squier2Cell σ`.  Each cell's two `peak → common`
edge-chains (`pathA`, `pathB`) are built from the **same** rewrite-step
sequences as work-14's `cpN_branchA` / `cpN_branchB` `ReflTransGen` witnesses
— every edge is a genuine `RewriteC σ` step (the defining feature of the
genuine Squier 1-skeleton).  The `pathA_boundary` / `pathB_boundary` fields are
the telescoping identities (each chain's `∂₁` is `single common − single peak`),
proved uniformly by `boundary1_edge` + `abel`. -/

/-! These five inhabitants do carry composable rewrite paths.  Their existence
does not restrict the ambient `Squier2Cell` type, which also admits every
formal universal cycle filler above. -/

namespace EnvLean.SquierComplex.CriticalCells

open EnvLean.CircuitRewrite EnvLean.Confluence EnvLean.SquierComplex Circuit

variable {σ : Type} [DecidableEq (Circuit σ)]

/-- A unit-multiplicity rewrite-step 1-chain. -/
noncomputable abbrev edge {σ : Type} [DecidableEq (Circuit σ)] (a b : Circuit σ)
    (h : RewriteC σ a b) : S1 σ := Finsupp.single (step a b h) 1

/-- `∂₁` of a single edge is `single b − single a` (the telescoping atom). -/
theorem boundary1_edge {σ : Type} [DecidableEq (Circuit σ)] (a b : Circuit σ)
    (h : RewriteC σ a b) :
    boundary1 (edge a b h) = Finsupp.single b 1 - Finsupp.single a 1 := by
  simp only [edge, step, RewriteStep.src, RewriteStep.tgt, boundary1_single]

/-- Uniform tactic for the telescoping `pathN_boundary` fields. -/
private theorem tel {σ : Type} [DecidableEq (Circuit σ)] {p c : Circuit σ}
    (path : S1 σ) (h : boundary1 path = Finsupp.single c 1 - Finsupp.single p 1) :
    boundary1 path = Finsupp.single c 1 - Finsupp.single p 1 := h

/-! ### CP-6 `1·(b+c)` — unit × distributivity -/

noncomputable def cp6_cell (b c : Circuit σ) : Squier2Cell σ where
  peak := mul (const 1) (add b c)
  common := add b c
  pathA := edge (mul (const 1) (add b c)) (add b c)
      (RewriteC.of_nc (Rewrite.unit_mul_l (add b c)))
  pathB :=
      edge (mul (const 1) (add b c)) (add (mul (const 1) b) (mul (const 1) c))
        (RewriteC.of_nc (Rewrite.dist_l (const 1) b c))
    + edge (add (mul (const 1) b) (mul (const 1) c)) (add b (mul (const 1) c))
        (RewriteC.congC_add_l (RewriteC.of_nc (Rewrite.unit_mul_l b)))
    + edge (add b (mul (const 1) c)) (add b c)
        (RewriteC.congC_add_r (RewriteC.of_nc (Rewrite.unit_mul_l c)))
  pathA_boundary := boundary1_edge _ _ _
  pathB_boundary := by
    simp only [edge, step, RewriteStep.src, RewriteStep.tgt, boundary1_single,
      map_add]
    abel

theorem cp6_cell_is_cycle (b c : Circuit σ) :
    boundary1 (cellBoundary (cp6_cell b c)) = 0 :=
  cell_boundary_is_cycle (cp6_cell b c)

/-! ### CP-7 `0·(b+c)` — annihilation × distributivity -/

noncomputable def cp7_cell (b c : Circuit σ) : Squier2Cell σ where
  peak := mul (const 0) (add b c)
  common := const 0
  pathA := edge (mul (const 0) (add b c)) (const 0)
      (RewriteC.of_nc (Rewrite.annihil_l (add b c)))
  pathB :=
      edge (mul (const 0) (add b c)) (add (mul (const 0) b) (mul (const 0) c))
        (RewriteC.of_nc (Rewrite.dist_l (const 0) b c))
    + edge (add (mul (const 0) b) (mul (const 0) c)) (add (const 0) (mul (const 0) c))
        (RewriteC.congC_add_l (RewriteC.of_nc (Rewrite.annihil_l b)))
    + edge (add (const 0) (mul (const 0) c)) (add (const 0) (const 0))
        (RewriteC.congC_add_r (RewriteC.of_nc (Rewrite.annihil_l c)))
    + edge (add (const 0) (const 0)) (const 0)
        (RewriteC.of_nc (Rewrite.unit_add_l (const 0)))
  pathA_boundary := boundary1_edge _ _ _
  pathB_boundary := by
    simp only [edge, step, RewriteStep.src, RewriteStep.tgt, boundary1_single,
      map_add]
    abel

theorem cp7_cell_is_cycle (b c : Circuit σ) :
    boundary1 (cellBoundary (cp7_cell b c)) = 0 :=
  cell_boundary_is_cycle (cp7_cell b c)

/-! ### CP-9 `copy(copy(a+b))` — Frobenius coassociativity × additive copy -/

noncomputable def cp9_cell (a b : Circuit σ) : Squier2Cell σ where
  peak := copy (copy (add a b))
  common := add (copy a) (copy b)
  pathA :=
      edge (copy (copy (add a b))) (copy (add a b))
        (RewriteC.of_nc (Rewrite.fuse (add a b)))
    + edge (copy (add a b)) (add (copy a) (copy b))
        (RewriteC.of_nc (Rewrite.copy_add a b))
  pathB :=
      edge (copy (copy (add a b))) (copy (add (copy a) (copy b)))
        (RewriteC.congC_copy (RewriteC.of_nc (Rewrite.copy_add a b)))
    + edge (copy (add (copy a) (copy b))) (add (copy (copy a)) (copy (copy b)))
        (RewriteC.of_nc (Rewrite.copy_add (copy a) (copy b)))
    + edge (add (copy (copy a)) (copy (copy b))) (add (copy a) (copy (copy b)))
        (RewriteC.congC_add_l (RewriteC.of_nc (Rewrite.fuse a)))
    + edge (add (copy a) (copy (copy b))) (add (copy a) (copy b))
        (RewriteC.congC_add_r (RewriteC.of_nc (Rewrite.fuse b)))
  pathA_boundary := by
    simp only [edge, step, RewriteStep.src, RewriteStep.tgt, boundary1_single,
      map_add]
    abel
  pathB_boundary := by
    simp only [edge, step, RewriteStep.src, RewriteStep.tgt, boundary1_single,
      map_add]
    abel

theorem cp9_cell_is_cycle (a b : Circuit σ) :
    boundary1 (cellBoundary (cp9_cell a b)) = 0 :=
  cell_boundary_is_cycle (cp9_cell a b)

/-! ### CP-4 `copy(a·(b+c))` — Frobenius copy × distributivity -/

noncomputable def cp4_cell (a b c : Circuit σ) : Squier2Cell σ where
  peak := copy (mul a (add b c))
  common := add (mul (copy a) (copy b)) (mul (copy a) (copy c))
  pathA :=
      edge (copy (mul a (add b c))) (mul (copy a) (copy (add b c)))
        (RewriteC.of_nc (Rewrite.copy_mul a (add b c)))
    + edge (mul (copy a) (copy (add b c))) (mul (copy a) (add (copy b) (copy c)))
        (RewriteC.congC_mul_r (RewriteC.of_nc (Rewrite.copy_add b c)))
    + edge (mul (copy a) (add (copy b) (copy c)))
        (add (mul (copy a) (copy b)) (mul (copy a) (copy c)))
        (RewriteC.of_nc (Rewrite.dist_l (copy a) (copy b) (copy c)))
  pathB :=
      edge (copy (mul a (add b c))) (copy (add (mul a b) (mul a c)))
        (RewriteC.congC_copy (RewriteC.of_nc (Rewrite.dist_l a b c)))
    + edge (copy (add (mul a b) (mul a c)))
        (add (copy (mul a b)) (copy (mul a c)))
        (RewriteC.of_nc (Rewrite.copy_add (mul a b) (mul a c)))
    + edge (add (copy (mul a b)) (copy (mul a c)))
        (add (mul (copy a) (copy b)) (copy (mul a c)))
        (RewriteC.congC_add_l (RewriteC.of_nc (Rewrite.copy_mul a b)))
    + edge (add (mul (copy a) (copy b)) (copy (mul a c)))
        (add (mul (copy a) (copy b)) (mul (copy a) (copy c)))
        (RewriteC.congC_add_r (RewriteC.of_nc (Rewrite.copy_mul a c)))
  pathA_boundary := by
    simp only [edge, step, RewriteStep.src, RewriteStep.tgt, boundary1_single,
      map_add]
    abel
  pathB_boundary := by
    simp only [edge, step, RewriteStep.src, RewriteStep.tgt, boundary1_single,
      map_add]
    abel

theorem cp4_cell_is_cycle (a b c : Circuit σ) :
    boundary1 (cellBoundary (cp4_cell a b c)) = 0 :=
  cell_boundary_is_cycle (cp4_cell a b c)

/-! ### CP-1 `(a+b)(c+d)` — distributivity × distributivity (the canonical
overlap; the join needs `swap_add`, which is any-ring sound).  The deepest of
the five: the two distributivity branches produce genuinely different binary
trees that only additive AC reconciles (work-14 `cp1_joinable`).  The paths
mirror work-14's `cp1_branchA` / `cp1_branchB` exactly, including the
three-step `rt_reorder23` AC-shuffle (the only use of commutativity), expanded
into its three `RewriteC` edges. -/

noncomputable def cp1_cell (a b c d : Circuit σ) : Squier2Cell σ where
  peak := mul (add a b) (add c d)
  common := add (mul a c) (add (mul a d) (add (mul b c) (mul b d)))
  pathA :=
      -- branch A: distribute over the right sum (dist_r), then over each factor.
      edge (mul (add a b) (add c d))
        (add (mul a (add c d)) (mul b (add c d)))
        (RewriteC.of_nc (Rewrite.dist_r a b (add c d)))
    + edge (add (mul a (add c d)) (mul b (add c d)))
        (add (add (mul a c) (mul a d)) (mul b (add c d)))
        (RewriteC.congC_add_l (RewriteC.of_nc (Rewrite.dist_l a c d)))
    + edge (add (add (mul a c) (mul a d)) (mul b (add c d)))
        (add (add (mul a c) (mul a d)) (add (mul b c) (mul b d)))
        (RewriteC.congC_add_r (RewriteC.of_nc (Rewrite.dist_l b c d)))
    + edge (add (add (mul a c) (mul a d)) (add (mul b c) (mul b d)))
        (add (mul a c) (add (mul a d) (add (mul b c) (mul b d))))
        (RewriteC.of_nc (Rewrite.flatten_add_l (mul a c) (mul a d)
          (add (mul b c) (mul b d))))
  pathB :=
      -- branch B: distribute over the left sum (dist_l), then over each factor,
      -- then the three-step AC-shuffle of the inner sum (bc, ad, bd).
      edge (mul (add a b) (add c d))
        (add (mul (add a b) c) (mul (add a b) d))
        (RewriteC.of_nc (Rewrite.dist_l (add a b) c d))
    + edge (add (mul (add a b) c) (mul (add a b) d))
        (add (add (mul a c) (mul b c)) (mul (add a b) d))
        (RewriteC.congC_add_l (RewriteC.of_nc (Rewrite.dist_r a b c)))
    + edge (add (add (mul a c) (mul b c)) (mul (add a b) d))
        (add (add (mul a c) (mul b c)) (add (mul a d) (mul b d)))
        (RewriteC.congC_add_r (RewriteC.of_nc (Rewrite.dist_r a b d)))
    + edge (add (add (mul a c) (mul b c)) (add (mul a d) (mul b d)))
        (add (mul a c) (add (mul b c) (add (mul a d) (mul b d))))
        (RewriteC.of_nc (Rewrite.flatten_add_l (mul a c) (mul b c)
          (add (mul a d) (mul b d))))
    + edge (add (mul a c) (add (mul b c) (add (mul a d) (mul b d))))
        (add (mul a c) (add (add (mul b c) (mul a d)) (mul b d)))
        (RewriteC.congC_add_r (RewriteC.of_nc
          (Rewrite.flatten_add_r (mul b c) (mul a d) (mul b d))))
    + edge (add (mul a c) (add (add (mul b c) (mul a d)) (mul b d)))
        (add (mul a c) (add (add (mul a d) (mul b c)) (mul b d)))
        (RewriteC.congC_add_r (RewriteC.congC_add_l
          (RewriteC.swap_add (mul b c) (mul a d))))
    + edge (add (mul a c) (add (add (mul a d) (mul b c)) (mul b d)))
        (add (mul a c) (add (mul a d) (add (mul b c) (mul b d))))
        (RewriteC.congC_add_r (RewriteC.of_nc (Rewrite.flatten_add_l
          (mul a d) (mul b c) (mul b d))))
  pathA_boundary := by
    simp only [edge, step, RewriteStep.src, RewriteStep.tgt, boundary1_single,
      map_add]
    abel
  pathB_boundary := by
    simp only [edge, step, RewriteStep.src, RewriteStep.tgt, boundary1_single,
      map_add]
    abel

theorem cp1_cell_is_cycle (a b c d : Circuit σ) :
    boundary1 (cellBoundary (cp1_cell a b c d)) = 0 :=
  cell_boundary_is_cycle (cp1_cell a b c d)

/-! ### The machine-checked content, recast homologically

The five `cpN_cell_is_cycle` theorems are the homological shadow of work-14's
five `cpN_joinable` theorems, now on the genuine rewrite-step 1-skeleton: each
joinability diamond is a 2-cell whose boundary is a 1-cycle, and every edge of
every diamond is a `RewriteC σ` step (not a formal pair).  Together with
`chain_complex_condition`, this says that the five displayed diamonds have
cycle boundaries inside the rewrite-step chain complex.  It is not a
critical-branching completeness or FDT statement. -/

theorem critical_overlaps_cells_are_cycles :
    (∀ b c : Circuit σ, boundary1 (cellBoundary (cp6_cell b c)) = 0)
    ∧ (∀ b c : Circuit σ, boundary1 (cellBoundary (cp7_cell b c)) = 0)
    ∧ (∀ a b : Circuit σ, boundary1 (cellBoundary (cp9_cell a b)) = 0)
    ∧ (∀ a b c : Circuit σ, boundary1 (cellBoundary (cp4_cell a b c)) = 0)
    ∧ (∀ a b c d : Circuit σ, boundary1 (cellBoundary (cp1_cell a b c d)) = 0) :=
  ⟨cp6_cell_is_cycle, cp7_cell_is_cycle, cp9_cell_is_cycle, cp4_cell_is_cycle,
   cp1_cell_is_cycle⟩

end EnvLean.SquierComplex.CriticalCells
