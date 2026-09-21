import Mathlib

set_option linter.style.header false

/-! # Local-potential and certificate kernels for Theory222 -/

namespace EnvLean.MarkovObstruction222

theorem rectangle_zero_of_separable
    {P Q A : Type*} [AddCommGroup A]
    (d : P → Q → A) (cupWeight : P → A) (capWeight : Q → A)
    (h : ∀ p q, d p q = capWeight q - cupWeight p)
    (p₀ p₁ : P) (q₀ q₁ : Q) :
    d p₀ q₀ + d p₁ q₁ - d p₀ q₁ - d p₁ q₀ = 0 := by
  simp only [h]
  abel

theorem native_rectangle_value :
    (0 : ℤ) + (-1) - 0 - 0 = -1 := by norm_num

theorem no_weights_for_native_rectangle :
    ¬ ∃ cup₀ cup₁ cap₀ cap₁ : ℤ,
      cap₀ - cup₀ = 0 ∧ cap₁ - cup₁ = -1 ∧
      cap₁ - cup₀ = 0 ∧ cap₀ - cup₁ = 0 := by
  rintro ⟨cup₀, cup₁, cap₀, cap₁, h00, h11, h01, h10⟩
  omega

theorem no_solution_of_linear_certificate
    {ι X : Type*} [Fintype ι]
    (equation : ι → X → ℤ) (rhs coefficient : ι → ℤ)
    (lhsZero : ∀ x, ∑ i, coefficient i * equation i x = 0)
    (rhsOne : ∑ i, coefficient i * rhs i = 1) :
    ¬ ∃ x, ∀ i, equation i x = rhs i := by
  rintro ⟨x, hx⟩
  have hzero := lhsZero x
  have hone : (∑ i, coefficient i * equation i x) = 1 := by
    calc
      (∑ i, coefficient i * equation i x) = ∑ i, coefficient i * rhs i := by
        apply Finset.sum_congr rfl
        intro i _
        rw [hx i]
      _ = 1 := rhsOne
  omega

end EnvLean.MarkovObstruction222

#print axioms EnvLean.MarkovObstruction222.rectangle_zero_of_separable
#print axioms EnvLean.MarkovObstruction222.no_weights_for_native_rectangle
#print axioms EnvLean.MarkovObstruction222.no_solution_of_linear_certificate

