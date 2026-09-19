import EnvLean.TwoTermMappingCone

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Common-spine comparisons

A common spine is stronger than a connected overlap.  Its edge chains include
in both relation graphs, and source edges have a boundary-preserving
retraction to common paths.  This file proves that every such path replacement
has exactly the common cycle space as its induced image.  Consequently its
kernel, cokernel, and cone Betti numbers are independent of the path choices.
-/

namespace EnvLean.CommonSpineComparison

open EnvLean.TwoTermMappingCone

universe uK uA uB uD uV

variable {K : Type uK} [Field K]
variable {A : Type uA} {B : Type uB} {D : Type uD} {V : Type uV}
variable [AddCommGroup A] [Module K A]
variable [AddCommGroup B] [Module K B]
variable [AddCommGroup D] [Module K D]
variable [AddCommGroup V] [Module K V]

variable {dA : A →ₗ[K] V} {dB : B →ₗ[K] V} {dD : D →ₗ[K] V}

/-- The typed data behind a common-spine path replacement. -/
structure SpineComparison (dA : A →ₗ[K] V) (dB : B →ₗ[K] V)
    (dD : D →ₗ[K] V) where
  commonToSource : A →ₗ[K] B
  commonToTarget : A →ₗ[K] D
  sourceToCommon : B →ₗ[K] A
  commonToSource_chain : dB.comp commonToSource = dA
  commonToTarget_chain : dD.comp commonToTarget = dA
  sourceToCommon_chain : dA.comp sourceToCommon = dB
  retractsCommon : sourceToCommon.comp commonToSource = LinearMap.id
  commonToTarget_injective : Function.Injective commonToTarget

/-- Restrict a boundary-preserving linear map to cycle spaces. -/
noncomputable def cycleMap (map : A →ₗ[K] B)
    (square : dB.comp map = dA) :
    LinearMap.ker dA →ₗ[K] LinearMap.ker dB where
  toFun cycle := ⟨map cycle.1, by
    rw [LinearMap.mem_ker]
    have equality := LinearMap.congr_fun square cycle.1
    simp only [LinearMap.comp_apply] at equality
    rw [equality, cycle.property]⟩
  map_add' left right := by ext; simp
  map_smul' scalar cycle := by ext; simp

namespace SpineComparison

variable (spine : SpineComparison dA dB dD)

noncomputable def commonCyclesToSource :
    LinearMap.ker dA →ₗ[K] LinearMap.ker dB :=
  cycleMap spine.commonToSource spine.commonToSource_chain

noncomputable def commonCyclesToTarget :
    LinearMap.ker dA →ₗ[K] LinearMap.ker dD :=
  cycleMap spine.commonToTarget spine.commonToTarget_chain

noncomputable def sourceCyclesToCommon :
    LinearMap.ker dB →ₗ[K] LinearMap.ker dA :=
  cycleMap spine.sourceToCommon spine.sourceToCommon_chain

/-- The graph-level comparison: replace every source edge by a common-spine
path and then include that path into the target. -/
noncomputable def edgeComparison : B →ₗ[K] D :=
  spine.commonToTarget.comp spine.sourceToCommon

theorem edgeComparison_chain :
    dD.comp spine.edgeComparison = dB := by
  ext chain
  have targetSquare :=
    LinearMap.congr_fun spine.commonToTarget_chain (spine.sourceToCommon chain)
  have sourceSquare := LinearMap.congr_fun spine.sourceToCommon_chain chain
  simp only [LinearMap.comp_apply] at targetSquare sourceSquare ⊢
  change dD (spine.commonToTarget (spine.sourceToCommon chain)) = dB chain
  exact targetSquare.trans sourceSquare

/-- The corresponding two-term chain map is the identity on vertices. -/
noncomputable def twoTermMap : TwoTermMap dB dD where
  f₁ := spine.edgeComparison
  f₀ := LinearMap.id
  commutes := by
    simpa using spine.edgeComparison_chain

noncomputable def inducedH₁ :
    LinearMap.ker dB →ₗ[K] LinearMap.ker dD :=
  TwoTermMappingCone.inducedH₁ spine.twoTermMap

theorem commonCyclesToTarget_injective :
    Function.Injective spine.commonCyclesToTarget := by
  intro left right equality
  apply Subtype.ext
  apply spine.commonToTarget_injective
  exact congrArg Subtype.val equality

