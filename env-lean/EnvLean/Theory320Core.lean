import Mathlib

/-!
Theory320: stable algebraic kernels only.

These theorems do not construct a Chow ring, a bundle, a geometric section,
a cycle-class map, a Hilbert-complex domain, or an analytic primitive. In
particular the square-zero hypotheses below are inputs, not a formalization
of the elliptic-product intersection theory. The matrix identity likewise
does not construct an isogeny or prove its effect on Chow groups.
-/
namespace Theory320Core

section SplitChernPolynomial
variable {R : Type*} [CommRing R]

/-- Formal second-Chern-root identity for a split pair with roots l and -l. -/
theorem split_pair_twist (l h m : R) :
    (l + m * h) * (-l + m * h) = (m * h) ^ 2 - l ^ 2 := by
  ring

/-- The rank-two twist residual is independent of the twisting class. -/
theorem split_pair_twist_residual (l h : R) :
    (l + 3 * h) * (-l + 3 * h) - 9 * h ^ 2 = -l ^ 2 := by
  ring

/-- Supplied square-zero divisor classes give the retained 2 h1 h2 residual. -/
theorem split_pair_square_zero_residual (h1 h2 : R)
    (hs1 : h1 ^ 2 = 0) (hs2 : h2 ^ 2 = 0) :
    -(h1 - h2) ^ 2 = 2 * h1 * h2 := by
  linear_combination -hs1 - hs2

/-- Actual section-degree coefficient polynomial, conditional on the four
square-zero relations; no geometric regular-section existence is asserted. -/
theorem four_factor_section_coefficients (h1 h2 h3 h4 : R)
    (hs1 : h1 ^ 2 = 0) (hs2 : h2 ^ 2 = 0)
    (hs3 : h3 ^ 2 = 0) (hs4 : h4 ^ 2 = 0) :
    (4 * h1 + 2 * h2 + 3 * h3 + 3 * h4) *
      (2 * h1 + 4 * h2 + 3 * h3 + 3 * h4) =
    20 * h1 * h2 + 18 * (h1 * h3 + h1 * h4 + h2 * h3 + h2 * h4 + h3 * h4) := by
  linear_combination 8 * hs1 + 8 * hs2 + 9 * hs3 + 9 * hs4
end SplitChernPolynomial

section NoncommutativeSquare
variable {A : Type*} [Ring A]

/-- No commutativity is required: one element and the unit generate this
identity. This is only an algebraic kernel for a supplied G. -/
theorem one_sub_square (g : A) (hg : g * g = -(1 : A)) :
    (1 - g) * (1 - g) = -((2 : A) * g) := by
  calc
    (1 - g) * (1 - g) = 1 - g - g + g * g := by noncomm_ring
    _ = -((2 : A) * g) := by rw [hg]; noncomm_ring
end NoncommutativeSquare

/-- Matrix-ring specialization: U=I-G has U squared=-2G when G squared=-I. -/
theorem matrix_one_sub_square {n : Type*} [Fintype n] [DecidableEq n]
    (G : Matrix n n ℤ) (hG : G * G = -(1 : Matrix n n ℤ)) :
    (1 - G) ^ 2 = -((2 : Matrix n n ℤ) * G) := by
  simpa only [pow_two] using one_sub_square G hG

/-- Exact denominator-cleared fold equation. The nonzero-s guard is
essential; no positive-root count or local-box estimate is encoded here. -/
theorem scalar_fold_cleared (s δ : ℝ) (hs : s ≠ 0) :
    2 * s ^ 2 * ((s - 1 / s) ^ 2 / 2 - δ) =
      (s ^ 2 - 1) ^ 2 - 2 * δ * s ^ 2 := by
  field_simp [hs]

/-- Reconstructed X,Y satisfy the same cleared perturbed-circle equation. -/
theorem reconstructed_circle_cleared (s δ : ℝ) (hs : s ≠ 0) :
    2 * s ^ 2 * (((s ^ 2 + 1) / (2 * s)) ^ 2 + ((s ^ 2 - 1) / (2 * s)) ^ 2 - 1 - δ) =
      (s ^ 2 - 1) ^ 2 - 2 * δ * s ^ 2 := by
  field_simp [hs]
  ring

#print axioms split_pair_twist
#print axioms split_pair_twist_residual
#print axioms split_pair_square_zero_residual
#print axioms four_factor_section_coefficients
#print axioms one_sub_square
#print axioms matrix_one_sub_square
#print axioms scalar_fold_cleared
#print axioms reconstructed_circle_cleared
end Theory320Core
