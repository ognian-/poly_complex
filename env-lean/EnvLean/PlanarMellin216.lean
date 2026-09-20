import Mathlib

set_option linter.style.header false

/-! # Exact planar trace skeleton and finite Mellin moments -/

namespace EnvLean.PlanarMellin216

noncomputable def sqrtFive : ℝ := Real.sqrt 5
noncomputable def fussAlpha : ℝ := (5 - sqrtFive) / 10
noncomputable def fussBeta : ℝ := sqrtFive / 5

theorem sqrtFive_sq : sqrtFive ^ 2 = 5 := by
  rw [sqrtFive, sq]
  exact Real.mul_self_sqrt (by norm_num)

theorem alpha_minimal_polynomial :
    5 * fussAlpha ^ 2 - 5 * fussAlpha + 1 = 0 := by
  rw [fussAlpha, sqrtFive]
  have h : (Real.sqrt 5) ^ 2 = (5 : ℝ) := by
    rw [sq]
    exact Real.mul_self_sqrt (by norm_num)
  nlinarith

theorem beta_square : fussBeta ^ 2 = (1 : ℝ) / 5 := by
  rw [fussBeta, sqrtFive]
  have h : (Real.sqrt 5) ^ 2 = (5 : ℝ) := by
    rw [sq]
    exact Real.mul_self_sqrt (by norm_num)
  nlinarith

theorem beta_positive : 0 < fussBeta := by
  simp [fussBeta, sqrtFive]

theorem Euler_equals_negative_beta : 2 * fussAlpha - 1 = -fussBeta := by
  unfold fussAlpha fussBeta
  ring

def reducedMoment (mass location : ℚ) (s : ℕ) : ℚ := mass / location ^ s

theorem pointed_moments :
    [reducedMoment (1/2) 4 0, reducedMoment (1/2) 4 1,
     reducedMoment (1/2) 4 2, reducedMoment (1/2) 4 3] =
      [1/2, 1/8, 1/32, 1/128] := by
  norm_num [reducedMoment]

theorem tl3_moments :
    [reducedMoment (1/2) 3 0, reducedMoment (1/2) 3 1,
     reducedMoment (1/2) 3 2, reducedMoment (1/2) 3 3] =
      [1/2, 1/6, 1/18, 1/54] := by
  norm_num [reducedMoment]

theorem same_zero_different_first_moment :
    (1 / 2 : ℚ) = 1 / 2 ∧ reducedMoment (1/2) 4 1 ≠ reducedMoment (1/2) 3 1 := by
  norm_num [reducedMoment]

end EnvLean.PlanarMellin216

#print axioms EnvLean.PlanarMellin216.sqrtFive_sq
#print axioms EnvLean.PlanarMellin216.alpha_minimal_polynomial
#print axioms EnvLean.PlanarMellin216.beta_square
#print axioms EnvLean.PlanarMellin216.beta_positive
#print axioms EnvLean.PlanarMellin216.Euler_equals_negative_beta
#print axioms EnvLean.PlanarMellin216.pointed_moments
#print axioms EnvLean.PlanarMellin216.tl3_moments
#print axioms EnvLean.PlanarMellin216.same_zero_different_first_moment
