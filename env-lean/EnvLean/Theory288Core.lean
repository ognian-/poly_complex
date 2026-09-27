import Mathlib

/-! Stable algebraic kernels only. No claim to formalize nearby cycles,
    analytic integrals, operator perturbations or the native infinite ring. -/
namespace Theory288

theorem regular_principal_step {R : Type*} [Ring R] (c : R) (n : ℕ)
    (hc : Function.Injective (fun x : R => x * c^n))
    (hn : ∀ a : R, a*c ≠ 1) : ¬ ∃ a : R, c^n = a*c^(n+1) := by
  rintro ⟨a, ha⟩
  have he : (1 : R)*c^n = (a*c)*c^n := by
    simpa [pow_succ', mul_assoc] using ha
  exact hn a (hc he).symm

theorem real_period_injective (x y : ℝ)
    (h : (x : ℂ) + Complex.I*(y : ℂ) = 0) : x=0 ∧ y=0 := by
  constructor
  · have h' := congrArg Complex.re h
    simpa using h'
  · have h' := congrArg Complex.im h
    simpa using h'

theorem strict_peak_gap (c ε peak other : ℝ)
    (he : ε < 3*c/2)
    (hp : 4*c-ε ≤ peak) (ho : other ≤ c+ε) : other < peak := by
  linarith

theorem square_zero_cocycle_identity {R : Type*} [CommRing R]
    (x y z dx dy ey ez : R) :
    x*(dy*ez) + dx*(ey*z+y*ez)
      = dx*ey*z + (dx*y+x*dy)*ez := by ring

#print axioms regular_principal_step
#print axioms real_period_injective
#print axioms strict_peak_gap
#print axioms square_zero_cocycle_identity
end Theory288
