import Mathlib

/-! Stable algebraic kernels only. No Hodge, analytic contour, full ETP,
geometric cycle realization or native conormal nonvanishing claim is formalized. -/
namespace Theory290

theorem projector_kills_fixed {K V W : Type*} [Field K]
    [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]
    (e : V →ₗ[K] W) (eta : V →ₗ[K] V) (z : V) (a : K)
    (ha : a ≠ 1) (fixed : eta z = z) (character : e (eta z) = a • e z) :
    e z = 0 := by
  rw [fixed] at character
  have h : (a - 1) • e z = 0 := by
    rw [sub_smul, one_smul, ← character, sub_self]
  exact (smul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr ha)

theorem linear_vanishes_on_generators {K V W : Type*} [Field K]
    [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]
    (f : V →ₗ[K] W) (S : Set V) (generates : Submodule.span K S = ⊤)
    (zero_on : ∀ x ∈ S, f x = 0) : f = 0 := by
  have hs : Submodule.span K S ≤ LinearMap.ker f := by
    apply Submodule.span_le.mpr
    intro x hx
    exact zero_on x hx
  rw [generates] at hs
  ext x
  exact hs (Submodule.mem_top : x ∈ (⊤ : Submodule K V))

/-- The algebraic end of the mixed-associativity obstruction. The geometric
or native argument must separately establish the generation and zero laws. -/
theorem bilinear_vanishes_on_generators {K V W : Type*} [Field K]
    [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]
    (mu : V →ₗ[K] V →ₗ[K] W) (S : Set V)
    (generates : Submodule.span K S = ⊤)
    (zero_on : ∀ x ∈ S, ∀ y, mu x y = 0) : mu = 0 := by
  apply linear_vanishes_on_generators mu S generates
  intro x hx
  ext y
  exact zero_on x hx y

/-- Coherent adjacent transfers add their signed residuals. This proves no
analytic convergence hypotheses; it is the reusable boundary arithmetic. -/
theorem transfer_composition {A : Type*} [AddCommGroup A]
    (a b c r s : A) (hab : b - a = r) (hbc : c - b = s) : c - a = r + s := by
  rw [← hab, ← hbc]
  abel

#print axioms projector_kills_fixed
#print axioms linear_vanishes_on_generators
#print axioms bilinear_vanishes_on_generators
#print axioms transfer_composition
end Theory290
