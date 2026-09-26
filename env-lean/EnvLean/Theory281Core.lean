import Mathlib

/-! Reusable finite algebra/resource kernels; not analytic or geometric proofs. -/
namespace Theory281

theorem involution_boundary_square {R : Type*} [Ring R] (s : R)
    (hs : s*s = 1) : (1-s)*(1-s) = 2*(1-s) := by
  calc
    (1-s)*(1-s) = 1-s-s+s*s := by noncomm_ring
    _ = 2*(1-s) := by rw [hs]; noncomm_ring

theorem commuting_laplacian {R : Type*} [Ring R] (s q : R)
    (hs : s*s = 1) (hq : (1-s)*q = q*(1-s)) :
    (1-s)*q*(1-s) = 2*q*(1-s) := by
  rw [hq, mul_assoc, involution_boundary_square s hs]
  noncomm_ring

def sheet (h : ℚ) : Matrix (Fin 3) (Fin 3) ℚ :=
  !![1,h,h^2/2; 0,1,h; 0,0,1]

theorem newton_sheet_add (h k : ℚ) : sheet (h+k) = sheet h * sheet k := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [sheet, Matrix.mul_apply, Fin.sum_univ_succ] <;> ring

theorem dominating_certificate_preserves_caps
    (a b w a' b' w' A B W : ℕ)
    (ha : a' ≤ a) (hb : b' ≤ b) (hw : w' ≤ w)
    (hA : a ≤ A) (hB : b ≤ B) (hW : w ≤ W) :
    a' ≤ A ∧ b' ≤ B ∧ w' ≤ W := by omega

#print axioms involution_boundary_square
#print axioms commuting_laplacian
#print axioms newton_sheet_add
#print axioms dominating_certificate_preserves_caps
end Theory281
