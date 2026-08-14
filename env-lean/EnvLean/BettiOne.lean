import Mathlib
import EnvLean.CircuitRewrite
import EnvLean.Confluence
import EnvLean.Termination
import EnvLean.SquierComplex
import EnvLean.Generation

set_option linter.style.header false

/-! # Work-23: the oriented rewrite-step complex and its oversized `S2`
(audit-1.md §4.3 / §7 step 7, the (7f) generation theorem; work-21 §6 item (7f))

**Audit-2 correction (work 39).**  `Squier2CellO` repeats work 21's decisive
typing defect: `pathA` and `pathB` are arbitrary formal 1-chains constrained
only by their total boundary.  They need not be composable paths or selected
critical cells.  Thus every cycle has the formal filler
`universalCycleFillerO`, and exactness at degree one is true by construction,
independently of termination or confluence.  It must not be interpreted as
FDT.  The valid content retained here is the abstract Newman lemma and the
rewrite-step boundary algebra.

Work-21 corrected the 1-skeleton to genuine `RewriteC σ` steps, but its
ambient 2-generator remained oversized.  Work-22 separately proved that the
rewrite relation is non-terminating because of literal inverse-rule cycles.
Restricting the 1-skeleton to `RewriteO σ` is useful for studying an oriented
relation, but the `Squier2CellO` type below still admits arbitrary formal cycle
fillers.  Accordingly its exactness cannot state whether an occurrence-typed
polygraphic complex has `b₁ = 0`.

The headline, combined with `Generation.newman` (this log):

> **Theorem (machine-checked: the confluence bridge).**  For any abstract
> rewrite system, **well-foundedness + local confluence ⟹ confluence**
> (`Generation.newman`), and **terminating + confluent ⟹ unique normal forms**
> (`Generation.confluent_unique_normal_form`).  These are the π₀ theorems,
> proved by well-founded induction — no enumeration trust.  Applying these
> abstract implications to the circuit relation still requires separately
> proved global hypotheses and does not by itself construct a homotopy basis.

> **Theorem (machine-checked: the oriented rewrite-step chain complex).**  The
> formal complex `S₂ᴼ --∂₂→ S₁ᴼ --∂₁→ S₀` (1-cells = `RewriteO σ` steps)
> satisfies `∂₁ ∘ ∂₂ = 0` (`chain_complex_conditionO`), giving the easy half
> `im ∂₂ ⊆ ker ∂₁` (`range_boundary2O_subset_ker_boundary1O`).
> Conversely, `universalCycleFillerO` gives `ker ∂₁ ⊆ im ∂₂` immediately
> from the permissive generator type.  That equality is
> `b1_zero_tautological`, not a generation or FDT theorem.

**Scope.**  The full `µ`-measure termination of `RewriteO σ`, mechanical
critical-branching completeness modulo AC, and occurrence-typed homotopy cells
remain separate obligations.  This file proves the abstract Newman bridge,
rewrite-step boundary identities, and tautological exactness of its declared
oversized 2-generator type.  Exp38 is finite evidence only. -/

namespace EnvLean.BettiOne

open EnvLean.CircuitRewrite EnvLean.Confluence EnvLean.SquierComplex
open EnvLean.Termination EnvLean.Generation Circuit

variable {σ : Type} [DecidableEq (Circuit σ)]

/-! ## The oriented chain groups (1-skeleton = `RewriteO σ` steps)

This mirrors work-21's `SquierComplex`, but with the 1-skeleton restricted to
**oriented** steps `RewriteO σ` (work-22).  Every oriented step is a `RewriteC σ` step
(`RewriteO.to_rewriteC`), so the oriented complex embeds into work-21's complex;
the point of the restriction is that `RewriteO σ` is a candidate for termination
(the `dist`/`collect` 2-cycle is absent).  It does not repair the 2-generator
typing defect. -/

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

/-! ## Oriented equal-boundary 2-generators and `∂₂` -/

/-- An equal-boundary pair of oriented 1-chains.  Despite the historical
name, the fields do not certify path order, composability, or critical origin. -/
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

theorem boundary2O_single (c : Squier2CellO σ) :
    boundary2O (Finsupp.single c (1 : ℤ) : S2O σ) = cellBoundaryO c := by
  show (Finsupp.lift (S1O σ) ℤ (Squier2CellO σ) _) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp only [one_smul]
  · simp [zero_smul]

/-- The formal filler admitted for any cycle by the oversized generator type. -/
noncomputable def universalCycleFillerO (z : S1O σ) (hz : boundary1O z = 0) :
    Squier2CellO σ where
  peak := Circuit.const 0
  common := Circuit.const 0
  pathA := z
  pathB := 0
  pathA_boundary := by rw [hz]; simp
  pathB_boundary := by simp

@[simp] theorem cellBoundaryO_universalCycleFillerO (z : S1O σ)
    (hz : boundary1O z = 0) :
    cellBoundaryO (universalCycleFillerO z hz) = z := by
  simp [cellBoundaryO, universalCycleFillerO]

/-- Every oriented 1-cycle is a boundary solely because every such cycle is
accepted as a 2-generator. -/
theorem universal_cycle_is_boundaryO (z : S1O σ) (hz : boundary1O z = 0) :
    ∃ q : S2O σ, boundary2O q = z := by
  refine ⟨Finsupp.single (universalCycleFillerO z hz) 1, ?_⟩
  rw [boundary2O_single]
  exact cellBoundaryO_universalCycleFillerO z hz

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

/-! ## Exactness of the oversized complex

For this declared `S2O`, exactness is tautological: one inclusion is the chain
condition and the other is `universal_cycle_is_boundaryO`.  This is not
Squier's finite-derivation-type theorem. -/

/-- **The easy half of `b₁ = 0`: `im ∂₂ ⊆ ker ∂₁`.**  The boundary of a
boundary is zero, so the range of `∂₂` lies in the kernel of `∂₁`. -/
theorem range_boundary2O_subset_ker_boundary1O :
    LinearMap.range (boundary2O : S2O σ →ₗ[ℤ] S1O σ) ≤
      LinearMap.ker (boundary1O : S1O σ →ₗ[ℤ] S0O σ) := by
  rintro x hx
  rw [LinearMap.mem_ker]
  obtain ⟨y, rfl⟩ := LinearMap.mem_range.mp hx
  exact chain_complex_conditionO y

/-- Exactness for the declared equal-boundary generator space.  The name is
retained, but its truth is formal cycle filling and has no FDT meaning. -/
def b1_zero_prop : Prop :=
  LinearMap.range (boundary2O : S2O σ →ₗ[ℤ] S1O σ) =
    LinearMap.ker (boundary1O : S1O σ →ₗ[ℤ] S0O σ)

/-- The tautological exactness theorem for the oversized `S2O`. -/
theorem b1_zero_tautological : b1_zero_prop (σ := σ) := by
  apply le_antisymm
  · exact range_boundary2O_subset_ker_boundary1O
  · intro z hz
    rw [LinearMap.mem_ker] at hz
    obtain ⟨q, hq⟩ := universal_cycle_is_boundaryO z hz
    exact LinearMap.mem_range.mpr ⟨q, hq⟩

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
