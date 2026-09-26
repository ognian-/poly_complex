import Mathlib

/-! Reusable finite kernels only. No analytic confluence, native-solid
comparison, global Hodge assertion or complete AC compiler is formalized. -/

namespace Theory280

def sheet (h : ℚ) : Matrix (Fin 3) (Fin 3) ℚ :=
  !![1, h, h^2; 0, 1, 2*h; 0, 0, 1]

theorem sheet_add (h k : ℚ) : sheet (h+k) = sheet h * sheet k := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [sheet, Matrix.mul_apply, Fin.sum_univ_succ] <;> ring

theorem sheet_zero : sheet 0 = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> norm_num [sheet, Matrix.one_apply]

theorem sheet_cubic_nilpotent (h : ℚ) : (sheet h - 1)^3 = 0 := by
  have hs : sheet h - 1 = !![0, h, h^2; 0, 0, 2*h; 0, 0, 0] := by
    ext i j
    fin_cases i <;> fin_cases j <;> norm_num [sheet, Matrix.sub_apply, Matrix.one_apply]
  rw [hs]
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [pow_succ, Matrix.mul_fin_three]

theorem sheet_second_response (h : ℚ) :
    (((sheet h - 1)^2 : Matrix (Fin 3) (Fin 3) ℚ) 0 2) = 2*h^2 := by
  have hs : sheet h - 1 = !![0, h, h^2; 0, 0, 2*h; 0, 0, 0] := by
    ext i j
    fin_cases i <;> fin_cases j <;> norm_num [sheet, Matrix.sub_apply, Matrix.one_apply]
  rw [hs]
  norm_num [pow_two, Matrix.mul_fin_three]
  change h*(2*h) = 2*(h*h)
  ring

theorem paid_conjugation_transport {G H : Type*} [Group G] [Group H]
    (φ : G →* H) (g r : G) : φ (g*r*g⁻¹) = φ g * φ r * (φ g)⁻¹ := by
  simp

theorem finite_geometric_inverse {R : Type*} [CommRing R] (x : R) (n : ℕ) :
    (1-x) * (∑ j ∈ Finset.range n, x^j) = 1-x^n := by
  induction n with
  | zero => simp
  | succ n ih =>
      rw [Finset.sum_range_succ, mul_add, ih, pow_succ]
      ring

#print axioms sheet_add
#print axioms sheet_cubic_nilpotent
#print axioms finite_geometric_inverse

end Theory280
