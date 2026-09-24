import Mathlib

/-! The algebraic cancellation behind a corrected graded section.

This proves a noncommutative-ring identity under explicit differential and
contraction equations. It does not assert that a supplied chain complex has
these data, nor formalize the whole Gaussian-elimination constructor.
-/
namespace EnvLean.Theory258SectionCorrection

variable {R : Type*} [Ring R]

theorem corrected_section_commutes (dC dD dK s i h e : R)
    (hinc : dC * i = i * dK)
    (hcontract : dK * h + h * dK = 1)
    (herror : dC * s - s * dD = i * e)
    (hcycle : dK * e + e * dD = 0) :
    dC * (s - i * h * e) = (s - i * h * e) * dD := by
  apply sub_eq_zero.mp
  have hd : dK * h = 1 - h * dK := eq_sub_of_add_eq hcontract
  calc
    dC * (s - i * h * e) - (s - i * h * e) * dD
        = (dC * s - s * dD) - (dC * i) * h * e + i * h * e * dD := by noncomm_ring
    _ = i * e - (i * dK) * h * e + i * h * e * dD := by rw [herror, hinc]
    _ = i * (e - (dK * h) * e + h * (e * dD)) := by noncomm_ring
    _ = i * (e - (1 - h * dK) * e + h * (e * dD)) := by rw [hd]
    _ = i * h * (dK * e + e * dD) := by noncomm_ring
    _ = 0 := by rw [hcycle, mul_zero]

theorem corrected_section_splits (q s i h e : R)
    (hqs : q * s = 1) (hqi : q * i = 0) :
    q * (s - i * h * e) = 1 := by
  calc
    q * (s - i * h * e) = q * s - (q * i) * h * e := by noncomm_ring
    _ = 1 := by rw [hqs, hqi]; simp

#print axioms corrected_section_commutes
#print axioms corrected_section_splits

end EnvLean.Theory258SectionCorrection
