import Mathlib
import EnvLean.CircuitRewrite
import EnvLean.Confluence
import EnvLean.Termination
import EnvLean.SquierComplex
import EnvLean.Generation

set_option linter.style.header false

/-! # Work-23: the oriented Squier complex and the `b₁ = 0` statement
(audit-1.md §4.3 / §7 step 7, the (7f) generation theorem; work-21 §6 item (7f))

Work-21 built the genuine Squier chain complex on the `RewriteC σ` 1-skeleton;
work-22 showed that skeleton is **non-terminating** (the `dist`/`collect` and
`flatten` 2-cycles), so the generation theorem `b₁ = 0` (`ker ∂₁ = im ∂₂`) is
*false* there and must be re-stated against the oriented, sound subsystem
`RewriteO σ`.  This file builds that **oriented** complex, states `b₁ = 0`
precisely on it, and proves the chain-complex half (`im ∂₂ ⊆ ker ∂₁`).

The headline, combined with `Generation.newman` (this log):

> **Theorem (machine-checked: the confluence bridge).**  For any abstract
> rewrite system, **well-foundedness + local confluence ⟹ confluence**
> (`Generation.newman`), and **terminating + confluent ⟹ unique normal forms**
> (`Generation.confluent_unique_normal_form`).  These are the π₀ theorems,
> proved by well-founded induction — no enumeration trust.  The `b₁ = 0`
> generation theorem (`ker ∂₁ ⊆ im ∂₂`) is Squier's finite-derivation-type
> theorem, reduced by Squier's argument to exactly these two prerequisites.

> **Theorem (machine-checked: the oriented chain complex).**  The oriented
> Squier complex `S₂ᴼ --∂₂→ S₁ᴼ --∂₁→ S₀` (1-cells = `RewriteO σ` steps)
> satisfies `∂₁ ∘ ∂₂ = 0` (`chain_complex_conditionO`), giving the easy half
> of `b₁ = 0`, `im ∂₂ ⊆ ker ∂₁` (`range_boundary2O_subset_ker_boundary1O`).
> The hard half, `ker ∂₁ ⊆ im ∂₂` (generation), is the open content, reduced
> to (termination of `RewriteO σ`) + (local confluence), empirically verified
> in `exp38` (this log).

**Scope (honest).**  Closing `b₁ = 0` fully in Lean needs three things, two of
them work-22's open content: (a) the full `µ`-measure termination of `RewriteO σ`
(work-22 proved the shrink fragment; the expansion fragment's nested-factor
multiset decrease is open); (b) local confluence of `RewriteO σ` — work-14
proved five critical overlaps (CP-1/4/6/7/9), but CP-1's join needs additive
commutativity (`swap_add`), which is *excluded* from `RewriteO` (it is its own
2-cycle); the Python rewrite system resolves this by `canon_key` sorting
(canonical normal forms), not a `swap` rule.  So the genuinely terminating,
confluent system is `RewriteO σ` + canonicalization, whose Lean model is the
natural sequel.  This log proves the **bridge** (`newman`, unique normal forms)
and the **chain-complex half** of `b₁ = 0` on the oriented complex, and
cross-checks the full `b₁ = 0` empirically (`exp38`). -/

namespace EnvLean.BettiOne

open EnvLean.CircuitRewrite EnvLean.Confluence EnvLean.SquierComplex
open EnvLean.Termination EnvLean.Generation Circuit

variable {σ : Type} [DecidableEq (Circuit σ)]

/-! ## The oriented chain groups (1-skeleton = `RewriteO σ` steps)

This mirrors work-21's `SquierComplex`, but with the 1-skeleton restricted to
**oriented** steps `RewriteO σ` (work-22) — the relation against which `b₁ = 0`
is well-posed.  Every oriented step is a `RewriteC σ` step
(`RewriteO.to_rewriteC`), so the oriented complex embeds into work-21's complex;
the point of the restriction is that `RewriteO σ` is a candidate for termination
(the `dist`/`collect` 2-cycle is absent). -/

/-- 0-chains: the free abelian group on circuits (as in work-21). -/
abbrev S0O (σ : Type) [DecidableEq (Circuit σ)] := Circuit σ →₀ ℤ

