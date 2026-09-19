import EnvLean.FiniteGraphChain
import EnvLean.CommonSpineComparison

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# The guarded `K₇/TL₆` graph-cone corollary

This module does not silently promote the Python enumeration into a Lean
theorem.  Instead it states the exact finite certificate interface which a
native enumeration must inhabit.  Once the three graph carriers, their
connectedness certificates, their cardinalities, and their common-spine
chain comparison are supplied, the `120/266/0` cone profile is a kernel-checked
corollary of the reusable graph and mapping-cone theorems.

The missing full two-dimensional tube adapter remains missing: this module
formalizes only the relation one-skeleton comparison.
-/

namespace EnvLean.Theory202K7TL6

open EnvLean.FiniteGraphChain
open EnvLean.TwoTermMappingCone
open EnvLean.CommonSpineComparison

universe uK uV uCommon uSource uTarget

variable {K : Type uK} [Field K]
variable {Vertex : Type uV}
variable {CommonEdge : Type uCommon}
variable {SourceEdge : Type uSource}
variable {TargetEdge : Type uTarget}

/-- Connected graph counts imply the three Theory-202 cycle ranks. -/
theorem cycle_profile_of_connected_counts
    [Fintype Vertex] [Fintype CommonEdge]
    [Fintype SourceEdge] [Fintype TargetEdge]
    (common : FiniteQuiver Vertex CommonEdge)
    (source : FiniteQuiver Vertex SourceEdge)
    (target : FiniteQuiver Vertex TargetEdge)
    (commonConnected : ConnectedChainCertificate (K := K) common)
    (sourceConnected : ConnectedChainCertificate (K := K) source)
    (targetConnected : ConnectedChainCertificate (K := K) target)
    (vertexCount : Fintype.card Vertex = 132)
    (commonEdgeCount : Fintype.card CommonEdge = 210)
    (sourceEdgeCount : Fintype.card SourceEdge = 330)
    (targetEdgeCount : Fintype.card TargetEdge = 476) :
    Module.finrank K (CycleSpace (K := K) common) = 79 ∧
      Module.finrank K (CycleSpace (K := K) source) = 199 ∧
      Module.finrank K (CycleSpace (K := K) target) = 345 := by
  have commonRank := connected_cycle_rank_additive (K := K) common commonConnected
  have sourceRank := connected_cycle_rank_additive (K := K) source sourceConnected
  have targetRank := connected_cycle_rank_additive (K := K) target targetConnected
  rw [vertexCount, commonEdgeCount] at commonRank
  rw [vertexCount, sourceEdgeCount] at sourceRank
  rw [vertexCount, targetEdgeCount] at targetRank
  omega

/-- A common-spine comparison with the Theory-202 cycle profile has induced
rank `79`, kernel dimension `120`, and cokernel dimension `266`. -/
theorem comparison_profile_of_cycle_ranks
    {A : Type*} {B : Type*} {D : Type*} {V : Type*}
    [AddCommGroup A] [Module K A] [FiniteDimensional K A]
    [AddCommGroup B] [Module K B] [FiniteDimensional K B]
    [AddCommGroup D] [Module K D] [FiniteDimensional K D]
    [AddCommGroup V] [Module K V]
    {dA : A →ₗ[K] V} {dB : B →ₗ[K] V} {dD : D →ₗ[K] V}
    (spine : SpineComparison dA dB dD)
    (commonRank : Module.finrank K (LinearMap.ker dA) = 79)
    (sourceRank : Module.finrank K (LinearMap.ker dB) = 199)
    (targetRank : Module.finrank K (LinearMap.ker dD) = 345) :
    Module.finrank K (LinearMap.range spine.inducedH₁) = 79 ∧
      Module.finrank K (LinearMap.ker spine.inducedH₁) = 120 ∧
      Module.finrank K spine.InducedH₁Coker = 266 := by
  have transported := spine.inducedH₁_range_finrank
  have kernelRank := spine.common_add_inducedH₁_kernel
  have cokerRank := spine.coker_add_common
  rw [commonRank] at transported
  rw [commonRank, sourceRank] at kernelRank
  rw [commonRank, targetRank] at cokerRank
  omega

/--
The honest finite certificate interface for the `K₇/TL₆` result.

The theorem assumes actual graph carriers and checks, rather than only six
numbers.  The current Theory-202 Python artifacts provide computational
evidence for these premises; a future executable Lean enumeration can close
the last mile by constructing them.
-/
theorem cone_profile_of_graph_certificates
    [Fintype Vertex] [Fintype CommonEdge]
    [Fintype SourceEdge] [Fintype TargetEdge]
    (common : FiniteQuiver Vertex CommonEdge)
    (source : FiniteQuiver Vertex SourceEdge)
    (target : FiniteQuiver Vertex TargetEdge)
    (commonConnected : ConnectedChainCertificate (K := K) common)
    (sourceConnected : ConnectedChainCertificate (K := K) source)
    (targetConnected : ConnectedChainCertificate (K := K) target)
    (spine : SpineComparison
      (boundary (K := K) common)
      (boundary (K := K) source)
      (boundary (K := K) target))
    (vertexCount : Fintype.card Vertex = 132)
    (commonEdgeCount : Fintype.card CommonEdge = 210)
    (sourceEdgeCount : Fintype.card SourceEdge = 330)
    (targetEdgeCount : Fintype.card TargetEdge = 476) :
    Module.finrank K (LinearMap.range spine.inducedH₁) = 79 ∧
      Module.finrank K (LinearMap.ker spine.inducedH₁) = 120 ∧
      Module.finrank K spine.InducedH₁Coker = 266 ∧
      Module.finrank K (ConeH₂ spine.twoTermMap) = 120 ∧
      Module.finrank K (ConeH₁ spine.twoTermMap) = 266 ∧
      Module.finrank K (ConeH₀ spine.twoTermMap) = 0 := by
  obtain ⟨commonRank, sourceRank, targetRank⟩ :=
    cycle_profile_of_connected_counts common source target commonConnected
      sourceConnected targetConnected vertexCount commonEdgeCount
      sourceEdgeCount targetEdgeCount
  obtain ⟨imageRank, kernelRank, cokerRank⟩ :=
    comparison_profile_of_cycle_ranks spine commonRank sourceRank targetRank
  have coneH₂Rank := spine.coneH₂_finrank_eq_induced_kernel
  rw [kernelRank] at coneH₂Rank
  have coneEuler := spine.coneH₁_add_source_eq_target_add_coneH₂
  have sourceChainRank := finrank_chains (K := K) SourceEdge
  have targetChainRank := finrank_chains (K := K) TargetEdge
  rw [sourceEdgeCount] at sourceChainRank
  rw [targetEdgeCount] at targetChainRank
  rw [sourceChainRank, targetChainRank, coneH₂Rank] at coneEuler
  have coneH₀Rank := spine.coneH₀_finrank_zero
  constructor
  · exact imageRank
  constructor
  · exact kernelRank
  constructor
  · exact cokerRank
  constructor
  · exact coneH₂Rank
  constructor
  · omega
  · exact coneH₀Rank

