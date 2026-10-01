import Mathlib

/- Reusable algebra only. No formal assertion of native cell membership,
   Smith profiles, heat domains, asymptotic estimates or benchmark gates. -/
namespace Theory344

theorem section_defect_composition {R E F : Type*} [CommRing R]
    [AddCommGroup E] [AddCommGroup F] [Module R E] [Module R F]
    (T U : E →ₗ[R] E) (P Q : F →ₗ[R] F) (S₀ S₁ S₂ : F →ₗ[R] E) (y : F) :
    U (T (S₀ y)) - S₂ (Q (P y)) =
      U (T (S₀ y) - S₁ (P y)) + (U (S₁ (P y)) - S₂ (Q (P y))) := by
  rw [map_sub]
  abel

theorem section_defect_lands_in_kernel {R E F : Type*} [CommRing R]
    [AddCommGroup E] [AddCommGroup F] [Module R E] [Module R F]
    (D₀ D₁ : E →ₗ[R] F) (T : E →ₗ[R] E) (P : F →ₗ[R] F)
    (S₀ S₁ : F →ₗ[R] E) (y : F)
    (hc : ∀ v, D₁ (T v) = P (D₀ v))
    (hs₀ : D₀ (S₀ y) = y) (hs₁ : D₁ (S₁ (P y)) = P y) :
    D₁ (T (S₀ y) - S₁ (P y)) = 0 := by
  rw [map_sub, hc, hs₀, hs₁, sub_self]

theorem section_gauge_law {R E F : Type*} [CommRing R]
    [AddCommGroup E] [AddCommGroup F] [Module R E] [Module R F]
    (T : E →ₗ[R] E) (P : F →ₗ[R] F)
    (S₀ S₁ H₀ H₁ : F →ₗ[R] E) (y : F) :
    T (S₀ y + H₀ y) - (S₁ (P y) + H₁ (P y)) =
      (T (S₀ y) - S₁ (P y)) + (T (H₀ y) - H₁ (P y)) := by
  rw [map_add]
  abel

theorem incompatible_parallel_sections {R : Type*} [Zero R] (k h : R)
    (hh : h ≠ 0) : ¬ (k = 0 ∧ k = h) := by
  rintro ⟨h₀, h₁⟩
  apply hh
  exact h₁.symm.trans h₀

theorem metric_shifted_wall (c ε : ℝ) (hc : c ≠ 0) :
    (1 + (c^2)⁻¹ * (ε - 1)) * c^2 = ε + c^2 - 1 := by
  field_simp
  ring

#print axioms section_defect_composition
#print axioms section_defect_lands_in_kernel
#print axioms section_gauge_law
#print axioms incompatible_parallel_sections
#print axioms metric_shifted_wall
end Theory344
