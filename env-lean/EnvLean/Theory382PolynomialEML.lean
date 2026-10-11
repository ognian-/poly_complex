import Mathlib

/-!
The division-free polynomial signature of EML, reduced modulo two.
This file has no inverse-cubic constructor. It does not prove an obstruction
for the inverse-enriched original EML signature or for arbitrary real encoders.
-/

namespace Theory382PolynomialEML

inductive Term (n : ℕ) where
  | var : Fin n → Term n
  | one : Term n
  | add : Term n → Term n → Term n
  | neg : Term n → Term n
  | cubic : Term n → Term n

def eval {n : ℕ} : Term n → (Fin n → ZMod 2) → ZMod 2
  | .var i, x => x i
  | .one, _ => 1
  | .add s t, x => eval s x + eval t x
  | .neg t, x => -eval t x
  | .cubic t, x => (eval t x)^3 + eval t x + 1

theorem cubic_mod_two (x : ZMod 2) : x^3 + x + 1 = 1 := by
  fin_cases x <;> decide

theorem every_term_affine {n : ℕ} (t : Term n) :
    ∃ (c : ZMod 2) (a : Fin n → ZMod 2),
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
  | cubic t _ =>
      refine ⟨1, fun _ => 0, ?_⟩
      intro x
      simp [eval, cubic_mod_two]

def corner (x y : ZMod 2) : Fin 2 → ZMod 2 := ![x, y]

theorem binary_mixed_difference (t : Term 2) :
    eval t (corner 0 0) + eval t (corner 1 1) =
      eval t (corner 1 0) + eval t (corner 0 1) := by
  obtain ⟨c, a, ha⟩ := every_term_affine t
  simp only [ha, Fin.sum_univ_two, corner, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val_fin_one, mul_zero, mul_one, add_zero]
  ring

theorem multiplication_not_in_signature :
    ¬ ∃ t : Term 2, ∀ x : Fin 2 → ZMod 2, eval t x = x 0 * x 1 := by
  rintro ⟨t, h⟩
  have hc := binary_mixed_difference t
  simp [h, corner] at hc

#print axioms cubic_mod_two
#print axioms every_term_affine
#print axioms binary_mixed_difference
#print axioms multiplication_not_in_signature

end Theory382PolynomialEML
