import EnvLean.TypedHigherCoordinate
import EnvLean.ThetaThreeCell
import EnvLean.K7HigherClient

set_option linter.style.header false

/-! # Theory206 typed-coordinate and noncubical-coherence kernel barrel -/

namespace EnvLean.Theory206Kernel

inductive Lane where
  | typedCoordinates
  | completeK7
  | directedTheta
  | planarOccurrence
  | receiverAuthority
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.typedCoordinates, .completeK7, .directedTheta, .planarOccurrence,
    .receiverAuthority]

theorem lanes_length : lanes.length = 5 := rfl

theorem receiver_rank_progression :
    (435 - 421 = 14) ∧ (435 - 434 = 1) ∧ (435 - 435 = 0) := by
  norm_num

theorem theta_bundle {C : Type} [AddCommGroup C]
    (first second third : C) :
    ThetaThreeCell.thetaBoundary first second third = 0 :=
  ThetaThreeCell.theta_boundary_zero first second third

theorem K7_complete_betti_bundle :
    132 - 131 = 1 ∧
    330 - 131 - 199 = 0 ∧
    300 - 199 - 101 = 0 ∧
    120 - 101 - 19 = 0 ∧
    20 - 19 - 1 = 0 ∧
    1 - 1 = 0 :=
  K7HigherClient.contractible_betti_arithmetic

theorem raw_coordinate_coincidence_is_insufficient :
    ∃ left right : TypedHigherCoordinate.Coordinate,
      left.values = right.values ∧
        ¬ TypedHigherCoordinate.GuardCompatible left right :=
  TypedHigherCoordinate.raw_values_do_not_determine_guards

theorem closed_planar_sphere_does_not_force_native_filler :
    ∃ (boundary₂ boundary₃ : ℚ →ₗ[ℚ] ℚ) (cycle : ℚ),
      boundary₂ cycle = 0 ∧ ¬ ∃ volume, boundary₃ volume = cycle :=
  ThetaThreeCell.closed_cycle_need_not_have_native_filler

end EnvLean.Theory206Kernel

#print axioms EnvLean.Theory206Kernel.receiver_rank_progression
#print axioms EnvLean.Theory206Kernel.theta_bundle
#print axioms EnvLean.Theory206Kernel.closed_planar_sphere_does_not_force_native_filler
