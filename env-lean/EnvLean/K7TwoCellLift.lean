import Mathlib

set_option linter.style.header false

/-!
# Two-cell transport and native-filler semantics

This is the formal interface used by the exact K7-to-TL computation.  It keeps
three statements separate: a transferred boundary is a cycle; a fresh cell
can always be freely attached along a chosen cycle; and a receiver-native
two-chain fills that cycle only when it lies in the receiver boundary range.
-/

namespace EnvLean.K7TwoCellLift

universe uK uS₂ uS₁ uS₀ uT₂ uT₁ uT₀

variable {K : Type uK} [Field K]

/-- A three-term linear chain fragment. -/
structure TwoBoundaryData
    (C₂ : Type uS₂) (C₁ : Type uS₁) (C₀ : Type uS₀)
    [AddCommMonoid C₂] [Module K C₂]
    [AddCommMonoid C₁] [Module K C₁]
    [AddCommMonoid C₀] [Module K C₀] where
  boundary₂ : C₂ →ₗ[K] C₁
  boundary₁ : C₁ →ₗ[K] C₀
  boundary_square : boundary₁.comp boundary₂ = 0

variable {S₂ : Type uS₂} {S₁ : Type uS₁} {S₀ : Type uS₀}
variable {T₂ : Type uT₂} {T₁ : Type uT₁} {T₀ : Type uT₀}
variable [AddCommMonoid S₂] [Module K S₂]
variable [AddCommMonoid S₁] [Module K S₁]
variable [AddCommMonoid S₀] [Module K S₀]
variable [AddCommMonoid T₂] [Module K T₂]
variable [AddCommMonoid T₁] [Module K T₁]
variable [AddCommMonoid T₀] [Module K T₀]

/-- Degree-zero and degree-one part of a chain map.  A degree-two map is not
assumed: constructing it is exactly the lift problem. -/
structure BoundaryTransport
    (source : TwoBoundaryData (K := K) S₂ S₁ S₀)
    (target : TwoBoundaryData (K := K) T₂ T₁ T₀) where
  on₁ : S₁ →ₗ[K] T₁
  on₀ : S₀ →ₗ[K] T₀
  commutes₁ : target.boundary₁.comp on₁ = on₀.comp source.boundary₁

/-- The image of every addressed source two-cell boundary is automatically a
target cycle.  This is observer vanishing, not yet a native filler. -/
theorem transferred_boundary_is_cycle
    {source : TwoBoundaryData (K := K) S₂ S₁ S₀}
    {target : TwoBoundaryData (K := K) T₂ T₁ T₀}
    (transport : BoundaryTransport source target) (face : S₂) :
    target.boundary₁ (transport.on₁ (source.boundary₂ face)) = 0 := by
  have commute := LinearMap.congr_fun transport.commutes₁ (source.boundary₂ face)
  rw [LinearMap.comp_apply, LinearMap.comp_apply] at commute
  rw [commute]
  have square := LinearMap.congr_fun source.boundary_square face
  simpa only [LinearMap.comp_apply, LinearMap.zero_apply, map_zero] using congrArg transport.on₀ square

/-- A receiver-native filler records an actual existing target two-chain. -/
structure NativeTwoLift
    {source : TwoBoundaryData (K := K) S₂ S₁ S₀}
    {target : TwoBoundaryData (K := K) T₂ T₁ T₀}
    (transport : BoundaryTransport source target) (face : S₂) where
  tube : T₂
  fills : target.boundary₂ tube = transport.on₁ (source.boundary₂ face)

theorem native_lift_implies_range_membership
    {source : TwoBoundaryData (K := K) S₂ S₁ S₀}
    {target : TwoBoundaryData (K := K) T₂ T₁ T₀}
    {transport : BoundaryTransport source target} {face : S₂}
    (lift : NativeTwoLift transport face) :
    transport.on₁ (source.boundary₂ face) ∈ LinearMap.range target.boundary₂ := by
  exact ⟨lift.tube, lift.fills⟩

/-- Conversely, exact range membership is precisely enough to package a
native two-chain lift. -/
noncomputable def nativeLiftOfMemRange
    {source : TwoBoundaryData (K := K) S₂ S₁ S₀}
    {target : TwoBoundaryData (K := K) T₂ T₁ T₀}
    {transport : BoundaryTransport source target} {face : S₂}
    (membership : transport.on₁ (source.boundary₂ face) ∈
      LinearMap.range target.boundary₂) : NativeTwoLift transport face :=
  { tube := membership.choose
    fills := membership.choose_spec }

/-- Free attachment along a vector: the new one-dimensional cell maps to the
chosen boundary.  This construction says nothing about native effectivity. -/
def freeBoundary {C₁ : Type*} [AddCommMonoid C₁] [Module K C₁]
    (cycle : C₁) : K →ₗ[K] C₁ :=
  LinearMap.toSpanSingleton K C₁ cycle

@[simp] theorem freeBoundary_one
    {C₁ : Type*} [AddCommMonoid C₁] [Module K C₁] (cycle : C₁) :
    freeBoundary (K := K) cycle 1 = cycle := by
  simp [freeBoundary]

/-- Vanishing of the cycle observer alone does not manufacture a native
filler.  The one-dimensional cycle `1` for two zero differentials is the
minimal hostile. -/
theorem cycle_without_native_filler :
    ∃ (boundary₁ boundary₂ : ℚ →ₗ[ℚ] ℚ) (cycle : ℚ),
      boundary₁ cycle = 0 ∧ ¬ ∃ tube, boundary₂ tube = cycle := by
  refine ⟨0, 0, 1, by simp, ?_⟩
  simp

end EnvLean.K7TwoCellLift
