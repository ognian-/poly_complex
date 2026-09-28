import Mathlib

namespace Theory303

/-- Nilpotence kills an idempotent in any monoid with zero.  This checks the
final algebraic inference, not the geometric nilpotence premise. -/
theorem idempotent_nilpotent_zero {R : Type*} [MonoidWithZero R]
    (x : R) (hx : x * x = x) (hn : ∃ n : ℕ, x ^ n = 0) : x = 0 := by
  have hp : ∀ n : ℕ, x ^ (n + 1) = x := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      calc
        x ^ (n + 1 + 1) = x ^ (n + 1) * x := pow_succ x (n + 1)
        _ = x := by rw [ih, hx]
  obtain ⟨n, hn⟩ := hn
  cases n with
  | zero =>
    have hzero : (1 : R) = 0 := by simpa using hn
    calc
      x = x * 1 := by simp
      _ = x * 0 := by rw [hzero]
      _ = 0 := by simp
  | succ n => exact (hp n).symm.trans hn

/-- A calibrated cycle/dual-cycle pair produces a projector.  Geometric
correspondences and their Gram normalization are separate prerequisites. -/
theorem split_matrix_projector {n m : Type*}
    [Fintype n] [Fintype m] [DecidableEq n] [DecidableEq m]
    (A : Matrix n m ℚ) (B : Matrix m n ℚ) (h : B * A = 1) :
    (A * B) * (A * B) = A * B := by
  calc
    (A * B) * (A * B) = A * (B * A) * B := by
      simp only [Matrix.mul_assoc]
    _ = A * B := by rw [h]; simp

/-- Scalar relation between the independently proved native curvature and
averaging-defect coefficients; not a commutative model of the native algebra. -/
theorem curvature_defect_coefficient (u r : ℚ) (hu : u ≠ 0) :
    -r / u = u * (-r / u ^ 2) := by
  field_simp

/-- The exact numerator controlling the equal-stiffness pole-gap derivative.
Positivity, differentiation and global optimality are written prerequisites. -/
theorem equal_stiffness_stationary_numerator (m e : ℝ) :
    (1 + (m - 1) * e) * (1 + m * e) -
      e * ((m - 1) * (1 + m * e) + m * (1 + (m - 1) * e)) =
      1 - m * (m - 1) * e ^ 2 := by ring

#print axioms idempotent_nilpotent_zero
#print axioms split_matrix_projector
#print axioms curvature_defect_coefficient
#print axioms equal_stiffness_stationary_numerator
end Theory303