/-- The induced image is exactly the image of the common cycle space. -/
theorem inducedH₁_range_eq_common_range :
    LinearMap.range spine.inducedH₁ =
      LinearMap.range spine.commonCyclesToTarget := by
  apply le_antisymm
  · rintro target ⟨sourceCycle, rfl⟩
    refine LinearMap.mem_range.mpr ⟨spine.sourceCyclesToCommon sourceCycle, ?_⟩
    rfl
  · rintro target ⟨commonCycle, rfl⟩
    refine LinearMap.mem_range.mpr ⟨spine.commonCyclesToSource commonCycle, ?_⟩
    apply Subtype.ext
    change spine.commonToTarget
        (spine.sourceToCommon (spine.commonToSource commonCycle.1)) =
      spine.commonToTarget commonCycle.1
    have retraction := LinearMap.congr_fun spine.retractsCommon commonCycle.1
    simp only [LinearMap.comp_apply, LinearMap.id_apply] at retraction
    rw [retraction]

/-- The induced rank is the common first Betti number. -/
theorem inducedH₁_range_finrank
    [FiniteDimensional K A] [FiniteDimensional K B]
    [FiniteDimensional K D] :
    Module.finrank K (LinearMap.range spine.inducedH₁) =
      Module.finrank K (LinearMap.ker dA) := by
  rw [spine.inducedH₁_range_eq_common_range]
  exact LinearMap.finrank_range_of_inj spine.commonCyclesToTarget_injective

/-- Kernel plus transported common rank equals the source cycle rank. -/
theorem common_add_inducedH₁_kernel
    [FiniteDimensional K A] [FiniteDimensional K B]
    [FiniteDimensional K D] :
    Module.finrank K (LinearMap.ker dA) +
        Module.finrank K (LinearMap.ker spine.inducedH₁) =
      Module.finrank K (LinearMap.ker dB) := by
  have rankNullity := spine.inducedH₁.finrank_range_add_finrank_ker
  rw [spine.inducedH₁_range_finrank] at rankNullity
  exact rankNullity

/-- The quotient by the transported image is the target-side residual. -/
noncomputable abbrev InducedH₁Coker :=
  LinearMap.ker dD ⧸ LinearMap.range spine.inducedH₁

/-- Target cokernel plus common rank equals the target cycle rank. -/
theorem coker_add_common
    [FiniteDimensional K A] [FiniteDimensional K B]
    [FiniteDimensional K D] :
    Module.finrank K spine.InducedH₁Coker +
        Module.finrank K (LinearMap.ker dA) =
      Module.finrank K (LinearMap.ker dD) := by
  have quotientRank :=
    (LinearMap.range spine.inducedH₁).finrank_quotient_add_finrank
  change Module.finrank K spine.InducedH₁Coker +
      Module.finrank K (LinearMap.range spine.inducedH₁) =
        Module.finrank K (LinearMap.ker dD) at quotientRank
  rw [spine.inducedH₁_range_finrank] at quotientRank
  exact quotientRank

/-- Cone `H₂` has the same dimension as the source-side cycle kernel. -/
theorem coneH₂_finrank_eq_induced_kernel
    [FiniteDimensional K A] [FiniteDimensional K B]
    [FiniteDimensional K D] [FiniteDimensional K V] :
    Module.finrank K (ConeH₂ spine.twoTermMap) =
      Module.finrank K (LinearMap.ker spine.inducedH₁) := by
  exact (coneH₂EquivKerInducedH₁ spine.twoTermMap).finrank_eq

/-- The common-spine cone has vanishing degree-zero homology. -/
theorem coneH₀_finrank_zero
    [FiniteDimensional K V] :
    Module.finrank K (ConeH₀ spine.twoTermMap) = 0 := by
  apply TwoTermMappingCone.coneH₀_finrank_zero
  exact Function.surjective_id

/-- Euler rank formula for the common-spine cone. -/
theorem coneH₁_add_source_eq_target_add_coneH₂
    [FiniteDimensional K A] [FiniteDimensional K B]
    [FiniteDimensional K D] [FiniteDimensional K V] :
    Module.finrank K (ConeH₁ spine.twoTermMap) + Module.finrank K B =
      Module.finrank K D + Module.finrank K (ConeH₂ spine.twoTermMap) := by
  apply TwoTermMappingCone.coneH₁_add_source_eq_target_add_coneH₂
  · exact Function.surjective_id
  · rfl

end SpineComparison

