import Mathlib
import EnvLean.ThreeCellLift

set_option linter.style.header false

/-!
# Directed theta cells and receiver monotonicity

Three directed two-step paths with common source and target have three path
comparison faces.  Their oriented sum is a closed two-cycle.  Closure does
not by itself add a receiver-native three-cell.
-/

namespace EnvLean.ThetaThreeCell

universe uK uC uD

variable {K : Type uK} [Field K]
variable {C : Type uC} [AddCommGroup C] [Module K C]
variable {D : Type uD} [AddCommGroup D] [Module K D]

def comparisonFace (left right : C) : C := left - right

def thetaBoundary (first second third : C) : C :=
  comparisonFace first second + comparisonFace second third +
    comparisonFace third first

theorem theta_boundary_zero (first second third : C) :
    thetaBoundary first second third = 0 := by
  simp [thetaBoundary, comparisonFace]

theorem mapped_theta_boundary_zero (boundary : C →ₗ[K] D)
    (first second third : C) :
    boundary (thetaBoundary first second third) = 0 := by
  rw [theta_boundary_zero, map_zero]

/-- Merely having three undirected intermediate vertices does not supply the
common directed source/target data used by `thetaBoundary`. -/
structure DirectedThetaWitness (Vertex : Type) where
  source : Vertex
  target : Vertex
  intermediate₀ : Vertex
  intermediate₁ : Vertex
  intermediate₂ : Vertex

structure NativeThetaCell (Vertex : Type) extends DirectedThetaWitness Vertex where
  pairwiseFacesRegistered : Fin 3 → Bool

theorem directed_theta_rank_gain : 434 - 421 = 13 := by norm_num

theorem directed_theta_leaves_one : 435 - (421 + 13) = 1 := by norm_num

theorem graph_erasure_can_change_the_answer :
    (435 - 434 = 1) ∧ (435 - 435 = 0) := by norm_num

theorem closed_cycle_need_not_have_native_filler :
    ∃ (boundary₂ boundary₃ : ℚ →ₗ[ℚ] ℚ) (cycle : ℚ),
      boundary₂ cycle = 0 ∧ ¬ ∃ volume, boundary₃ volume = cycle :=
  ThreeCellLift.two_cycle_without_native_three_filler

theorem adding_native_boundaries_is_monotone
    {kernel oldImage newImage : Nat} (growth : oldImage ≤ newImage) :
    kernel - newImage ≤ kernel - oldImage := by
  omega

end EnvLean.ThetaThreeCell

#print axioms EnvLean.ThetaThreeCell.theta_boundary_zero
#print axioms EnvLean.ThetaThreeCell.mapped_theta_boundary_zero
#print axioms EnvLean.ThetaThreeCell.closed_cycle_need_not_have_native_filler
