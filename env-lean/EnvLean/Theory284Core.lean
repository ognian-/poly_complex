import Mathlib

/-!
Selective algebraic kernels for Theory284. These do not formalize mixed
Hodge structures, native dg quotients, infinite free-group functional calculus,
gamma contour integrals, or the validity of an arbitrary search suggestion.
-/

namespace Theory284

/-- The integer threshold in the framed-response theorem; the free-word
argument establishing that it is the first response remains a written proof. -/
theorem framed_depth_bounds (m : ℕ) :
    2 * ((m / 2 + 1) - 1) ≤ m ∧ m < 2 * (m / 2 + 1) := by
  omega

/-- At a known first-response depth the two magnitude branches are distinct. -/
theorem first_response_magnitudes_separate (N : ℝ) (hN : 1 ≤ N) :
    N < 4 * N * (2 * N - 1) := by
  nlinarith [sq_nonneg (N - 1)]

/-- Exact coefficient recurrence for the logarithmic Gauss solution. The
analytic convergence and identification with a Barnes integral are not here. -/
theorem logarithmic_coefficient_recurrence {K : Type*} [Field K]
    (n a b : K) (hn : n ≠ 0) (ha : n - 1 + a ≠ 0)
    (hb : n - 1 + b ≠ 0) :
    n ^ 2 * ((n - 1 + a) * (n - 1 + b) / n ^ 2) *
      (2 / n - 1 / (n - 1 + a) - 1 / (n - 1 + b)) =
    2 * n * ((n - 1 + a) * (n - 1 + b) / n ^ 2) -
      (2 * n - 2 + a + b) := by
  field_simp
  ring

/-- The explicit path-order residual for two rank-two transport matrices. -/
theorem transport_word_order {K : Type*} [CommRing K] (k e d : K) :
    (!![1, 0; -k, 1] : Matrix (Fin 2) (Fin 2) K) * !![e, d; 0, 1] -
      !![e, d; 0, 1] * !![1, 0; -k, 1] =
    !![k*d, 0; k*(1-e), -k*d] := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> ring

#print axioms framed_depth_bounds
#print axioms first_response_magnitudes_separate
#print axioms logarithmic_coefficient_recurrence
#print axioms transport_word_order

end Theory284
