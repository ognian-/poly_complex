import Mathlib

set_option linter.style.header false

/-!
# Three-cell transport, lift torsors, and normalized collapse

The definitions separate a target two-cycle from a freely adjoined filler and
from a filler already native to the target chain complex.  They also isolate
the normalization discovered in Theory205: a degree-two map that factors
through the source boundary annihilates every source two-cycle, hence every
three-boundary, strictly.
-/

namespace EnvLean.ThreeCellLift

universe uK uS3 uS2 uS1 uT3 uT2 uT1 uA uB

variable {K : Type uK} [Field K]

/-- A chain fragment in degrees three, two, and one. -/
structure ThreeBoundaryData
    (C₃ : Type uS3) (C₂ : Type uS2) (C₁ : Type uS1)
    [AddCommMonoid C₃] [Module K C₃]
    [AddCommMonoid C₂] [Module K C₂]
    [AddCommMonoid C₁] [Module K C₁] where
  boundary₃ : C₃ →ₗ[K] C₂
  boundary₂ : C₂ →ₗ[K] C₁
  boundary_square : boundary₂.comp boundary₃ = 0

variable {S₃ : Type uS3} {S₂ : Type uS2} {S₁ : Type uS1}
variable {T₃ : Type uT3} {T₂ : Type uT2} {T₁ : Type uT1}
variable [AddCommMonoid S₃] [Module K S₃]
variable [AddCommMonoid S₂] [Module K S₂]
variable [AddCommMonoid S₁] [Module K S₁]
variable [AddCommMonoid T₃] [Module K T₃]
variable [AddCommMonoid T₂] [Module K T₂]
variable [AddCommMonoid T₁] [Module K T₁]

/-- Degree-one and degree-two portions of a chain map.  No degree-three map
is assumed; its existence is the native three-cell problem. -/
structure DegreeTwoTransport
    (source : ThreeBoundaryData (K := K) S₃ S₂ S₁)
    (target : ThreeBoundaryData (K := K) T₃ T₂ T₁) where
  on₂ : S₂ →ₗ[K] T₂
  on₁ : S₁ →ₗ[K] T₁
  commutes₂ : target.boundary₂.comp on₂ = on₁.comp source.boundary₂

/-- Transporting a source three-boundary through a degree-two chain map gives
a target two-cycle.  This is obstruction vanishing, not native filling. -/
theorem transported_three_boundary_is_cycle
    {source : ThreeBoundaryData (K := K) S₃ S₂ S₁}
    {target : ThreeBoundaryData (K := K) T₃ T₂ T₁}
    (transport : DegreeTwoTransport source target) (cell : S₃) :
    target.boundary₂ (transport.on₂ (source.boundary₃ cell)) = 0 := by
  have commute := LinearMap.congr_fun transport.commutes₂ (source.boundary₃ cell)
  rw [LinearMap.comp_apply, LinearMap.comp_apply] at commute
  rw [commute]
  have square := LinearMap.congr_fun source.boundary_square cell
  simpa only [LinearMap.comp_apply, LinearMap.zero_apply, map_zero] using
    congrArg transport.on₁ square

/-- An actual receiver-native degree-three chain filling the transported
source boundary. -/
structure NativeThreeLift
    {source : ThreeBoundaryData (K := K) S₃ S₂ S₁}
    {target : ThreeBoundaryData (K := K) T₃ T₂ T₁}
    (transport : DegreeTwoTransport source target) (cell : S₃) where
  volume : T₃
  fills : target.boundary₃ volume = transport.on₂ (source.boundary₃ cell)

theorem native_three_lift_implies_range_membership
    {source : ThreeBoundaryData (K := K) S₃ S₂ S₁}
    {target : ThreeBoundaryData (K := K) T₃ T₂ T₁}
    {transport : DegreeTwoTransport source target} {cell : S₃}
    (lift : NativeThreeLift transport cell) :
    transport.on₂ (source.boundary₃ cell) ∈ LinearMap.range target.boundary₃ :=
  ⟨lift.volume, lift.fills⟩

noncomputable def nativeThreeLiftOfMemRange
    {source : ThreeBoundaryData (K := K) S₃ S₂ S₁}
    {target : ThreeBoundaryData (K := K) T₃ T₂ T₁}
    {transport : DegreeTwoTransport source target} {cell : S₃}
    (membership : transport.on₂ (source.boundary₃ cell) ∈
      LinearMap.range target.boundary₃) : NativeThreeLift transport cell :=
  { volume := membership.choose
    fills := membership.choose_spec }

/-- Two fillers have the same boundary exactly when their difference is a
syzygy. -/
theorem same_boundary_iff_sub_mem_ker
    {A : Type uA} {B : Type uB}
    [AddCommGroup A] [Module K A] [AddCommGroup B] [Module K B]
    (boundary : A →ₗ[K] B) (left right : A) :
    boundary left = boundary right ↔ left - right ∈ LinearMap.ker boundary := by
  rw [LinearMap.mem_ker]
  constructor
  · intro equality
    simp [map_sub, equality]
  · intro equality
    have : boundary left - boundary right = 0 := by
      simpa only [map_sub] using equality
    exact sub_eq_zero.mp this

theorem filler_translate_by_syzygy
    {A : Type uA} {B : Type uB}
    [AddCommGroup A] [Module K A] [AddCommGroup B] [Module K B]
    (boundary : A →ₗ[K] B) {filler : A} {target : B}
    (fills : boundary filler = target) {syzygy : A}
    (closed : syzygy ∈ LinearMap.ker boundary) :
    boundary (filler + syzygy) = target := by
  rw [map_add, LinearMap.mem_ker.mp closed, add_zero, fills]

/-- A degree-two map factoring through the source boundary annihilates the
next boundary.  This is the formal source of Theory205's strict zero
secondary response. -/
theorem factor_through_boundary_annihilates_boundary₃
    (source : ThreeBoundaryData (K := K) S₃ S₂ S₁)
    (edgeMap : S₁ →ₗ[K] T₁) (liftSection : T₁ →ₗ[K] T₂) :
    (liftSection.comp (edgeMap.comp source.boundary₂)).comp source.boundary₃ = 0 := by
  ext cell
  have square := LinearMap.congr_fun source.boundary_square cell
  simp only [LinearMap.comp_apply, LinearMap.zero_apply] at square ⊢
  rw [square, map_zero, map_zero]

/-- Rank-nullity specializes the 780-to-345 boundary operator to a
435-dimensional relation module.  The actual finite rank certificates remain
explicit premises rather than being smuggled into the theorem. -/
theorem kernel_finrank_435
    {A : Type uA} {B : Type uB}
    [AddCommGroup A] [Module K A] [AddCommGroup B] [Module K B]
    [FiniteDimensional K A] [FiniteDimensional K B]
    (boundary : A →ₗ[K] B)
    (domain_rank : Module.finrank K A = 780)
    (image_rank : Module.finrank K (LinearMap.range boundary) = 345) :
    Module.finrank K (LinearMap.ker boundary) = 435 := by
  have rank_nullity := boundary.finrank_range_add_finrank_ker
  omega

/-- Observer-zero alone does not manufacture a native degree-three filler. -/
theorem two_cycle_without_native_three_filler :
    ∃ (boundary₂ boundary₃ : ℚ →ₗ[ℚ] ℚ) (cycle : ℚ),
      boundary₂ cycle = 0 ∧ ¬ ∃ volume, boundary₃ volume = cycle := by
  refine ⟨0, 0, 1, by simp, ?_⟩
  simp

end EnvLean.ThreeCellLift
