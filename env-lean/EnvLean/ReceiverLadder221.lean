import Mathlib

set_option linter.style.header false

/-! # Formal/native receiver and torsion firewalls for Theory221 -/

namespace EnvLean.ReceiverLadder221

inductive ReceiverRung where
  | carrier | rootedOperad | finitePositive | markovAdjoint
  | fullPlanar | standardInvariant | symmetricEnvelope
  deriving DecidableEq, Repr

def receiverLadder : List ReceiverRung :=
  [.carrier, .rootedOperad, .finitePositive, .markovAdjoint,
   .fullPlanar, .standardInvariant, .symmetricEnvelope]

theorem receiver_ladder_has_seven_rungs : receiverLadder.length = 7 := rfl

structure ReceiverCertificate where
  carrier : Bool
  rootedOperad : Bool
  finitePositive : Bool
  markovAdjoint : Bool
  fullPlanar : Bool
  symmetricEnvelope : Bool

def nativeFiniteCertificate : ReceiverCertificate :=
  ⟨true, true, true, false, false, false⟩

def standardReady (certificate : ReceiverCertificate) : Bool :=
  certificate.carrier && certificate.markovAdjoint &&
    certificate.fullPlanar && certificate.symmetricEnvelope

theorem native_finite_not_standard_ready :
    standardReady nativeFiniteCertificate = false := by decide

structure TorsionInputs where
  degreewiseDeterminants : Bool
  squareZeroDifferential : Bool
  determinantClass : Bool

def rotationDeterminantPacket : TorsionInputs := ⟨true, false, true⟩

def torsionReady (packet : TorsionInputs) : Bool :=
  packet.degreewiseDeterminants && packet.squareZeroDifferential && packet.determinantClass

theorem determinants_without_chain_are_not_torsion_ready :
    torsionReady rotationDeterminantPacket = false := by decide

def orbitCountProfile : List ℕ := [1, 2, 4, 10, 31]
theorem orbit_count_profile_length : orbitCountProfile.length = 5 := rfl

inductive Authority where
  | proposal | analogy | finiteExact | kernelChecked
  deriving DecidableEq, Repr

def automaticPromotion : Authority → Option Authority
  | _ => none

theorem finite_exact_does_not_auto_promote : automaticPromotion .finiteExact = none := rfl

end EnvLean.ReceiverLadder221

#print axioms EnvLean.ReceiverLadder221.receiver_ladder_has_seven_rungs
#print axioms EnvLean.ReceiverLadder221.native_finite_not_standard_ready
#print axioms EnvLean.ReceiverLadder221.determinants_without_chain_are_not_torsion_ready
#print axioms EnvLean.ReceiverLadder221.finite_exact_does_not_auto_promote
