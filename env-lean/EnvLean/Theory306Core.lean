import Mathlib

namespace Theory306

/-- A cokernel functional is a reusable obstruction to every correction,
not merely to the correction zero. Analytic differentiation is external. -/
theorem no_correction {V W : Type*} [AddCommGroup V] [Module ℚ V]
    [AddCommGroup W] [Module ℚ W] (J : V →ₗ[ℚ] W)
    (ell : W →ₗ[ℚ] ℚ) (r : W)
    (kills : ∀ v, ell (J v) = 0) (nonzero : ell r ≠ 0) :
    ¬ ∃ w, J w = -r := by
  rintro ⟨w, hw⟩
  have h := kills w
  rw [hw, map_neg] at h
  exact nonzero (neg_eq_zero.mp h)

/-- Embedding a constraint presentation with a left inverse preserves the
obstruction equation. No completeness of a syzygy resolution is asserted. -/
theorem correction_transport {V W Z : Type*} [AddCommGroup V] [Module ℚ V]
    [AddCommGroup W] [Module ℚ W] [AddCommGroup Z] [Module ℚ Z]
    (J : V →ₗ[ℚ] W) (L : W →ₗ[ℚ] Z) (Q : Z →ₗ[ℚ] W)
    (leftInverse : ∀ x, Q (L x) = x) (r : W) :
    (∃ w, L (J w) = -L r) ↔ (∃ w, J w = -r) := by
  constructor
  · rintro ⟨w, hw⟩
    refine ⟨w, ?_⟩
    have h := congrArg Q hw
    simpa only [map_neg, leftInverse] using h
  · rintro ⟨w, hw⟩
    exact ⟨w, by rw [hw, map_neg]⟩

def heisMul (g h : ℤ × ℤ × ℤ) : ℤ × ℤ × ℤ :=
  (g.1+h.1,g.2.1+h.2.1,g.2.2+h.2.2+g.1*h.2.1)
def swap (g : ℤ × ℤ × ℤ) : ℤ × ℤ × ℤ :=
  (g.2.1,g.1,g.1*g.2.1-g.2.2)

/-- The central correction is essential; swapping x,y alone is not a map. -/
theorem swap_mul (g h : ℤ × ℤ × ℤ) :
    swap (heisMul g h) = heisMul (swap g) (swap h) := by
  ext <;> dsimp [swap,heisMul] <;> ring
theorem swap_involution (g : ℤ × ℤ × ℤ) : swap (swap g) = g := by
  ext <;> dsimp [swap] <;> ring

#print axioms no_correction
#print axioms correction_transport
#print axioms swap_mul
#print axioms swap_involution
end Theory306
