import Mathlib

set_option linter.style.header false

/-!
# Typed numerical coordinates for receiver-relative higher coherence

The coordinate records keep carrier, coefficients, normalization, registry,
dependence, and authority separate.  Equality of raw value lists alone is not
a semantic identification.
-/

namespace EnvLean.TypedHigherCoordinate

inductive ClaimAuthority where
  | formalized
  | reconstructedExact
  | numerical
  | sourceAuthorized
  deriving DecidableEq, Repr

inductive Dependence where
  | intrinsic
  | receiverRelative
  | basisDependent
  | normalizationDependent
  | hostileControl
  deriving DecidableEq, Repr

structure Coordinate where
  coordinateType : String
  carrier : String
  coefficient : String
  axes : List String
  values : List Int
  normalization : String
  registryVersion : String
  dependence : Dependence
  authority : ClaimAuthority
  deriving DecidableEq, Repr

def GuardCompatible (left right : Coordinate) : Prop :=
  left.coordinateType = right.coordinateType ∧
  left.carrier = right.carrier ∧
  left.coefficient = right.coefficient ∧
  left.axes = right.axes ∧
  left.normalization = right.normalization ∧
  left.registryVersion = right.registryVersion

def TypedEqual (left right : Coordinate) : Prop :=
  GuardCompatible left right ∧ left.values = right.values

theorem typedEqual_values {left right : Coordinate}
    (equality : TypedEqual left right) : left.values = right.values :=
  equality.2

theorem typedEqual_registry {left right : Coordinate}
    (equality : TypedEqual left right) :
    left.registryVersion = right.registryVersion :=
  equality.1.2.2.2.2.2

theorem raw_values_do_not_determine_guards :
    ∃ left right : Coordinate,
      left.values = right.values ∧ ¬ GuardCompatible left right := by
  let left : Coordinate :=
    { coordinateType := "FaceVector"
      carrier := "K7"
      coefficient := "Z"
      axes := ["dimension"]
      values := [132, 330, 300, 120, 20, 1]
      normalization := "closed faces"
      registryVersion := "v1"
      dependence := .intrinsic
      authority := .reconstructedExact }
  let right : Coordinate :=
    { left with carrier := "unrelated carrier", registryVersion := "v2" }
  refine ⟨left, right, rfl, ?_⟩
  simp [GuardCompatible, left, right]

structure ReceiverProfile where
  kernelRank : Nat
  imageRank : Nat
  registryVersion : String
  deriving DecidableEq, Repr

def ReceiverProfile.residualRank (profile : ReceiverProfile) : Nat :=
  profile.kernelRank - profile.imageRank

theorem residual_monotone_under_added_boundaries
    {kernel oldImage newImage : Nat} (growth : oldImage ≤ newImage) :
    kernel - newImage ≤ kernel - oldImage := by
  omega

theorem cube_receiver_residual : 435 - 421 = 14 := by norm_num

theorem theta_receiver_residual : 435 - 434 = 1 := by norm_num

theorem free_planar_completion_residual : 435 - 435 = 0 := by norm_num

theorem receiver_version_changes_coordinate :
    let cube : ReceiverProfile := ⟨435, 421, "commuting-cubes-v1"⟩
    let theta : ReceiverProfile := ⟨435, 434, "directed-theta-v1"⟩
    cube.residualRank = 14 ∧ theta.residualRank = 1 ∧ cube ≠ theta := by
  decide

end EnvLean.TypedHigherCoordinate

#print axioms EnvLean.TypedHigherCoordinate.raw_values_do_not_determine_guards
#print axioms EnvLean.TypedHigherCoordinate.residual_monotone_under_added_boundaries
#print axioms EnvLean.TypedHigherCoordinate.receiver_version_changes_coordinate
