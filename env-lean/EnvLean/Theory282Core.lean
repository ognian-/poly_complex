import Mathlib

/-! Four reusable finite algebra/order kernels. These do not formalize
free-group length inequalities, native compiler soundness, contour analysis,
spectral functional calculus, or a global AC theorem. -/

namespace Theory282

theorem matrix_gram_determinant {R : Type*} [CommRing R] (u c : R) :
    Matrix.det (!![u^2, c*u; c*u, u^2+c^2] : Matrix (Fin 2) (Fin 2) R) = u^4 := by
  simp only [Matrix.det_fin_two, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one]
  ring

theorem strict_dominance_through_lower_bound {I : Type*}
    (d b actual : I → ℕ)
    (hdb : ∀ i, d i ≤ b i) (hba : ∀ i, b i ≤ actual i)
    (strict : ∃ i, d i < b i) :
    (∀ i, d i ≤ actual i) ∧ (∃ i, d i < actual i) := by
  constructor
  · intro i
    exact (hdb i).trans (hba i)
  · obtain ⟨i, hi⟩ := strict
    exact ⟨i, hi.trans_le (hba i)⟩

theorem certified_cap_rejection {I : Type*} (b actual caps : I → ℕ)
    (hba : ∀ i, b i ≤ actual i) (violation : ∃ i, caps i < b i) :
    ¬ (∀ i, actual i ≤ caps i) := by
  intro fits
  obtain ⟨i, hi⟩ := violation
  exact (Nat.not_lt_of_ge ((hba i).trans (fits i))) hi

def jetMul {R : Type*} [Semiring R] (a b : R × R × R) : R × R × R :=
  (a.1*b.1, a.1*b.2.1+a.2.1*b.1,
   a.1*b.2.2+a.2.1*b.2.1+a.2.2*b.1)

theorem cubic_pinch_jet {K : Type*} [Field K] [CharZero K] (g L z : K) :
    jetMul
      (jetMul (jetMul (1, -g, (g^2+z)/2) (1, -g, (g^2+z)/2))
        (1, -g, (g^2+z)/2))
      (1, -L, L^2/2) =
    (1, -(L+3*g), ((L+3*g)^2+3*z)/2) := by
  ext <;> simp [jetMul] <;> ring

#print axioms matrix_gram_determinant
#print axioms strict_dominance_through_lower_bound
#print axioms certified_cap_rejection
#print axioms cubic_pinch_jet

end Theory282