/-! ## A small positive control -/

/-- A one-common-cycle, two-source-cycle, three-target-cycle spine. -/
noncomputable def smallControlSpine : SpineComparison
    (0 : ℚ →ₗ[ℚ] ℚ)
    (0 : (ℚ × ℚ) →ₗ[ℚ] ℚ)
    (0 : (ℚ × (ℚ × ℚ)) →ₗ[ℚ] ℚ) where
  commonToSource := LinearMap.inl ℚ ℚ ℚ
  commonToTarget := LinearMap.inl ℚ ℚ (ℚ × ℚ)
  sourceToCommon := LinearMap.fst ℚ ℚ ℚ
  commonToSource_chain := by ext; simp
  commonToTarget_chain := by ext; simp
  sourceToCommon_chain := by
    apply LinearMap.ext
    intro chain
    simp only [LinearMap.comp_apply, LinearMap.zero_apply]
  retractsCommon := by ext; simp
  commonToTarget_injective := LinearMap.inl_injective

/-- Positive control: the reusable theorem detects one killed and two missed
cycle directions. -/
theorem smallControl_kernel_coker :
    Module.finrank ℚ (LinearMap.ker smallControlSpine.inducedH₁) = 1 ∧
      Module.finrank ℚ smallControlSpine.InducedH₁Coker = 2 := by
  have kernelRank := smallControlSpine.common_add_inducedH₁_kernel
  have cokerRank := smallControlSpine.coker_add_common
  have commonDimension :
      Module.finrank ℚ (LinearMap.ker (0 : ℚ →ₗ[ℚ] ℚ)) = 1 := by
    rw [LinearMap.ker_zero, finrank_top, Module.finrank_self]
  have sourceDimension :
      Module.finrank ℚ (LinearMap.ker (0 : (ℚ × ℚ) →ₗ[ℚ] ℚ)) = 2 := by
    rw [LinearMap.ker_zero, finrank_top, Module.finrank_prod,
      Module.finrank_self]
  have targetDimension :
      Module.finrank ℚ
          (LinearMap.ker (0 : (ℚ × (ℚ × ℚ)) →ₗ[ℚ] ℚ)) = 3 := by
    rw [LinearMap.ker_zero, finrank_top, Module.finrank_prod,
      Module.finrank_prod, Module.finrank_self]
  rw [commonDimension, sourceDimension] at kernelRank
  rw [commonDimension, targetDimension] at cokerRank
  omega

/-- The same positive control has cone profile `(H₂,H₁,H₀)=(1,2,0)`. -/
theorem smallControl_cone_profile :
    Module.finrank ℚ (ConeH₂ smallControlSpine.twoTermMap) = 1 ∧
      Module.finrank ℚ (ConeH₁ smallControlSpine.twoTermMap) = 2 ∧
      Module.finrank ℚ (ConeH₀ smallControlSpine.twoTermMap) = 0 := by
  obtain ⟨kernelRank, _cokerRank⟩ := smallControl_kernel_coker
  have h₂Rank := smallControlSpine.coneH₂_finrank_eq_induced_kernel
  rw [kernelRank] at h₂Rank
  have euler := smallControlSpine.coneH₁_add_source_eq_target_add_coneH₂
  have sourceDimension : Module.finrank ℚ (ℚ × ℚ) = 2 := by
    simp [Module.finrank_prod]
  have targetDimension : Module.finrank ℚ (ℚ × (ℚ × ℚ)) = 3 := by
    simp [Module.finrank_prod]
  rw [sourceDimension, targetDimension, h₂Rank] at euler
  have h₁Rank : Module.finrank ℚ (ConeH₁ smallControlSpine.twoTermMap) = 2 := by
    omega
  exact ⟨h₂Rank, h₁Rank, smallControlSpine.coneH₀_finrank_zero⟩

/-- Scope stop: the finite graph theorem does not by itself construct a map
from the 300 associahedral two-faces into native tube two-cells. -/
inductive ComparisonStage where
  | graphOneSkeleton
  | tubeTwoCellLift
deriving DecidableEq

theorem graph_stage_ne_tube_two_cell_stage :
    ComparisonStage.graphOneSkeleton ≠ ComparisonStage.tubeTwoCellLift := by
  decide

end EnvLean.Theory202K7TL6
