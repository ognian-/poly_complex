import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# A direct finite-dimensional two-term mapping cone

The categorical mapping-cone API in Mathlib is intentionally very general.
For finite graph comparisons we first isolate the concrete linear-algebra
kernel.  This file uses the homological convention

* `Cone₂ = C₁`,
* `Cone₁ = D₁ × C₀`,
* `Cone₀ = D₀`,

with differentials `x ↦ (f₁ x, -dC x)` and
`(y,x) ↦ dD y + f₀ x`.
-/

namespace EnvLean.TwoTermMappingCone

universe uK uC1 uC0 uD1 uD0

variable {K : Type uK} [Field K]
variable {C₁ : Type uC1} {C₀ : Type uC0}
variable {D₁ : Type uD1} {D₀ : Type uD0}
variable [AddCommGroup C₁] [Module K C₁]
variable [AddCommGroup C₀] [Module K C₀]
variable [AddCommGroup D₁] [Module K D₁]
variable [AddCommGroup D₀] [Module K D₀]

/-- A chain map between two complexes concentrated in degrees one and zero. -/
structure TwoTermMap (dC : C₁ →ₗ[K] C₀) (dD : D₁ →ₗ[K] D₀) where
  f₁ : C₁ →ₗ[K] D₁
  f₀ : C₀ →ₗ[K] D₀
  commutes : dD.comp f₁ = f₀.comp dC

variable {dC : C₁ →ₗ[K] C₀} {dD : D₁ →ₗ[K] D₀}

/-- Degree-two cone differential. -/
def coneD₂ (comparison : TwoTermMap dC dD) : C₁ →ₗ[K] D₁ × C₀ where
  toFun chain := (comparison.f₁ chain, -dC chain)
  map_add' left right := by simp [add_comm]
  map_smul' scalar chain := by simp

/-- Degree-one cone differential. -/
def coneD₁ (comparison : TwoTermMap dC dD) : D₁ × C₀ →ₗ[K] D₀ where
  toFun chain := dD chain.1 + comparison.f₀ chain.2
  map_add' left right := by simp [add_assoc, add_left_comm, add_comm]
  map_smul' scalar chain := by simp [smul_add]

@[simp] theorem coneD₂_apply (comparison : TwoTermMap dC dD) (chain : C₁) :
    coneD₂ comparison chain = (comparison.f₁ chain, -dC chain) := rfl

@[simp] theorem coneD₁_apply (comparison : TwoTermMap dC dD)
    (chain : D₁ × C₀) :
    coneD₁ comparison chain = dD chain.1 + comparison.f₀ chain.2 := rfl

/-- The cone differentials compose to zero. -/
theorem cone_boundary_boundary (comparison : TwoTermMap dC dD) (chain : C₁) :
    coneD₁ comparison (coneD₂ comparison chain) = 0 := by
  have square := LinearMap.congr_fun comparison.commutes chain
  simp only [LinearMap.comp_apply] at square
  simp [coneD₁_apply, coneD₂_apply, square]

/-- Cone two-cycles. -/
noncomputable abbrev ConeH₂ (comparison : TwoTermMap dC dD) :
    Submodule K C₁ := LinearMap.ker (coneD₂ comparison)

/-- Cone one-cycles. -/
noncomputable abbrev ConeZ₁ (comparison : TwoTermMap dC dD) :
    Submodule K (D₁ × C₀) := LinearMap.ker (coneD₁ comparison)

/-- The degree-two differential, with codomain restricted to one-cycles. -/
noncomputable def coneD₂ToCycles (comparison : TwoTermMap dC dD) :
    C₁ →ₗ[K] ConeZ₁ comparison :=
  (coneD₂ comparison).codRestrict (ConeZ₁ comparison) fun chain =>
    LinearMap.mem_ker.mpr (cone_boundary_boundary comparison chain)

/-- Cone one-boundaries as a subspace of cone one-cycles. -/
noncomputable abbrev ConeB₁ (comparison : TwoTermMap dC dD) :
    Submodule K (ConeZ₁ comparison) :=
  LinearMap.range (coneD₂ToCycles comparison)

/-- Degree-one cone homology. -/
noncomputable abbrev ConeH₁ (comparison : TwoTermMap dC dD) :=
  ConeZ₁ comparison ⧸ ConeB₁ comparison

/-- Degree-zero cone homology. -/
noncomputable abbrev ConeH₀ (comparison : TwoTermMap dC dD) :=
  D₀ ⧸ LinearMap.range (coneD₁ comparison)

/-- The map induced on graph-like degree-one homology, which is simply the
restriction of `f₁` to cycle spaces. -/
noncomputable def inducedH₁ (comparison : TwoTermMap dC dD) :
    LinearMap.ker dC →ₗ[K] LinearMap.ker dD where
  toFun cycle := ⟨comparison.f₁ cycle.1, by
    rw [LinearMap.mem_ker]
    have square := LinearMap.congr_fun comparison.commutes cycle.1
    simp only [LinearMap.comp_apply] at square
    rw [square, cycle.property, map_zero]⟩
  map_add' left right := by ext; simp
  map_smul' scalar cycle := by ext; simp

