import EnvLean.PlanarMellin216
import Mathlib

set_option linter.style.header false

/-! # Projection-complex trace, fold, and Mellin kernels -/

namespace EnvLean.ProjectionTrace217

open EnvLean.PlanarMellin216

noncomputable def positiveMass : ℝ := 1 - fussBeta

theorem positiveMass_eq_twoAlpha : positiveMass = 2 * fussAlpha := by
  unfold positiveMass
  have h := Euler_equals_negative_beta
  linarith

theorem masses_sum_one : fussBeta + positiveMass = 1 := by
  unfold positiveMass
  ring

theorem trace_Euler : positiveMass - 1 = -fussBeta := by
  unfold positiveMass
  ring

theorem projection_factor {R : Type*} [CommRing R] (p : R) (hp : p * p = p) :
    p * (p - 1) = 0 := by
  calc
    p * (p - 1) = p * p - p := by ring
    _ = 0 := by rw [hp]; ring

def colorFold (x y : ℚ) : ℚ := x + y

theorem colorFold_kernel (x : ℚ) : colorFold x (-x) = 0 := by
  simp [colorFold]

noncomputable def heatShape (zeroMass positiveMass t : ℝ) : ℝ :=
  zeroMass + positiveMass * Real.exp (-t)

theorem heat_at_zero (zeroMass positiveMass : ℝ)
    (h : zeroMass + positiveMass = 1) :
    heatShape zeroMass positiveMass 0 = 1 := by
  simp [heatShape, h]

theorem same_zero_different_positive_scale
    (zeroMass positiveMass : ℝ) (hp : positiveMass ≠ 0) :
    heatShape zeroMass positiveMass 1 ≠ heatShape zeroMass positiveMass 2 := by
  unfold heatShape
  intro h
  have he : Real.exp (-1 : ℝ) = Real.exp (-2 : ℝ) := by
    apply (mul_left_cancel₀ hp)
    linarith
  have impossible : (-1 : ℝ) = -2 := Real.exp_injective he
  norm_num at impossible

end EnvLean.ProjectionTrace217

#print axioms EnvLean.ProjectionTrace217.positiveMass_eq_twoAlpha
#print axioms EnvLean.ProjectionTrace217.masses_sum_one
#print axioms EnvLean.ProjectionTrace217.trace_Euler
#print axioms EnvLean.ProjectionTrace217.projection_factor
#print axioms EnvLean.ProjectionTrace217.colorFold_kernel
#print axioms EnvLean.ProjectionTrace217.heat_at_zero
#print axioms EnvLean.ProjectionTrace217.same_zero_different_positive_scale
