import Mathlib

/-! Stable transport and obstruction kernels. These do not formalize P²,
geometric Thom classes, analytic Hodge theory, or measured spectral calculus.
Their mathematical instances and remaining guards are in the campaign proofs. -/
namespace Theory317

theorem split_matrix_projection_idempotent
    {R m n : Type*} [Semiring R] [Fintype m] [Fintype n] [DecidableEq n]
    (u : Matrix m n R) (v : Matrix n m R) (h : v * u = 1) :
    (u * v) * (u * v) = u * v := by
  calc
    (u * v) * (u * v) = u * ((v * u) * v) := by simp only [Matrix.mul_assoc]
    _ = u * v := by rw [h]; simp

theorem gauge_transition_cocycle {G : Type*} [Group G] (a b c : G) :
    (c * b⁻¹) * (b * a⁻¹) = c * a⁻¹ := by
  simp [mul_assoc]

theorem hermitian_metric_transport_composes
    {R : Type*} [Ring R] [StarRing R] (a b hi hj hk : R)
    (hij : hi = star a * hj * a) (hjk : hj = star b * hk * b) :
    hi = star (b * a) * hk * (b * a) := by
  rw [hij, hjk, star_mul]
  noncomm_ring

theorem nonzero_period_excludes_exact_pullback
    {k A B C D : Type*} [Field k]
    [AddCommGroup A] [Module k A] [AddCommGroup B] [Module k B]
    [AddCommGroup C] [Module k C] [AddCommGroup D] [Module k D]
    (dA : A →ₗ[k] B) (dC : C →ₗ[k] D)
    (f : B →ₗ[k] D) (g : A →ₗ[k] C) (period : D →ₗ[k] k)
    (commutes : ∀ a, f (dA a) = dC (g a))
    (stokes : ∀ c, period (dC c) = 0)
    (alpha : D) (nonzero : period alpha ≠ 0) (a : A) (b : C) :
    alpha ≠ f (dA a) + dC b := by
  intro equality
  apply nonzero
  rw [equality, map_add, commutes, stokes, stokes, add_zero]

#print axioms split_matrix_projection_idempotent
#print axioms gauge_transition_cocycle
#print axioms hermitian_metric_transport_composes
#print axioms nonzero_period_excludes_exact_pullback

end Theory317
