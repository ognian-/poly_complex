import Mathlib

/-!
Residue syntax for EML with the cubic and its inverse over F3.
The compatible interpretation of real inverse terms in Z3 is a separate
written theorem, not formalized by this finite-field file.
-/

namespace Theory382InverseEMLResidue

inductive Term (n : ℕ) where
  | var : Fin n → Term n
  | one : Term n
  | add : Term n → Term n → Term n
  | neg : Term n → Term n
  | cubic : Term n → Term n
  | inverseCubic : Term n → Term n

def eval {n : ℕ} : Term n → (Fin n → ZMod 3) → ZMod 3
  | .var i, x => x i
  | .one, _ => 1
  | .add s t, x => eval s x + eval t x
  | .neg t, x => -eval t x
  | .cubic t, x => (eval t x)^3 + eval t x + 1
  | .inverseCubic t, x => 2 * eval t x + 1

theorem cubic_mod_three (x : ZMod 3) : x^3 + x + 1 = 2*x + 1 := by
  fin_cases x <;> decide

theorem inverse_cubic_mod_three (x : ZMod 3) :
    (2*x + 1)^3 + (2*x + 1) + 1 = x := by
  rw [cubic_mod_three]
  have h : (3 : ZMod 3) = 0 := by decide
  linear_combination (x + 1) * h

theorem every_term_affine {n : ℕ} (t : Term n) :
    ∃ (c : ZMod 3) (a : Fin n → ZMod 3),
      ∀ x, eval t x = c + ∑ i, a i * x i := by
  induction t with
  | var i =>
      refine ⟨0, fun j => if j = i then 1 else 0, ?_⟩
      intro x
      simp [eval]
  | one =>
      exact ⟨1, fun _ => 0, by intro x; simp [eval]⟩
  | add s t hs ht =>
      obtain ⟨cs, a, ha⟩ := hs
      obtain ⟨ct, b, hb⟩ := ht
      refine ⟨cs + ct, fun i => a i + b i, ?_⟩
      intro x
      simp only [eval, ha, hb, add_mul, Finset.sum_add_distrib]
      ring
  | neg t ht =>
      obtain ⟨c, a, ha⟩ := ht
      refine ⟨-c, fun i => -a i, ?_⟩
      intro x
      simp only [eval, ha, neg_mul, Finset.sum_neg_distrib]
      ring
  | cubic t ht =>
      obtain ⟨c, a, ha⟩ := ht
      refine ⟨2*c + 1, fun i => 2*a i, ?_⟩
      intro x
      simp only [eval, cubic_mod_three, ha, mul_add, Finset.mul_sum, ← mul_assoc]
      ring
  | inverseCubic t ht =>
      obtain ⟨c, a, ha⟩ := ht
      refine ⟨2*c + 1, fun i => 2*a i, ?_⟩
      intro x
      simp only [eval, ha, mul_add, Finset.mul_sum, ← mul_assoc]
      ring

def corner (x y : ZMod 3) : Fin 2 → ZMod 3 := ![x, y]

theorem binary_mixed_difference (t : Term 2) :
    eval t (corner 0 0) + eval t (corner 1 1) =
      eval t (corner 1 0) + eval t (corner 0 1) := by
  obtain ⟨c, a, ha⟩ := every_term_affine t
  simp only [ha, Fin.sum_univ_two, corner, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val_fin_one, mul_zero, mul_one, add_zero]
  ring

theorem multiplication_not_in_residue_signature :
    ¬ ∃ t : Term 2, ∀ x : Fin 2 → ZMod 3, eval t x = x 0 * x 1 := by
  rintro ⟨t, h⟩
  have hc := binary_mixed_difference t
  simp [h, corner] at hc

#print axioms cubic_mod_three
#print axioms inverse_cubic_mod_three
#print axioms every_term_affine
#print axioms binary_mixed_difference
#print axioms multiplication_not_in_residue_signature

end Theory382InverseEMLResidue
