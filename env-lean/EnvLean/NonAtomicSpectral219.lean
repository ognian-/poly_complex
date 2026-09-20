import Mathlib

set_option linter.style.header false

/-! # Exact rational shadows of the non-atomic spectral client -/

namespace EnvLean.NonAtomicSpectral219

def zeroMass : ℚ := 1 / 6
def positiveMass : ℚ := 5 / 6
def firstMoment : ℚ := 5 / 4
def secondMoment : ℚ := 35 / 18

theorem total_mass_one : zeroMass + positiveMass = 1 := by norm_num [zeroMass, positiveMass]
theorem first_moment_exact : firstMoment = (5 / 6 : ℚ) * (3 / 2) := by
  norm_num [firstMoment]
theorem second_moment_exact : secondMoment = (5 / 6 : ℚ) * (7 / 3) := by
  norm_num [secondMoment]

def midpointBound (N : ℚ) : ℚ := 5 / (24 * N)

theorem midpoint_bound_positive {N : ℚ} (hN : 0 < N) : 0 < midpointBound N := by
  simp [midpointBound, hN]

theorem midpoint_bound_halves (N : ℚ) :
    midpointBound (2 * N) = midpointBound N / 2 := by
  unfold midpointBound
  by_cases hN : N = 0
  · simp [hN]
  · field_simp [hN]

theorem atomic_control_first_moment_differs : (5 / 3 : ℚ) ≠ firstMoment := by
  norm_num [firstMoment]

end EnvLean.NonAtomicSpectral219

#print axioms EnvLean.NonAtomicSpectral219.total_mass_one
#print axioms EnvLean.NonAtomicSpectral219.first_moment_exact
#print axioms EnvLean.NonAtomicSpectral219.midpoint_bound_positive
#print axioms EnvLean.NonAtomicSpectral219.midpoint_bound_halves
#print axioms EnvLean.NonAtomicSpectral219.atomic_control_first_moment_differs