/-- Cone `H₂` is canonically the kernel of the induced map on `H₁`. -/
noncomputable def coneH₂EquivKerInducedH₁
    (comparison : TwoTermMap dC dD) :
    ConeH₂ comparison ≃ₗ[K] LinearMap.ker (inducedH₁ comparison) where
  toFun cycle := by
    have targetZero : comparison.f₁ cycle.1 = 0 := by
      have equality := congrArg Prod.fst cycle.property
      change comparison.f₁ cycle.1 = 0 at equality
      exact equality
    have sourceClosed : dC cycle.1 = 0 := by
      have equality := congrArg Prod.snd cycle.property
      change -dC cycle.1 = 0 at equality
      exact neg_eq_zero.mp equality
    exact ⟨⟨cycle.1, sourceClosed⟩, by
      apply Subtype.ext
      exact targetZero⟩
  invFun cycle := by
    have targetZero : comparison.f₁ cycle.1.1 = 0 := by
      have equality := congrArg Subtype.val cycle.property
      exact equality
    exact ⟨cycle.1.1, by
      apply Prod.ext
      · exact targetZero
      · exact neg_eq_zero.mpr cycle.1.property⟩
  left_inv cycle := by ext; rfl
  right_inv cycle := by ext; rfl
  map_add' left right := by ext; rfl
  map_smul' scalar cycle := by ext; rfl

/-- Surjectivity in degree zero makes the last cone differential onto. -/
theorem coneD₁_surjective (comparison : TwoTermMap dC dD)
    (surjective : Function.Surjective comparison.f₀) :
    Function.Surjective (coneD₁ comparison) := by
  intro target
  obtain ⟨source, rfl⟩ := surjective target
  exact ⟨(0, source), by simp⟩

/-- With a surjective degree-zero comparison, cone `H₀` vanishes. -/
theorem coneH₀_finrank_zero
    [FiniteDimensional K D₀]
    (comparison : TwoTermMap dC dD)
    (surjective : Function.Surjective comparison.f₀) :
    Module.finrank K (ConeH₀ comparison) = 0 := by
  have rangeTop : LinearMap.range (coneD₁ comparison) = ⊤ :=
    LinearMap.range_eq_top.mpr (coneD₁_surjective comparison surjective)
  have quotientRank :=
    (LinearMap.range (coneD₁ comparison)).finrank_quotient_add_finrank
  change Module.finrank K (ConeH₀ comparison) +
      Module.finrank K (LinearMap.range (coneD₁ comparison)) =
        Module.finrank K D₀ at quotientRank
  have rangeRank :
      Module.finrank K (LinearMap.range (coneD₁ comparison)) =
        Module.finrank K D₀ := by
    rw [rangeTop, finrank_top]
  omega

@[simp] theorem coneD₂ToCycles_ker (comparison : TwoTermMap dC dD) :
    LinearMap.ker (coneD₂ToCycles comparison) =
      LinearMap.ker (coneD₂ comparison) := by
  simp only [coneD₂ToCycles, LinearMap.ker_codRestrict]

/--
Euler rank formula for a finite two-term cone.  When `f₀` is onto and the
degree-zero spaces have equal dimension,

`dim H₁(Cone f) + dim C₁ = dim D₁ + dim H₂(Cone f)`.

This form is stable under substitution and avoids truncated subtraction.
-/
theorem coneH₁_add_source_eq_target_add_coneH₂
    [FiniteDimensional K C₁] [FiniteDimensional K C₀]
    [FiniteDimensional K D₁] [FiniteDimensional K D₀]
    (comparison : TwoTermMap dC dD)
    (surjective : Function.Surjective comparison.f₀)
    (degreeZeroDimensions : Module.finrank K C₀ = Module.finrank K D₀) :
    Module.finrank K (ConeH₁ comparison) + Module.finrank K C₁ =
      Module.finrank K D₁ + Module.finrank K (ConeH₂ comparison) := by
  have quotientRank :=
    (ConeB₁ comparison).finrank_quotient_add_finrank
  change Module.finrank K (ConeH₁ comparison) +
      Module.finrank K (ConeB₁ comparison) =
        Module.finrank K (ConeZ₁ comparison) at quotientRank
  have boundaryRank :=
    (coneD₂ToCycles comparison).finrank_range_add_finrank_ker
  have cycleRank := (coneD₁ comparison).finrank_range_add_finrank_ker
  have rangeTop : LinearMap.range (coneD₁ comparison) = ⊤ :=
    LinearMap.range_eq_top.mpr (coneD₁_surjective comparison surjective)
  rw [coneD₂ToCycles_ker] at boundaryRank
  change Module.finrank K (ConeB₁ comparison) +
      Module.finrank K (ConeH₂ comparison) =
        Module.finrank K C₁ at boundaryRank
  rw [rangeTop, finrank_top, Module.finrank_prod] at cycleRank
  change Module.finrank K D₀ + Module.finrank K (ConeZ₁ comparison) =
      Module.finrank K D₁ + Module.finrank K C₀ at cycleRank
  rw [degreeZeroDimensions] at cycleRank
  omega

end EnvLean.TwoTermMappingCone
