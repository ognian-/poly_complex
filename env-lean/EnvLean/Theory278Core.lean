import Mathlib.Tactic

/-! Finite trace-fold kernels only. No infinite Haar, Mellin, native-solid,
Milnor or Chow claim is formalized by this file. -/
namespace Theory278
open Finset

theorem uniform_fiber_sum {A B : Type*} [Fintype A] [Fintype B] [DecidableEq B]
    (f : A → B) (m : ℕ)
    (h : ∀ b, (univ.filter (fun a => f a = b)).card = m)
    (g : B → ℝ) :
    (∑ a, g (f a)) = (m : ℝ) * ∑ b, g b := by
  classical
  calc
    (∑ a, g (f a)) = ∑ b, ∑ a ∈ univ.filter (fun a => f a = b), g b :=
      (sum_fiberwise' univ f g).symm
    _ = ∑ b, (m : ℝ) * g b := by
      apply sum_congr rfl
      intro b hb
      simp [h b]
    _ = (m : ℝ) * ∑ b, g b := (mul_sum _ _ _).symm

theorem uniform_fiber_average {A B : Type*} [Fintype A] [Fintype B] [DecidableEq B]
    [Nonempty B] (f : A → B) (m : ℕ) (hm : m ≠ 0)
    (h : ∀ b, (univ.filter (fun a => f a = b)).card = m)
    (g : B → ℝ) :
    (∑ a, g (f a)) / Fintype.card A = (∑ b, g b) / Fintype.card B := by
  classical
  have hc : (Fintype.card A : ℝ) = (m : ℝ) * Fintype.card B := by
    simpa using uniform_fiber_sum f m h (fun _ => 1)
  rw [uniform_fiber_sum f m h g, hc]
  have hm' : (m : ℝ) ≠ 0 := by exact_mod_cast hm
  field_simp

theorem missing_fiber_separates_average {A B : Type*} [Fintype A] [Fintype B]
    [Nonempty B] (f : A → B) (b : B) (h : ∀ a, f a ≠ b) :
    ∃ g : B → ℝ,
      (∑ a, g (f a)) / Fintype.card A ≠ (∑ y, g y) / Fintype.card B := by
  classical
  refine ⟨fun y => if y = b then 1 else 0, ?_⟩
  have hc : (Fintype.card B : ℝ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  simp [h, Ne.symm hc]

#print axioms uniform_fiber_sum
#print axioms uniform_fiber_average
#print axioms missing_fiber_separates_average
end Theory278