/-- Every valid common-spine path choice has the same induced rank. -/
theorem path_choice_independent_range
    [FiniteDimensional K A] [FiniteDimensional K B]
    [FiniteDimensional K D]
    (left right : SpineComparison dA dB dD) :
    Module.finrank K (LinearMap.range left.inducedH₁) =
      Module.finrank K (LinearMap.range right.inducedH₁) := by
  rw [left.inducedH₁_range_finrank, right.inducedH₁_range_finrank]

/-- Every valid common-spine path choice has the same kernel dimension. -/
theorem path_choice_independent_kernel
    [FiniteDimensional K A] [FiniteDimensional K B]
    [FiniteDimensional K D]
    (left right : SpineComparison dA dB dD) :
    Module.finrank K (LinearMap.ker left.inducedH₁) =
      Module.finrank K (LinearMap.ker right.inducedH₁) := by
  have leftRank := left.common_add_inducedH₁_kernel
  have rightRank := right.common_add_inducedH₁_kernel
  omega

/-- Every valid common-spine path choice has the same cokernel dimension. -/
theorem path_choice_independent_coker
    [FiniteDimensional K A] [FiniteDimensional K B]
    [FiniteDimensional K D]
    (left right : SpineComparison dA dB dD) :
    Module.finrank K left.InducedH₁Coker =
      Module.finrank K right.InducedH₁Coker := by
  have leftRank := left.coker_add_common
  have rightRank := right.coker_add_common
  omega

/-- If source and target have the same boundary rank (the graph case with a
common connected vertex carrier), cone `H₁` has the cokernel dimension.  The
balance hypothesis is written without subtraction. -/
theorem SpineComparison.coneH₁_finrank_eq_coker_of_cycle_balance
    [FiniteDimensional K A] [FiniteDimensional K B]
    [FiniteDimensional K D] [FiniteDimensional K V]
    (spine : SpineComparison dA dB dD)
    (cycleBalance :
      Module.finrank K B + Module.finrank K (LinearMap.ker dD) =
        Module.finrank K D + Module.finrank K (LinearMap.ker dB)) :
    Module.finrank K (ConeH₁ spine.twoTermMap) =
      Module.finrank K spine.InducedH₁Coker := by
  have coneEuler := spine.coneH₁_add_source_eq_target_add_coneH₂
  have coneH₂Rank := spine.coneH₂_finrank_eq_induced_kernel
  have kernelRank := spine.common_add_inducedH₁_kernel
  have cokerRank := spine.coker_add_common
  omega

/-- Cone `H₂` dimensions do not depend on the selected common paths. -/
theorem path_choice_independent_coneH₂
    [FiniteDimensional K A] [FiniteDimensional K B]
    [FiniteDimensional K D] [FiniteDimensional K V]
    (left right : SpineComparison dA dB dD) :
    Module.finrank K (ConeH₂ left.twoTermMap) =
      Module.finrank K (ConeH₂ right.twoTermMap) := by
  have leftRank := left.coneH₂_finrank_eq_induced_kernel
  have rightRank := right.coneH₂_finrank_eq_induced_kernel
  have kernelEquality := path_choice_independent_kernel left right
  omega

/-- Cone `H₁` dimensions likewise do not depend on path choices. -/
theorem path_choice_independent_coneH₁
    [FiniteDimensional K A] [FiniteDimensional K B]
    [FiniteDimensional K D] [FiniteDimensional K V]
    (left right : SpineComparison dA dB dD) :
    Module.finrank K (ConeH₁ left.twoTermMap) =
      Module.finrank K (ConeH₁ right.twoTermMap) := by
  have leftEuler := left.coneH₁_add_source_eq_target_add_coneH₂
  have rightEuler := right.coneH₁_add_source_eq_target_add_coneH₂
  have h₂Equality := path_choice_independent_coneH₂ left right
  omega

/-- Hostile control: without the retraction condition, factorization through a
one-dimensional common carrier need not transport its cycle space. -/
theorem zero_map_does_not_have_identity_range :
    LinearMap.range (0 : ℚ →ₗ[ℚ] ℚ) ≠
      LinearMap.range (LinearMap.id : ℚ →ₗ[ℚ] ℚ) := by
  intro equality
  have one_mem_identity : (1 : ℚ) ∈
      LinearMap.range (LinearMap.id : ℚ →ₗ[ℚ] ℚ) :=
    LinearMap.mem_range.mpr ⟨1, rfl⟩
  rw [← equality] at one_mem_identity
  obtain ⟨value, impossible⟩ := LinearMap.mem_range.mp one_mem_identity
  simpa using impossible.symm

end EnvLean.CommonSpineComparison
