import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.Module.Submodule.EqLocus

/-
The reusable algebraic kernel only. The concrete81-dimensional rank receipts,
the original marked receiver, and analytic/geometric claims are not formalized
by this file.
-/
namespace Theory401

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

theorem fixed_on_one_step_span
    (L P : V →ₗ[K] V) (s : Set V)
    (fixed : ∀ x ∈ s, P x = x)
    (commutes : ∀ x, P (L x) = L (P x))
    (spans : Submodule.span K (s ∪ L '' s) = ⊤) :
    P = LinearMap.id := by
  have all_fixed : ∀ x ∈ s ∪ L '' s, P x = x := by
    intro x hx
    rcases hx with hx | ⟨y, hy, rfl⟩
    · exact fixed x hx
    · rw [commutes, fixed y hy]
  have contains : Submodule.span K (s ∪ L '' s) ≤
      LinearMap.eqLocus P LinearMap.id := by
    apply Submodule.span_le.mpr
    intro x hx
    exact all_fixed x hx
  apply LinearMap.ext
  intro x
  have hx : x ∈ Submodule.span K (s ∪ L '' s) := by
    rw [spans]
    trivial
  exact contains hx

theorem commuting_projection_with_spanning_range_is_identity
    (L P : V →ₗ[K] V) (s : Set V)
    (idempotent : ∀ x, P (P x) = P x)
    (contains : s ⊆ LinearMap.range P)
    (commutes : ∀ x, P (L x) = L (P x))
    (spans : Submodule.span K (s ∪ L '' s) = ⊤) :
    P = LinearMap.id := by
  apply fixed_on_one_step_span L P s _ commutes spans
  intro x hx
  obtain ⟨y, rfl⟩ := contains hx
  exact idempotent y

#print axioms fixed_on_one_step_span
#print axioms commuting_projection_with_spanning_range_is_identity

end Theory401
