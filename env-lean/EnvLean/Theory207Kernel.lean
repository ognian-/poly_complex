import EnvLean.ParabolicResidue
import EnvLean.ReceiverRelativeHomology
import EnvLean.CoherenceAuthority
import EnvLean.K7HigherClient

set_option linter.style.header false

/-! # Theory207 parabolic-coherence kernel barrel -/

namespace EnvLean.Theory207Kernel

inductive Lane where
  | parabolicResidue
  | receiverFiltration
  | coherenceObstruction
  | work2Authority
  | objectPerDimension
  | K7HigherLift
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.parabolicResidue, .receiverFiltration, .coherenceObstruction,
    .work2Authority, .objectPerDimension, .K7HigherLift]

theorem lanes_length : lanes.length = 6 := rfl

theorem local_sphere_bundle :
    (5 - 4 = 1) ∧ (6 - 4 - 2 = 0) ∧ (3 - 2 = 1) :=
  ParabolicResidue.local_residue_betti_arithmetic

theorem finite_count_bundle : 1 + 2 + 5 + 14 + 42 + 132 = 196 :=
  ParabolicResidue.finite_residue_count_sum

theorem receiver_profile_bundle :
    (1 + 1 = 2) ∧ (3 + 1 = 4) ∧ (6 + 1 = 7) ∧
    (13 + 1 = 14) ∧ (20 + 1 = 21) ∧ (31 + 1 = 32) ∧
    (1 + 0 = 1) :=
  ReceiverRelativeHomology.finite_receiver_profiles

theorem obstruction_bundle :
    CoherenceAuthority.obstructionFunctional
      CoherenceAuthority.sphereShadow = 1 :=
  CoherenceAuthority.obstruction_detects_sphere

theorem authority_bundle :
    CoherenceAuthority.FillerAuthority.observerClosed ≠
      .baseNative ∧
    CoherenceAuthority.FillerAuthority.freelyAdjoined ≠
      .baseNative ∧
    CoherenceAuthority.FillerAuthority.extensionNative ≠
      .baseNative := by
  exact ⟨CoherenceAuthority.observerClosed_ne_baseNative,
    CoherenceAuthority.freelyAdjoined_ne_baseNative,
    CoherenceAuthority.extensionNative_ne_baseNative⟩

theorem K7_higher_bundle :
    132 - 131 = 1 ∧
    330 - 131 - 199 = 0 ∧
    300 - 199 - 101 = 0 ∧
    120 - 101 - 19 = 0 ∧
    20 - 19 - 1 = 0 ∧
    1 - 1 = 0 :=
  K7HigherClient.contractible_betti_arithmetic

end EnvLean.Theory207Kernel

#print axioms EnvLean.Theory207Kernel.local_sphere_bundle
#print axioms EnvLean.Theory207Kernel.obstruction_bundle
#print axioms EnvLean.Theory207Kernel.authority_bundle