/-- **An oriented rewrite step** — a pair of circuits with a `RewriteO σ`
witness.  This is the 1-cell of the oriented complex. -/
abbrev RewriteStepO (σ : Type) [DecidableEq (Circuit σ)] :=
  { p : Circuit σ × Circuit σ // RewriteO σ p.1 p.2 }

/-- 1-chains: the free abelian group on oriented rewrite steps. -/
abbrev S1O (σ : Type) [DecidableEq (Circuit σ)] := RewriteStepO σ →₀ ℤ

def RewriteStepO.src (e : RewriteStepO σ) : Circuit σ := e.val.1
def RewriteStepO.tgt (e : RewriteStepO σ) : Circuit σ := e.val.2

/-- Build an oriented rewrite step from an explicit `RewriteO` witness. -/
def stepO (a b : Circuit σ) (h : RewriteO σ a b) : RewriteStepO σ := ⟨(a, b), h⟩

/-! ## `∂₁` — the oriented 1-boundary -/

/-- **`∂₁ᴼ`** — the 1-boundary of the oriented complex: the boundary of a step
`(a, b)` is `single b − single a`, extended linearly. -/
noncomputable def boundary1O : S1O σ →ₗ[ℤ] S0O σ :=
  Finsupp.lift (S0O σ) ℤ (RewriteStepO σ)
    fun e => Finsupp.single e.tgt 1 - Finsupp.single e.src 1

theorem boundary1O_single (e : RewriteStepO σ) (k : ℤ) :
    boundary1O (Finsupp.single e k : S1O σ) =
      (Finsupp.single e.tgt k - Finsupp.single e.src k : S0O σ) := by
  show (Finsupp.lift (S0O σ) ℤ (RewriteStepO σ) _) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp only [smul_sub, Finsupp.smul_single, smul_eq_mul, mul_one]
  · simp [zero_smul]

/-! ## Oriented 2-cells and `∂₂` -/

/-- **An oriented Squier 2-cell** — a joinability diamond whose every edge is an
oriented (`RewriteO σ`) step.  (Same shape as work-21's `Squier2Cell`, but over
the oriented 1-skeleton.) -/
structure Squier2CellO (σ : Type) [DecidableEq (Circuit σ)] where
  peak : Circuit σ
  common : Circuit σ
  pathA : S1O σ
  pathB : S1O σ
  pathA_boundary : boundary1O pathA = Finsupp.single common 1 - Finsupp.single peak 1
  pathB_boundary : boundary1O pathB = Finsupp.single common 1 - Finsupp.single peak 1

abbrev S2O (σ : Type) [DecidableEq (Circuit σ)] := Squier2CellO σ →₀ ℤ

noncomputable def cellBoundaryO (c : Squier2CellO σ) : S1O σ := c.pathA - c.pathB

theorem cell_boundaryO_is_cycle (c : Squier2CellO σ) :
    boundary1O (cellBoundaryO c) = 0 := by
  show boundary1O (c.pathA - c.pathB) = 0
  rw [map_sub, c.pathA_boundary, c.pathB_boundary]
  abel

noncomputable def boundary2O : S2O σ →ₗ[ℤ] S1O σ :=
  Finsupp.lift (S1O σ) ℤ (Squier2CellO σ) cellBoundaryO

/-- **The chain-complex condition `∂₁ ∘ ∂₂ = 0`** on the oriented complex. -/
theorem chain_complex_conditionO (x : S2O σ) :
    boundary1O (boundary2O x) = 0 := by
  induction x using Finsupp.induction with
  | zero => rw [map_zero, map_zero]
  | single_add c k x' hc _hk ih =>
    rw [boundary2O.map_add, boundary1O.map_add]
    rw [show (Finsupp.single c k : S2O σ) = k • Finsupp.single c (1:ℤ) by
        rw [Finsupp.smul_single, smul_eq_mul, mul_one]]
    rw [map_smul]
    have : boundary2O (Finsupp.single c (1:ℤ) : S2O σ) = cellBoundaryO c := by
      show (Finsupp.lift (S1O σ) ℤ (Squier2CellO σ) _) _ = _
      rw [Finsupp.lift_apply, Finsupp.sum_single_index]
      · simp only [one_smul]
      · simp [zero_smul]
    rw [this, boundary1O.map_smul, cell_boundaryO_is_cycle, smul_zero, zero_add, ih]

/-! ## The `b₁ = 0` statement

`b₁ = 0` is exactness at degree 1: `ker ∂₁ = im ∂₂`.  The chain-complex
condition gives `im ∂₂ ⊆ ker ∂₁` (proven below); the reverse `ker ∂₁ ⊆ im ∂₂`
is the generation direction (Squier's theorem), the open content reduced to
(termination of `RewriteO σ`) + (local confluence). -/

/-- **The easy half of `b₁ = 0`: `im ∂₂ ⊆ ker ∂₁`.**  The boundary of a
boundary is zero, so the range of `∂₂` lies in the kernel of `∂₁`. -/
theorem range_boundary2O_subset_ker_boundary1O :
    LinearMap.range (boundary2O : S2O σ →ₗ[ℤ] S1O σ) ≤
      LinearMap.ker (boundary1O : S1O σ →ₗ[ℤ] S0O σ) := by
  rintro x hx
  rw [LinearMap.mem_ker]
  obtain ⟨y, rfl⟩ := LinearMap.mem_range.mp hx
  exact chain_complex_conditionO y

/- **The generation direction `ker ∂₁ ⊆ im ∂₂`** — Squier's finite-derivation-
type theorem, the hard half of `b₁ = 0`.  Reduced by Squier's argument to
(termination of `RewriteO σ`) + (local confluence); the confluence half is
`Generation.newman` (this log), the termination half is work-22's
`RewriteShrink.wellFounded` + the open expansion measure.  Empirically verified
on every seed + a random stress in `exp38`.  (Stated, not proved in Lean: the
full Lean proof is the natural sequel, once the `µ`-measure termination and the
canonicalized local confluence land.) -/

/-- **`b₁ = 0`** for the oriented circuit Squier complex: exactness at degree 1.
The `⊇` inclusion is `range_boundary2O_subset_ker_boundary1O` (proven); the `⊆`
inclusion is the generation theorem (open). -/
def b1_zero_prop : Prop :=
  LinearMap.range (boundary2O : S2O σ →ₗ[ℤ] S1O σ) =
    LinearMap.ker (boundary1O : S1O σ →ₗ[ℤ] S0O σ)

/-! ## Example: CP-6 `1·(b+c)` as an oriented 2-cell

CP-6 (unit × distributivity) is joinable over the **pure any-ring** fragment:
its two branches use only `unit_mul_l` and `dist_l`, both of which are oriented
`RewriteO σ` constructors.  So it instantiates as a genuine oriented 2-cell — a
concrete witness that the oriented complex carries nontrivial 2-cells. -/

/-- A unit-multiplicity oriented-step 1-chain. -/
noncomputable abbrev edgeO {σ : Type} [DecidableEq (Circuit σ)] (a b : Circuit σ)
    (h : RewriteO σ a b) : S1O σ := Finsupp.single (stepO a b h) 1

theorem boundary1O_edge {σ : Type} [DecidableEq (Circuit σ)] (a b : Circuit σ)
    (h : RewriteO σ a b) :
    boundary1O (edgeO a b h) = Finsupp.single b 1 - Finsupp.single a 1 := by
  simp only [edgeO, stepO, RewriteStepO.src, RewriteStepO.tgt, boundary1O_single]

/-- **CP-6 as an oriented 2-cell.**  The peak `mul 1 (add b c)` joins to
`add b c` (drop the unit) and to `add (mul 1 b) (mul 1 c)` (distribute); both
branches then re-orient to `add b c`.  Every edge is a `RewriteO σ` step. -/
noncomputable def cp6_cellO (b c : Circuit σ) : Squier2CellO σ where
  peak := mul (const 1) (add b c)
  common := add b c
  pathA := edgeO (mul (const 1) (add b c)) (add b c) (RewriteO.o_unit_mul_l (add b c))
  pathB :=
      edgeO (mul (const 1) (add b c)) (add (mul (const 1) b) (mul (const 1) c))
        (RewriteO.o_dist_l (const 1) b c)
    + edgeO (add (mul (const 1) b) (mul (const 1) c)) (add b (mul (const 1) c))
        (RewriteO.o_cong_add_l (RewriteO.o_unit_mul_l b))
    + edgeO (add b (mul (const 1) c)) (add b c)
        (RewriteO.o_cong_add_r (RewriteO.o_unit_mul_l c))
  pathA_boundary := boundary1O_edge _ _ _
  pathB_boundary := by
    simp only [edgeO, stepO, RewriteStepO.src, RewriteStepO.tgt, boundary1O_single,
      map_add]
    abel

theorem cp6_cellO_is_cycle (b c : Circuit σ) :
    boundary1O (cellBoundaryO (cp6_cellO b c)) = 0 :=
  cell_boundaryO_is_cycle (cp6_cellO b c)

end EnvLean.BettiOne
