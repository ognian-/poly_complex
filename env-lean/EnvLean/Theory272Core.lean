import Mathlib.Tactic.Ring

/-!
Reusable finite-difference kernels for an arbitrary quadratic over a
commutative ring. No Gamma function, contour, Abel limit, branch selection,
Chow group, geometric surface, or divisor multiplicity is formalized here.
-/
namespace Theory272

variable {R : Type*} [CommRing R]

def quadratic (a b c x : R) : R := a * x ^ 2 + b * x + c

theorem quadratic_first_difference (a b c x h : R) :
    quadratic a b c (x + h) - quadratic a b c (x - h) =
      4 * a * x * h + 2 * b * h := by
  unfold quadratic
  ring

theorem quadratic_central_difference (a b c x h : R) :
    quadratic a b c (x + h) - 2 * quadratic a b c x +
      quadratic a b c (x - h) = 2 * a * h ^ 2 := by
  unfold quadratic
  ring

theorem shifted_square_first_difference (a c d x h : R) :
    a * ((x + h + c) ^ 2 + d) - a * ((x - h + c) ^ 2 + d) =
      4 * a * h * (x + c) := by
  ring

theorem shifted_square_central_difference (a c d x h : R) :
    a * ((x + h + c) ^ 2 + d) - 2 * (a * ((x + c) ^ 2 + d)) +
      a * ((x - h + c) ^ 2 + d) = 2 * a * h ^ 2 := by
  ring

theorem nonzero_central_difference_prevents_three_equal_values
    (a b c x h : R) (hne : 2 * a * h ^ 2 ≠ 0) :
    ¬ (quadratic a b c (x + h) = quadratic a b c x ∧
       quadratic a b c (x - h) = quadratic a b c x) := by
  rintro ⟨hplus, hminus⟩
  apply hne
  have hid := quadratic_central_difference a b c x h
  rw [hplus, hminus] at hid
  calc
    2 * a * h ^ 2 = quadratic a b c x - 2 * quadratic a b c x +
        quadratic a b c x := hid.symm
    _ = 0 := by ring

#print axioms quadratic_first_difference
#print axioms quadratic_central_difference
#print axioms shifted_square_first_difference
#print axioms shifted_square_central_difference
#print axioms nonzero_central_difference_prevents_three_equal_values

end Theory272
