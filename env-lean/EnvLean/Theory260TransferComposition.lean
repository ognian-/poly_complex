import Mathlib

/-! Stable noncommutative algebra behind cohomology transfer.
Maps of different types may be represented by blocks in a common endomorphism
ring. This file proves the identities, not existence of a graph contraction,
a finite receiver implementation, or a derived-category equivalence. -/
namespace EnvLean.Theory260TransferComposition

variable {R : Type*} [Ring R]

theorem transfer_composes (pD G iB pB F iA d h : R)
    (hcontract : 1 - iB * pB = d * h + h * d)
    (hleft : pD * G * d = 0)
    (hright : d * F * iA = 0) :
    (pD * G * iB) * (pB * F * iA) = pD * (G * F) * iA := by
  apply sub_eq_zero.mp
  calc
    (pD * G * iB) * (pB * F * iA) - pD * (G * F) * iA
        = -(pD * G * (1 - iB * pB) * F * iA) := by noncomm_ring
    _ = -(pD * G * (d * h + h * d) * F * iA) := by rw [hcontract]
    _ = -((pD * G * d) * h * F * iA + pD * G * h * (d * F * iA)) := by noncomm_ring
    _ = 0 := by rw [hleft, hright]; simp

theorem transfer_homotopic (p F G i dB dA K : R)
    (hdiff : F - G = dB * K + K * dA)
    (hp : p * dB = 0) (hi : dA * i = 0) :
    p * F * i = p * G * i := by
  apply sub_eq_zero.mp
  calc
    p * F * i - p * G * i = p * (F - G) * i := by noncomm_ring
    _ = p * (dB * K + K * dA) * i := by rw [hdiff]
    _ = (p * dB) * K * i + p * K * (dA * i) := by noncomm_ring
    _ = 0 := by rw [hp, hi]; simp

#print axioms transfer_composes
#print axioms transfer_homotopic

end EnvLean.Theory260TransferComposition
