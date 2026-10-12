import Mathlib

/-! Retained retractions onto one image. This is a ring kernel only:
    actual geometric correspondences and their composition identities are
    external mathematical operands, not consequences of this formalization. -/
namespace Theory386RetainedRetractions
variable {R : Type*} [Ring R] (P Q : R)
variable (hP : P * P = P) (hQ : Q * Q = Q)
variable (hPQ : P * Q = Q) (hQP : Q * P = P)
include hP hQ hPQ hQP

theorem difference_square_zero : (P - Q) * (P - Q) = 0 := by
  simp only [sub_mul, mul_sub, hP, hQ, hPQ, hQP]
  abel

theorem transport_inverse_left :
    (1 + (P - Q)) * (1 - (P - Q)) = 1 := by
  calc
    _ = 1 - (P - Q) * (P - Q) := by noncomm_ring
    _ = 1 := by rw [difference_square_zero P Q hP hQ hPQ hQP]; simp

theorem transport_inverse_right :
    (1 - (P - Q)) * (1 + (P - Q)) = 1 := by
  calc
    _ = 1 - (P - Q) * (P - Q) := by noncomm_ring
    _ = 1 := by rw [difference_square_zero P Q hP hQ hPQ hQP]; simp

theorem transport_intertwines :
    (1 + (P - Q)) * P = Q * (1 + (P - Q)) := by
  simp only [add_mul, mul_add, sub_mul, mul_sub, one_mul, mul_one, hP, hQ, hQP]
  abel

theorem transport_conjugates :
    (1 + (P - Q)) * P * (1 - (P - Q)) = Q := by
  rw [transport_intertwines P Q hP hQ hPQ hQP, mul_assoc,
      transport_inverse_left P Q hP hQ hPQ hQP, mul_one]

#print axioms difference_square_zero
#print axioms transport_inverse_left
#print axioms transport_inverse_right
#print axioms transport_intertwines
#print axioms transport_conjugates
end Theory386RetainedRetractions
